"""Lab 00 · Sumas de potencias y conjeturas por inducción (Burton cap. 1, tema 1.1).

Objetivo: adivinar fórmulas cerradas a partir de datos y demostrarlas por inducción.
"""
from fractions import Fraction

import ntlib  # noqa: F401  (configura la salida en UTF-8)


def suma_potencias(n, k):
    return sum(i**k for i in range(1, n + 1))


print("n | sum i | sum i^2 | sum i^3 | (sum i)^2")
for n in range(1, 11):
    s1, s2, s3 = (suma_potencias(n, k) for k in (1, 2, 3))
    print(f"{n:2} | {s1:5} | {s2:7} | {s3:7} | {s1 * s1:9}")

print("\nCociente sum i^2 / sum i (¿qué patrón ves?):")
print([str(Fraction(suma_potencias(n, 2), suma_potencias(n, 1))) for n in range(1, 11)])

print("\nSuma de impares 1+3+...+(2n-1):", [sum(range(1, 2 * n, 2)) for n in range(1, 11)])

print("\nFibonacci: F_1+...+F_n vs F_{n+2}")
F = [0, 1]
for _ in range(30):
    F.append(F[-1] + F[-2])
for n in range(1, 11):
    print(n, sum(F[1 : n + 1]), F[n + 2])

print("""
PREGUNTAS
1. Conjetura una fórmula para sum i^2 a partir del cociente sum i^2 / sum i. Demuéstrala por inducción.
2. Observa las columnas sum i^3 y (sum i)^2. Enuncia y demuestra.
3. Conjetura una relación entre F_1+...+F_n y F_{n+2}. Demuéstrala.
4. Calcula F_n^2 - F_{n-1} F_{n+1} para n = 2..15. Conjetura (identidad de Cassini) y demuestra.
""")
