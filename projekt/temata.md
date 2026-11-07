# Projekt: témata

Vyber si **jedno** téma (zadání a pravidla: [zadani.md](zadani.md), hodnocení: [rubrika.md](rubrika.md)). U každého tématu je:

- **minimální rozsah** – co musí balík umět (názvy funkcí jsou návrh, můžeš je změnit),
- **orákula** – nezávislé kontroly; v testech použij **aspoň tři různé typy** (analytické/vyrobené řešení, řád konvergence, invariant/vlastnost, referenční knihovna),
- **výkonová část** – co změřit a zrychlit v reportu,
- **pasti** – kde se typicky chybuje (i agent),
- **rozšíření** – nepovinné, pro ty, kdo chtějí víc.

Témata navazují na látku kurzu (odkazy v závorkách: blok a sekce hlavního notebooku). Obtížnost je srovnatelná; náročnější varianty jsou v rozšířeních.

---

## A. Vedení tepla 1D (a 2D)

Rovnice vedení tepla $u_t = \kappa\,u_{xx}$ na $(0, 1)$ s okrajovými podmínkami a počáteční podmínkou $u(x, 0) = u_0(x)$, diskretizace metodou přímek na rovnoměrné síti (→ 09 §2, DU5).

**Minimální rozsah**
- `laplacian_1d(n, h, bc)` – řídká matice (`scipy.sparse.diags_array`) pro Dirichletovy a Neumannovy (nulový tok) podmínky,
- `solve_explicit(u0, kappa, h, dt, n_steps)` – explicitní Eulerova metoda (FTCS),
- `solve_implicit(u0, kappa, h, dt, n_steps, theta)` – θ-metoda (θ = 1 implicitní Euler, θ = ½ Crankova–Nicolsonova) s jednou faktorizací `splu` pro všechny kroky.

**Orákula**
- *analytické řešení:* $u_0 = \sin(\pi x)$, Dirichlet → $u(x, t) = e^{-\kappa\pi^2 t}\sin(\pi x)$; pro součet módů $\sum_k c_k e^{-\kappa k^2\pi^2 t}\sin(k\pi x)$,
- *vyrobené řešení:* zvol $u(x, t) = e^{-t}x(1 - x)$, dopočítej zdroj $f = u_t - \kappa u_{xx}$ a ověř shodu,
- *řád konvergence:* v prostoru $O(h^2)$; v čase $O(\Delta t)$ pro θ = 1 a $O(\Delta t^2)$ pro θ = ½ (pozorovaný řád, krok zjemňuj tak, aby dominovala měřená složka chyby),
- *stabilita:* explicitní metoda je stabilní pro $r = \kappa\Delta t/h^2 \le 1/2$ – test, že pro $r = 0{,}4$ řešení zůstane omezené a pro $r = 0{,}6$ roste (počáteční podmínka musí obsahovat i vysoké frekvence, např. náhodný šum; z hladkého $\sin(\pi x)$ roste nestabilita jen ze zaokrouhlovacích chyb a viditelná je až po zhruba sto krocích),
- *invarianty:* diskrétní princip maxima ($\max u$ neroste, pro $u_0 \ge 0$ zůstane $u \ge 0$) – platí pro implicitního Eulera a pro explicitní metodu s $r \le 1/2$, Crankova–Nicolsonova metoda ho pro velké $r$ porušuje; s Neumannovými podmínkami se zachovává celkové teplo $\int u\,dx$,
- *reference:* `scipy.integrate.solve_ivp(..., method="BDF")` na stejné semidiskrétní soustavě; `spsolve` vs. hustý `np.linalg.solve`.

**Výkonová část:** hustá vs. řídká matice (paměť a čas), `splu` jednou vs. `spsolve` v každém kroku, smyčka přes uzly vs. vektorizovaný stencil vs. Numba; škálování v $n$ (očekávaný exponent?).

**Pasti:** `csr_matrix` a `*` místo `csr_array` a `@`; podmínka stability ignorovaná při zjemňování $h$; chyba měřená v jiném čase, než kde je analytické řešení; okrajové uzly v matici omylem jako neznámé.

**Rozšíření:** 2D na čtverci (`kron` Laplaceova operátoru, → 09 §2), nehomogenní okrajové podmínky, srovnání `splu` vs. `cg`.

---

## B. Rodina řešičů ODR

Jednokrokové metody pro soustavy $y' = f(t, y)$, $y(t_0) = y_0$ (→ 08 §2–3, `numkit.odesolve`).

**Minimální rozsah**
- `euler_step`, `rk4_step` a `integrate_fixed` můžeš převzít z `numkit.odesolve` nebo z DU4 (uveď to v `README.md`); body jsou za to, co je navíc: `heun_step` (RK2) a **implicitní Euler s Newtonovou metodou** pro tuhé úlohy (`implicit_euler(f, jac, t_span, y0, n_steps)`),
- `integrate_adaptive(f, t_span, y0, rtol, atol)` – adaptivní krok s odhadem lokální chyby (vnořená dvojice Dormand–Prince 5(4), nebo RK4 se zdvojením kroku), vrací i počet přijatých a odmítnutých kroků.

