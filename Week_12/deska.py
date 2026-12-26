"""Chlazená deska: síť v gmsh a stacionární vedení tepla ve FEniCSx (dolfinx 0.10).

Stejný postup jako v hlavním notebooku bloku 12 (§2, §3, §6), připravený do funkcí
pro opakované výpočty v úlohách. Použij společný kontejner kurzu (gmsh + dolfinx).

Geometrie (v metrech): hliníková deska 60 × 20 mm, dva kruhové kanály s vodou
o poloměru 3 mm, na horní hraně čip šířky 20 mm.

Značky fyzikálních skupin (gmsh → ``facet_tags`` v dolfinx):

=====  =========  ==========================================
dim    značka     význam
=====  =========  ==========================================
2      1          ``deska`` – celá plocha
1      1          ``cip`` – úsečka pod čipem (tok tepla dovnitř)
1      2          ``kanal_L`` – levý kanál (teplota vody)
1      3          ``kanal_P`` – pravý kanál (teplota vody)
1      4          ``izolace`` – zbytek vnější hranice (bez toku)
=====  =========  ==========================================
"""

import gmsh
import matplotlib.tri as mtri
import numpy as np
import ufl
from dolfinx import fem, mesh
from dolfinx.fem.petsc import LinearProblem
from dolfinx.io import gmsh as gmshio
from mpi4py import MPI

WIDTH, HEIGHT = 0.060, 0.020  # rozměry desky [m]
RADIUS = 0.003  # poloměr kanálů [m]
CHANNELS = ((0.015, 0.008), (0.045, 0.008))  # středy kanálů [m]
CHIP = (0.010, 0.030)  # čip na horní hraně: x od, do [m]
K_AL = 200.0  # tepelná vodivost hliníku [W/(m K)]
Q_CHIP = 5.0e5  # hustota tepelného toku z čipu [W/m^2]
T_WATER = 20.0  # teplota vody v kanálech [°C]
TAG_CHIP, TAG_LEFT, TAG_RIGHT, TAG_INSULATED = 1, 2, 3, 4


def _plate_geometry(channels):
    """Vytvoří geometrii a fyzikální skupiny v aktuálním modelu gmsh; vrátí značky kružnic."""
    occ = gmsh.model.occ
    corners = [(0, 0), (WIDTH, 0), (WIDTH, HEIGHT), (CHIP[1], HEIGHT), (CHIP[0], HEIGHT), (0, HEIGHT)]
    points = [occ.addPoint(x, y, 0) for x, y in corners]
    lines = [occ.addLine(points[i], points[(i + 1) % 6]) for i in range(6)]
    circles = [occ.addCircle(cx, cy, 0, RADIUS) for cx, cy in channels]
    loops = [occ.addCurveLoop(lines)] + [occ.addCurveLoop([c]) for c in circles]
    surface = occ.addPlaneSurface(loops)
    occ.synchronize()
    gmsh.model.addPhysicalGroup(2, [surface], tag=1, name="deska")
    gmsh.model.addPhysicalGroup(1, [lines[3]], tag=TAG_CHIP, name="cip")
    gmsh.model.addPhysicalGroup(1, [circles[0]], tag=TAG_LEFT, name="kanal_L")
    gmsh.model.addPhysicalGroup(1, [circles[1]], tag=TAG_RIGHT, name="kanal_P")
    other = [line for i, line in enumerate(lines) if i != 3]
    gmsh.model.addPhysicalGroup(1, other, tag=TAG_INSULATED, name="izolace")
    return circles


def plate_mesh(h=1e-3, h_hole=None, channels=CHANNELS, msh_file=None):
    """Síť chlazené desky jako ``MeshData`` z dolfinx.

    Parameters
    ----------
    h : float
        Největší velikost prvku [m].
    h_hole : float or None
        Velikost prvku u kanálů [m]; ``None`` = rovnoměrná síť. Zjemnění přechází
        do velikosti ``h`` ve vzdálenosti 4 mm od kanálu (pole Distance + Threshold).
    channels : tuple of (float, float)
        Středy dvou kanálů [m].
    msh_file : str or Path or None
        Když je zadán, síť se uloží i do souboru ``.msh``.

    Returns
    -------
    dolfinx.io.gmsh.MeshData
        ``.mesh``, ``.cell_tags``, ``.facet_tags``, ``.physical_groups``.
    """
    if MPI.COMM_WORLD.size != 1:
        raise RuntimeError("Výukový modul spouštěj v jednom procesu, bez mpirun.")
    if h <= 0 or (h_hole is not None and not 0 < h_hole <= h):
        raise ValueError("Velikosti prvků musí splňovat 0 < h_hole <= h.")
    if len(channels) != 2:
        raise ValueError("Zadej právě dva kanály.")
    for cx, cy in channels:
        if not RADIUS < cx < WIDTH - RADIUS or not RADIUS < cy < HEIGHT - RADIUS:
            raise ValueError("Kanály musí ležet celé uvnitř desky.")
    if np.linalg.norm(np.subtract(channels[0], channels[1])) <= 2 * RADIUS:
        raise ValueError("Kanály se nesmí dotýkat ani překrývat.")
    if gmsh.isInitialized():
        raise RuntimeError("Nejdřív dokonči svůj model gmsh voláním gmsh.finalize().")
    gmsh.initialize()
    try:
        gmsh.option.setNumber("General.Terminal", 0)
        gmsh.model.add("deska")
        circles = _plate_geometry(channels)
        gmsh.option.setNumber("Mesh.MeshSizeMax", h)
        if h_hole is not None:
            field = gmsh.model.mesh.field
            dist = field.add("Distance")
            field.setNumbers(dist, "CurvesList", circles)
            field.setNumber(dist, "Sampling", 200)
            thr = field.add("Threshold")
            field.setNumber(thr, "InField", dist)
            field.setNumber(thr, "SizeMin", h_hole)
            field.setNumber(thr, "SizeMax", h)
            field.setNumber(thr, "DistMin", 0.0)
            field.setNumber(thr, "DistMax", 0.004)
            field.setAsBackgroundMesh(thr)
        gmsh.model.mesh.generate(2)
        if msh_file is not None:
            gmsh.write(str(msh_file))
        return gmshio.model_to_mesh(gmsh.model, MPI.COMM_WORLD, 0, gdim=2)
    finally:
        gmsh.finalize()


