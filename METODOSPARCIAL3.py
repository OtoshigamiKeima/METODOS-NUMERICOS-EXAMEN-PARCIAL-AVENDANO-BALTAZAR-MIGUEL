import numpy as np
import matplotlib.pyplot as plt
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

d1 = S.derivative(1)
Zf = d1(f)
ra = d1.roots()

fmin = [
    r for r in ra
    if 100 <= r <= 2730][0]

x = np.linspace(100, 2730, 1200)
y = d1(x)


plt.figure(figsize=(10,5))
plt.plot(x, y, linewidth=2, label='Primera derivada')
plt.scatter(f, Zf, color='red', s=25, label='Valores evaluados')
plt.axhline(0, linestyle='--', linewidth=1)
plt.scatter(fmin, 0, color='green', s=70, label='División Positivo-Negativo')

plt.title('Primera derivada de la impedancia')
plt.xlabel('Frecuencia')
plt.ylabel('dZ/df')
plt.grid(True, linestyle=':')
plt.legend()
plt.show()

print("RESULTADO: ")
print("La derivada cambia de negativa a positiva en f ≈ ",round(fmin,4)," Hz")
print()


d2 = S.derivative(2)

r2 = d2(round(fmin,4))

print("SEGUNDA DERIVADA EN EL MÍNIMO")
print("La segunda derivada para ",round(fmin,4)," = ",round(float(r2),4)," ohm/Hz²")