**Orákula**
- *analytické řešení:* $y' = \lambda y$; harmonický oscilátor $y'' = -\omega^2 y$; logistická rovnice,
- *řád konvergence:* pozorované řády 1, 2, 4 (a 5 pro DP45 s pevným krokem),
- *chování adaptivity:* globální chyba klesá zhruba úměrně `rtol`; počet kroků roste jako $\mathrm{rtol}^{-1/5}$,
- *invariant:* energie harmonického oscilátoru a kyvadla – drift za dlouhý čas (u RK4 malý, u Eulera roste),
- *tuhý test:* $y' = -1000\,(y - \cos t)$ – explicitní metoda s pevným krokem nad hranicí stability diverguje, implicitní Euler zůstane stabilní pro libovolný krok, adaptivní metoda zvolí malé kroky (test na počet kroků),
- *reference:* `scipy.integrate.solve_ivp(..., rtol=1e-12, atol=1e-12)`.

**Výkonová část:** dávka mnoha počátečních podmínek najednou (stav tvaru `(m, d)`, vektorizovaná pravá strana) vs. smyčka přes podmínky; Numba pro pravou stranu; počet vyhodnocení $f$ vs. dosažená přesnost (efektivita metod).

**Pasti:** krok `h` neodpovídající délce intervalu (poslední krok přesáhne $t_1$); chybový odhad bez `atol` pro řešení blízké nule; tvary `(d,)` vs. `(d, 1)` v pravé straně.

**Rozšíření:** hustý výstup (interpolace mezi kroky), události (`events`).

---

## C. Kvadratura

Numerický výpočet $\int_a^b f(x)\,dx$ (→ 08 §1, `numkit.quadrature`).

**Minimální rozsah**
- složená pravidla a `gauss_legendre` můžeš převzít z `numkit.quadrature` (uveď to v `README.md`); body jsou za to, co je navíc: uzly a váhy **Golubovým–Welschovým algoritmem** (vlastní čísla tridiagonální matice, `eigh`) a **Rombergova metoda** (Richardsonova extrapolace),
- `adaptive_simpson(f, a, b, tol)` – rekurzivní nebo se zásobníkem, s odhadem chyby $|S_2 - S_1|/15$; vrací hodnotu, odhad chyby a počet vyhodnocení.

**Orákula**
- *třídy přesnosti:* obdélník a lichoběžník přesné pro stupeň 1, Simpson pro stupeň 3, Gauss s $n$ uzly pro stupeň $2n - 1$ (a ne pro $2n$),
- *řád konvergence:* 2, 2, 4; Romberg zvyšuje řád o 2 v každém sloupci tabulky; Gauss pro analytickou funkci konverguje exponenciálně (semilog graf),
- *neohladký integrand:* $\int_0^1 \sqrt{x}\,dx = 2/3$ – řád složených pravidel klesne na 1,5; adaptivní metoda zjemní u nuly,
- *vlastnosti:* linearita, aditivita přes podintervaly, otočení mezí (`hypothesis`),
- *adaptivita:* skutečná chyba ≤ požadovaná tolerance na sadě testovacích integrandů,
- *reference:* `scipy.integrate.quad` (s kontrolou jeho odhadu chyby), Golub–Welsch vs. `roots_legendre`.

**Výkonová část:** vektorizované vyhodnocení integrandu vs. smyčka v Pythonu; počet vyhodnocení $f$ vs. přesnost pro jednotlivé metody; Numba pro adaptivní metodu; škálování v $n$.

**Pasti:** liché $n$ u Simpsona; testy s integrandem, který je v krajních bodech nulový (neodhalí chybu vah); rekurze bez limitu hloubky; tolerance adaptivity dělená špatně mezi podintervaly.

**Rozšíření:** Gaussova–Kronrodova dvojice, 2D kvadratura na obdélníku.

---

## D. Interakce N částic

Gravitační nebo Lennardova–Jonesova interakce $N$ částic a časová integrace (→ 06 §1 broadcasting, 11 §3 případová studie).

**Minimální rozsah**
- `pairwise_forces(x, m)` – síly pro polohy tvaru `(N, 3)` (verze se smyčkami a verze s broadcastingem; změkčení $\varepsilon$ pro blízké páry),
- `velocity_verlet(x0, v0, m, dt, n_steps)` – trajektorie tvaru `(n_steps+1, N, 3)` (nebo jen vybrané veličiny),
- `energy(x, v, m)`, `momentum(v, m)`, `angular_momentum(x, v, m)`.

