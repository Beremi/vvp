# Společné prostředí kurzu

Všechny bloky, DU a projekt používají `dolfinx/lab:v0.10.0` a příkazy v terminálu. Pro výklad zvol jádro **Python (vvp)**.
Při vytvoření kontejneru `setup.sh` zavolá [společný instalátor](install.sh) pro
`requirements.txt` a pomocný balík `vvp`. Stejný postup používá šablona i CI.
Při změně pinů spusť `bash .devcontainer/setup.sh` znovu.
Node 22 přidává Dev Containers feature; Copilot CLI je volitelný.

Podle [upstream Dockerfile pro v0.10.0](https://github.com/FEniCS/dolfinx/blob/v0.10.0/docker/Dockerfile.end-user)
je Python 3.12, DOLFINx v `/usr/local/dolfinx-real/lib/python3.12/dist-packages`
a varianta `lab` obsahuje Jupyter a JupyterLab.
[Základní Dockerfile](https://github.com/FEniCS/dolfinx/blob/v0.10.0/docker/Dockerfile.test-env)
vytváří prostředí `/dolfinx-env`, kompiluje gmsh a přidává `/usr/local/lib` do `PYTHONPATH`.
V obrazu pro Linux x86-64 jsme ověřili Python 3.12.3, DOLFINx 0.10.0, gmsh 4.14.0 a MPICH 4.3.1.

Zachovej zděděné `PATH`, `PYTHONPATH`, `PETSC_DIR`, `PETSC_ARCH` a `LD_LIBRARY_PATH`.
`mpi4py`, `petsc4py` a `gmsh` dodává obraz. Obsahuje i HDF5, ovšem v ověřené verzi
chybělo rozhraní `h5py` pro doplněk 09x. Jen při jeho úplné absenci instalátor přidá
binární balík `h5py` pro práci v jednom procesu. Zachová existující instalaci i verzi NumPy.
Rozbitý import je chyba přípravy prostředí. Neřeš jej přeinstalováním nativních knihoven.

## Volitelná školní cesta pro agenta

Šablona OpenCode neinstaluje. Před hodinou zkontroluj v terminálu **uvnitř učebnového kontejneru**
`opencode --version`. Pro školní konfiguraci počítáme s verzí 1.19.6. Na připravovaném
pracovišti s Node 22, kde klient chybí, jej může vyučující přidat takto.

```bash
npm install --global opencode-ai@1.19.6
opencode --version
```

S jinou hlavní verzí nejdřív prověř formát
konfigurace a schvalování operací. Přihlašovací údaje nepatří do obrazu ani do šablony.
Z kontejneru ověř dostupnost adresy z LMS, přihlášení, vytvoření i zrušení studentského
klíče a jeden krok v povoleném okně. Zkontroluj, že se zobrazila spotřeba a že příkaz
jde odmítnout. Nikdy nedávej celé učebně jeden klíč. Pokud server není připravený,
[první dílna](../Week_01/README.md) má kompletní variantu bez něj.

## Pořadí vydání

Studentská šablona při startu čte `kurz/.devcontainer/install.sh` z výchozí větve
kurzu. Nejdřív zveřejni odpovídající verzi materiálů včetně tohoto skriptu, potom
aktualizuj šablonu. Při zkoušce před vydáním může `VVP_KURZ_URL` odkazovat na
testovací kopii kurzu se správnou výchozí větví.
