"""Lab 01 · Algoritmo de Euclides (Burton cap. 2, temas 2.3 y 2.4)."""
from math import gcd

from ntlib import egcd


def pasos_euclides(a, b):
    """Número de divisiones que hace el algoritmo de Euclides con (a, b), a >= b > 0."""
    k = 0
    while b:
        a, b = b, a % b
        k += 1
    return k


print("Euclides extendido en ejemplos:")
for a, b in [(252, 198), (12378, 3054), (1071, 462), (89, 55)]:
    d, x, y = egcd(a, b)
    print(f"  gcd({a},{b}) = {d} = {a}*({x}) + {b}*({y})")

# Verificación masiva de Bézout (esto NO es una demostración)
fallos = sum(
    1
    for a in range(-60, 61)
    for b in range(-60, 61)
    if (a or b) and (lambda d, x, y: d != gcd(a, b) or a * x + b * y != d)(*egcd(a, b))
)
print("\nFallos de Bézout en [-60,60]^2:", fallos)

# ¿Qué pares requieren más pasos?
print("\nPeor caso de pasos para b < a <= N:")
for N in (10, 100, 1000, 5000):
    mejor = max(((pasos_euclides(a, b), a, b) for a in range(2, N + 1) for b in range(1, a)), key=lambda t: t[0])
    print(f"  N={N:5}: {mejor[0]} pasos con (a,b)=({mejor[1]},{mejor[2]})")

# Ecuación lineal ax + by = c
a, b, c = 172, 20, 1000
d, x0, y0 = egcd(a, b)
x0, y0 = x0 * (c // d), y0 * (c // d)
sol = [(x0 + (b // d) * t, y0 - (a // d) * t) for t in range(-2000, 2000)]
print(f"\nSoluciones positivas de {a}x + {b}y = {c}:", [(x, y) for x, y in sol if x > 0 and y > 0])

print("""
PREGUNTAS
1. Los peores casos, ¿son pares de números de Fibonacci? Formula y demuestra el teorema de Lamé:
   si Euclides hace k pasos con a > b, entonces b >= F_{k+1}.
2. Deduce que el número de pasos es O(log b).
3. Modifica egcd para imprimir la tabla de cocientes q_i. ¿Qué relación tienen con la fracción continua de a/b?
""")
