import numpy as np
from scipy.interpolate import lagrange

x1 = np.array([37.5, 40.0, 42.5])
y1 = np.array([145.2, 145.8, 147.3])
z1 = np.array([1.048, 0.866, 0.689])

PLZ1 = lagrange(x1, y1)
PLV1 = lagrange(x1, z1)

print("Polinomio para impedancia: ")
print(PLZ1)
print()
print("Polinomio para voltaje: ")
print(PLV1)
print()

v1 = 41.0
fz1 = PLZ1(v1)
fv1 = PLV1(v1)

print("Z(41.0) = ",round(fz1,4), " ohms")
print("V(41.0) = ",round(fv1,4), " V")

x2 = np.array([70.0, 72.5, 75.0])
y2 = np.array([200.1, 203.1, 205.2])
z2 = np.array([0.197, 0.318, 0.452])

PLZ2 = lagrange(x2, y2)
PLV2 = lagrange(x2, z2)

print("Polinomio para impedancia: ")
print(PLZ2)
print()
print("Polinomio para voltaje: ")
print(PLV2)
print()

v2 = 73.0
fz2 = PLZ2(v2)
fv2 = PLV2(v2)

print("Z(73.0) = ",round(fz2,4), " ohms")
print("V(73.0) = ",round(fv2,4), " V")