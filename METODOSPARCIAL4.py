import numpy as np
from scipy.interpolate import CubicSpline


f = np.array([
    100,120,145,170,200,235,270,310,355,405,
    460,520,585,655,730,810,895,985,1080,1180,
    1290,1410,1540,1680,1830,1990,2160,2340,
    2530,2730
])

im = np.array([
    152.3,149.1,146.8,144.9,142.0,139.5,137.9,
    136.1,134.8,133.6,132.7,131.9,131.4,131.1,
    130.9,131.0,131.3,131.9,132.7,133.8,135.2,
    136.9,138.9,141.1,143.5,146.1,149.0,152.2,
    155.6,159.2
])


S = CubicSpline(f, im, bc_type='natural')

lim = 150

def F(x):
    return S(x) - lim
def dF(x):
    return S.derivative(1)(x)


def bis(a, b, tol=1e-6):
    conta = 0
    while abs(b - a) > tol:
        pm = (a + b) / 2
        if F(a) * F(pm) < 0:
            b = pm
        else:
            a = pm

        conta += 1

    return (a + b) / 2, conta


def new(x0, tol=1e-6):
    x = x0
    ciclo = 0
    while True:
        xn = x - F(x) / dF(x)
        ciclo += 1
        if abs(xn - x) < tol:
            break
        x = xn

    return xn, ciclo



rb1, ib1 = bis(100, 120)
rn1, in1 = new(110)
rb2, ib2 = bis(1900, 2100)
rn2, in2 = new(2000)


sens = 1 / dF(rn2)



print("RAÍCES")

print("Raíz inferior ≈ ",round(rn1,4)," Hz")
print("N° iteraciones Bisección: ",ib1)
print("N° iteraciones Newton-Raphson: ",in1)
print()

print("Raíz superior ≈ ",round(rn2,4)," Hz")
print("N° iteraciones Bisección: ",ib2)
print("N° iteraciones Newton-Raphson: ",in2,)
print()

print("Sensibilidad ≈ ",round(sens,4)," Hz/ohm")