**Orákula**
- *analytické řešení:* dvě tělesa na kruhové dráze – perioda $T = 2\pi\sqrt{a^3/(G M)}$, po jedné periodě návrat do výchozí polohy; Keplerova eliptická dráha,
- *zákony zachování:* hybnost (až na zaokrouhlení přesně), moment hybnosti, energie (u Verletovy metody omezená chyba $O(\Delta t^2)$ bez driftu),
- *řád konvergence:* Verletova metoda řádu 2 (chyba polohy po pevném čase),
- *vlastnosti:* 3. Newtonův zákon $F_{ij} = -F_{ji}$, součet sil nulový, invariance vůči posunutí a rotaci (`hypothesis`),
- *reference:* síly z verze se smyčkami vs. broadcasting vs. `scipy.spatial.distance.cdist` pro vzdálenosti.

**Výkonová část:** smyčky vs. broadcasting (paměť $O(N^2)$!) vs. Numba vs. Numba s `prange` (u paralelního zrychlení uveď počet fyzických jader, → 11 §4); škálování v $N$ (exponent 2), mez paměti v Codespaces (8 GB) odhadnutá předem.

**Pasti:** síla částice na sebe samu (dělení nulou na diagonále), broadcasting `(N, 1, 3) - (1, N, 3)` se špatnou osou; měření energie v nesouhlasných časech (polohy a rychlosti posunuté o půl kroku); explicitní Euler místo Verleta (energie roste).

**Rozšíření:** periodické okrajové podmínky, seznam sousedů (cut-off), srovnání s `solve_ivp`.

---

## E. Spektrální Poissonův řešič

Rovnice $-\Delta u = f$ na periodické oblasti $[0, 2\pi)^2$ řešená FFT (→ 09 §4).

**Minimální rozsah**
- `solve_poisson_fft(f)` – pro pole `f` tvaru `(n, n)` vrátí `u` tvaru `(n, n)` se střední hodnotou 0 (přes `scipy.fft.rfft2`/`irfft2`, $\hat u = \hat f / |k|^2$, nulový mód 0),
- `solve_poisson_fd(f)` – srovnávací řešič druhého řádu (pětibodový Laplaceův operátor jako řídká matice, periodické podmínky, podmínka nulové střední hodnoty),
- kontrola kompatibility: $\int f = 0$, jinak `ValueError`.

**Orákula**
- *vyrobené řešení:* $u = \sin x\cos 2y \Rightarrow f = 5u$; pro trigonometrické polynomy je spektrální řešení přesné až na zaokrouhlení,
- *spektrální konvergence:* pro hladkou periodickou funkci, která není trigonometrický polynom (např. $u = e^{\sin x + \cos y}$ minus její průměr), chyba klesá exponenciálně v $n$ (semilog graf), u FD řešiče jako $O(h^2)$,
- *invarianty:* střední hodnota $u$ je 0; $-\Delta u$ spočítaná spektrální derivací vrátí $f$; symetrie zadání se přenesou do řešení,
- *chybová cesta:* nekompatibilní $f$ (nenulová střední hodnota) → `ValueError` se srozumitelnou zprávou,
- *reference:* FD řešič se `spsolve`; normalizace FFT ověřená na jednom módu.

**Výkonová část:** FFT $O(n^2\log n)$ vs. řídký přímý řešič vs. hustý `solve` (jen malé $n$!); `rfft2` vs. `fft2` (čas a paměť); graf škálování v $n$ s odhadnutým exponentem.

**Pasti:** špatná vlnová čísla (na $[0, 2\pi)$ mají být celá: `scipy.fft.fftfreq(n, 1/n)`, pro poslední osu u `rfft2` `rfftfreq`), dělení nulou v nulovém módu, `scipy.fftpack` místo `scipy.fft`, chyba měřená bez odečtení střední hodnoty.

**Rozšíření:** Helmholtzova rovnice $-\Delta u + \alpha u = f$, 3D, nestacionární rovnice vedení tepla spektrálně.

---

## F. Vlastní téma

Můžeš navrhnout vlastní téma. Podmínky:

- je to **numerická** úloha, ne zpracování dat nebo aplikace,
- má **analytické nebo vyrobené řešení**, proti kterému se dá testovat, a měřitelný řád konvergence nebo jiný kvantitativní cíl přesnosti,
- má **měřitelnou výkonovou složku** (velikost úlohy, kterou jde škálovat),
- rozsahem odpovídá tématům A–E.

Návrh (půl stránky: úloha, API, tři orákula, výkonová část) pošli vyučujícímu a **nech si ho schválit nejpozději s milníkem M1 (neděle 11. týdne)**; návrh pošli do konce bloku 10. Příklady: iterační řešiče (Jacobi, Gauss–Seidel, CG) na Poissonově matici; Čebyševova aproximace funkcí; Newtonova metoda pro soustavy s pokračováním v parametru; vlastní kubický spline s porovnáním s `CubicSpline`.
