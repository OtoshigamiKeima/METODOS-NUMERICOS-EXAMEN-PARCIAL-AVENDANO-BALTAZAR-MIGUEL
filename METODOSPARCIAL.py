import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import lagrange
import random

f = np.array([
    100,120,145,170,200,235,270,310,355,405,
    460,520,585,655,730,810,895,985,1080,1180,
    1290,1410,1540,1680,1830,1990,2160,2340,2530,2730
])

Z = np.array([
    152.3,149.1,146.8,144.9,142.0,139.5,137.9,136.1,
    134.8,133.6,132.7,131.9,131.4,131.1,130.9,131.0,
    131.3,131.9,132.7,133.8,135.2,136.9,138.9,141.1,
    143.5,146.1,149.0,152.2,155.6,159.2
])



x = np.linspace(100, 2730, 1200)

P5 = lagrange(f[12:18], Z[12:18])
P10 = lagrange(f[10:21], Z[10:21])
P15 = lagrange(f[7:23], Z[7:23])
P29 = lagrange(f, Z)

plt.figure(figsize=(10,5))
plt.scatter(f, Z, color='black', label='Datos')
plt.plot(x, P5(x), '--', label='P5')
plt.plot(x, P10(x), '-.', label='P10')
plt.plot(x, P15(x), ':', label='P15')
plt.plot(x, P29(x), color='purple', alpha=0.6, label='P29')
plt.title('Fenómeno de Runge')
plt.xlabel('Frecuencia')
plt.ylabel('Impedancias')
plt.ylim(120,170)
plt.grid(True, linestyle=':')
plt.legend()
plt.show()

v = P5(1000)

print("Interpolación usando polinomio grado 5 para f(1000) = ", round(v,4))
print()




random.seed()

prueba = random.sample(range(5,25), 5)

error = []

print("VALIDACIÓN LOO")

for k in prueba:

    fr= f[k]
    Zr = Z[k]

    fp = np.delete(f, k)
    Zp = np.delete(Z, k)

    
    puntitos = np.argsort(np.abs(fp - fr))[:6]

    PF = lagrange(fp[puntitos],Zp[puntitos])

    Ze = PF(fr)

    
    ep = abs((Zr - Ze) / Zr) * 100

    error.append(ep)

    print("f = " , fr , " Hz")
    print("Error = " , ep , " %")


print("Error relativo promedio:" f"{np.mean(error):.4f}%")




l1 = np.array([730, 810, 895, 985, 1080, 1180])

l2 = np.array([131.0, 131.3, 131.9, 132.7, 133.8, 135.2])

eva = 1000

print()

A = np.vander(l1, increasing=True)
coef = np.linalg.solve(A, l2)
exp = np.array([eva**i for i in range(len(l1))])
ma = np.dot(coef, exp)

print("Método matricial para f(1000) = ",round(ma,4)," ohm")


pol = lagrange(l1,l2)
zl = pol(eva)

print("Método de Lagrange para f(1000) = ",round(zl,4)," ohm")