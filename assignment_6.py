#Name-Eklavya Chauhan
#Roll no. 2311067
#Ques1
import math
from mylib import Bisection, RegulaFalsi

def f1(x):
    return math.log(x / 2) - math.sin(5 * x / 2)

solver1 = Bisection(f1, 1.5, 3.0, tol=1e-6)
root, iterations = solver1.solve()
print(f"Root ≈ {root:.6f} found in {iterations} iterations")

solver2 = RegulaFalsi(f1, 1.5, 3.0, tol=1e-6)
root, iterations = solver2.solve()
print(f"Root ≈ {root:.6f} found in {iterations} iterations")

#Ques2
def f2(x):
    return -x - math.cos(x)

# Start from the requested [2, 4]; the solver will auto-bracket to [-1, 7]
bis = Bisection(f2, 2.0, 4.0, tol=1e-6, outfile="output2.txt")
root_bis, it_bis = bis.solve()
print(f"[Bisection] root ≈ {root_bis:.6f} in {it_bis} iterations")

rf = RegulaFalsi(f2, 2.0, 4.0, tol=1e-6, outfile="output2.txt")
root_rf, it_rf = rf.solve()
print(f"[Regula Falsi] root ≈ {root_rf:.6f} in {it_rf} iterations")