def solve_plate(mesh_data, k=K_AL, q_chip=Q_CHIP, t_water=T_WATER, degree=1):
    """Stacionární teplota v desce: -div(k grad u) = 0, voda na kanálech, tok z čipu.

    Returns
    -------
    dolfinx.fem.Function
        Teplota ``u_h`` [°C] v prostoru Lagrangeových prvků stupně ``degree``.
    """
    msh, facet_tags = mesh_data.mesh, mesh_data.facet_tags
    V = fem.functionspace(msh, ("Lagrange", degree))
    ds = ufl.Measure("ds", domain=msh, subdomain_data=facet_tags)
    water = np.concatenate([facet_tags.find(TAG_LEFT), facet_tags.find(TAG_RIGHT)])
    dofs = fem.locate_dofs_topological(V, msh.topology.dim - 1, water)
    bc = fem.dirichletbc(fem.Constant(msh, t_water), dofs, V)
    u, v = ufl.TrialFunction(V), ufl.TestFunction(V)
    a = k * ufl.inner(ufl.grad(u), ufl.grad(v)) * ufl.dx
    L = fem.Constant(msh, q_chip) * v * ds(TAG_CHIP)
    problem = LinearProblem(
        a, L, bcs=[bc],
        petsc_options={"ksp_type": "preonly", "pc_type": "lu", "ksp_error_if_not_converged": True},
        petsc_options_prefix="deska_",
    )
    return problem.solve()


def heat_flux(uh, mesh_data, tag, k=K_AL):
    """Tepelný tok VEN z desky přes hranici se značkou ``tag`` [W/m na metr hloubky].

    Počítá se z gradientu: ``-∫ k grad(u_h)·n ds``. Bilance z přibližného
    teplotního pole nemusí být přesná; porovnej více sítí.
    """
    msh = mesh_data.mesh
    ds = ufl.Measure("ds", domain=msh, subdomain_data=mesh_data.facet_tags)
    n = ufl.FacetNormal(msh)
    return fem.assemble_scalar(fem.form(-k * ufl.dot(ufl.grad(uh), n) * ds(tag)))


def triangulation(V):
    """Triangulace pro Matplotlib z prostoru P1 (souřadnice a trojúhelníky v číslování stupňů volnosti)."""
    if V.dofmap.list.shape[1] != 3:
        raise ValueError("Kreslení je připravené jen pro skalární P1 na trojúhelnících.")
    xy = V.tabulate_dof_coordinates()[:, :2]
    return mtri.Triangulation(xy[:, 0], xy[:, 1], V.dofmap.list)


def plot_temperature(ax, uh, levels=None):
    """Nakreslí teplotu P1 funkce ``uh`` pomocí ``tripcolor`` (rozměry v mm); vrátí kolekci pro colorbar."""
    tri = triangulation(uh.function_space)
    tri_mm = mtri.Triangulation(1e3 * tri.x, 1e3 * tri.y, tri.triangles)
    pc = ax.tripcolor(tri_mm, uh.x.array, shading="gouraud", cmap="inferno")
    if levels is not None:
        ax.tricontour(tri_mm, uh.x.array, levels=levels, colors="w", linewidths=0.6)
    ax.set_aspect("equal")
    ax.set_xlabel("x [mm]")
    ax.set_ylabel("y [mm]")
    return pc


def solve_square(n, degree=1):
    """Vyrobená úloha z §5: -Δu = 2π² sin(πx)sin(πy), nulový okraj čtverce.

    Vrátí dvojici (vypočtená funkce, přesný výraz UFL); ``n`` je počet dělení osy.
    """
    sq = mesh.create_unit_square(MPI.COMM_SELF, n, n, mesh.CellType.triangle)
    V = fem.functionspace(sq, ("Lagrange", degree))
    x = ufl.SpatialCoordinate(sq)
    exact = ufl.sin(ufl.pi * x[0]) * ufl.sin(ufl.pi * x[1])
    sq.topology.create_connectivity(1, 2)
    boundary = mesh.exterior_facet_indices(sq.topology)
    bc = fem.dirichletbc(0.0, fem.locate_dofs_topological(V, 1, boundary), V)
    u, v = ufl.TrialFunction(V), ufl.TestFunction(V)
    problem = LinearProblem(
        ufl.inner(ufl.grad(u), ufl.grad(v)) * ufl.dx,
        2 * ufl.pi**2 * exact * v * ufl.dx,
        bcs=[bc], petsc_options_prefix=f"square_{degree}_{n}_",
        petsc_options={"ksp_type": "preonly", "pc_type": "lu", "ksp_error_if_not_converged": True},
    )
    return problem.solve(), exact


def l2_error(uh, exact):
    """Chyba za celou plochu vůči přesnému výrazu UFL."""
    dx = ufl.Measure("dx", domain=uh.function_space.mesh, metadata={"quadrature_degree": 8})
    return np.sqrt(fem.assemble_scalar(fem.form((uh - exact)**2 * dx)))
