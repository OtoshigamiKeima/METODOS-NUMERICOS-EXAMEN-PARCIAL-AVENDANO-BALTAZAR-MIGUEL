import numpy as np
from scipy.interpolate import CubicSpline

f = np.array([
10.0,12.5,15.0,17.5,20.0,22.5,25.0,27.5,30.0,32.5,
35.0,37.5,40.0,42.5,45.0,47.5,50.0,52.5,55.0,57.5,
60.0,62.5,65.0,67.5,70.0,72.5,75.0,77.5,80.0,82.5,
85.0,87.5,90.0,92.5,95.0,97.5,100.0,102.5,105.0,107.5
])

vo = np.array([
0.842,0.911,0.986,1.062,1.143,1.227,1.314,1.401,1.482,1.551,
1.216,1.048,0.866,0.689,0.521,0.364,0.223,0.103,0.012,-0.041,
-0.057,-0.034,0.018,0.096,0.197,0.318,0.452,0.579,0.700,0.809,
0.611,0.688,0.756,0.811,0.856,0.894,0.926,0.954,0.980,1.004
])

def biseccion(fu, a, b, tol=1e-6, c=100):
    for i in range(c):
        c = (a + b)/2
        if fu(a)*fu(c) < 0:
            b = c
        else:
            a = c
        if abs(fu(c)) < tol:
            break
    return c


S = CubicSpline(f, vo, bc_type='natural')

a1 = 55.0
b1 = 57.5
r1 = biseccion(S, a1, b1)


a2 = 62.5
b2 = 65.0
r2 = biseccion(S, a2, b2)

print("Primera raíz aproximada:" ,round(r1,4)," kHz")
print()
print("Segunda raíz aproximada" ,round(r2,4)," kHz")