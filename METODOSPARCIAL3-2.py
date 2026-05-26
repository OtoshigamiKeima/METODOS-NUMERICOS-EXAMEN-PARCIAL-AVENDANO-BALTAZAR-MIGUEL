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

h = 1.5

def dc2(fa1, fb1, h):
    return (fb1 - fa1)/(2*h)
def dc4(fa2, fa1, fb1, fb2, h):
    return (-fb2 + 8*fb1 - 8*fa1 + fa2)/(12*h)
def dp2(f0, f1, f2, h):
    return (-3*f0 + 4*f1 - f2)/(2*h)


v402 = dc2(1.048,0.689,h)
v404 = dc4(1.216,1.048,0.689,0.521,h)

v702 = dc2(0.096,0.318,h)
v704 = dc4(0.018,0.096,0.318,0.452,h)

v1002 = dc2(0.894,0.954,h)
v1004 = dc4(0.856,0.894,0.954,1.004,h)

v10p = dp2(0.842,0.911,0.986,h)


spline_V = CubicSpline(f, vo, bc_type='natural')


d40 = spline_V.derivative()(40)
d70 = spline_V.derivative()(70)
d100 = spline_V.derivative()(100)
d10 = spline_V.derivative()(10)

print("a(orden 2) - b(orden4) - c(spline cúbico)")
print("Para 40 kHz")
print("a: ",round(v402,4))
print("b: ",round(v404,4))
print("c: ",round(float(d40),4))
print()

print("Para 70 kHz")
print("a: ",round(v702,4))
print("b: ",round(v704,4))
print("c: ",round(float(d70),4))
print()

print("Para 100 kHz")
print("a: ",round(v1002,4))
print("b: ",round(v1004,4))
print("c: ",round(float(d100),4))
print()

print("Derivada progresiva para 10 kHz")
print("a: ",round(v10p,4))
print("c: ",round(float(d10),4))
