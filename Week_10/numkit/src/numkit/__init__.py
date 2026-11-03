"""numkit – malý numerický balík pro kurz Vědecké výpočty v Pythonu.

Moduly
------
quadrature
    Složené kvadraturní vzorce (lichoběžníkový, Simpsonův) a Gaussova–Legendreova kvadratura.
odesolve
    Jednokrokové metody pro ODR (Euler, RK4) s pevným krokem.
rootfind
    Hledání kořenů (bisekce, Newtonova metoda) s výjimkou ``ConvergenceError``.
"""

from numkit.odesolve import Stepper, euler_step, integrate_fixed, rk4_step
from numkit.quadrature import gauss_legendre, simpson, trapezoid
from numkit.rootfind import ConvergenceError, bisect, newton

__all__ = [
    "ConvergenceError",
    "Stepper",
    "bisect",
    "euler_step",
    "gauss_legendre",
    "integrate_fixed",
    "newton",
    "rk4_step",
    "simpson",
    "trapezoid",
]

__version__ = "0.1.0"
