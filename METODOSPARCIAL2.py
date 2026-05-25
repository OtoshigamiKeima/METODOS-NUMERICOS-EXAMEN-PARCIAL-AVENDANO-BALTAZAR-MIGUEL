import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import CubicSpline, lagrange

f = np.array([
    100,120,145,170,200,235,270,310,355,405,
    460,520,585,655,730,810,895,985,1080,1180,
    1290,1410,1540,1680,1830,1990,2160,2340,2530,2730
])

im = np.array([
    152.3,149.1,146.8,144.9,142.0,139.5,137.9,
    136.1,134.8,133.6,132.7,131.9,131.4,131.1,
    130.9,131.0,131.3,131.9,132.7,133.8,135.2,
    136.9,138.9,141.1,143.5,146.1,149.0,152.2,
    155.6,159.2
])


sn = CubicSpline(f, im, bc_type='natural')

puntitos = np.where((f >= 810) &(f <= 1290))[0]

PL = lagrange(f[puntitos], im[puntitos])


g = np.linspace(100, 2730, 1200)
l = np.linspace(500, 1600, 400)

ys = sn(g)
yl = PL(l)

plt.figure(figsize=(10,5))
plt.scatter(f, im, color='black', label='Datos originales')
plt.plot(g, ys, linewidth=2, label='Spline cúbico natural')
plt.plot(l, yl, '--',linewidth=2,label='Polinomio de grado 5')
plt.title('Spline cúbico VS Polinomio de grado 5')
plt.xlabel('Frecuencia')
plt.ylabel('Impedancia')
plt.xlim(400,1700)
plt.ylim(130,145)
plt.grid(True, linestyle=':')
plt.legend()
plt.show()

VS = sn(1000)

VP = PL(1000)

D = abs(VS - VP)

print("RESULTADOS:")
print("Spline cúbico: ",round(float(VS),4)," ohm")
print("Polinomio grado 5: ",round(float(VP),4)," ohm")
print("Diferencia absoluta: ",round(float(D),4)," ohm")