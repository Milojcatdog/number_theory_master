"""Lab 03 · Congruencias, CRT, Fermat y pseudoprimos (Burton caps. 4–5)."""
from math import gcd

from ntlib import crt, es_primo, factorizar, phi

print("Sunzi: x≡2 (3), x≡3 (5), x≡2 (7) ->", crt([2, 3, 2], [3, 5, 7]))


def n_sol(f, n):
    return sum(1 for x in range(n) if f(x) % n == 0)


print("\nNúmero de soluciones de x^2 ≡ 1 (mod n):")
for n in [2, 3, 4, 5, 8, 9, 15, 16, 24, 32, 105, 120, 240]:
    print(f"  n={n:>4}  {n_sol(lambda x: x * x - 1, n):>3}   factorización {factorizar(n)}")

print("\nPseudoprimos de Fermat en base 2 (compuestos n con 2^(n-1) ≡ 1 mod n), n < 5000:")
psp2 = [n for n in range(3, 5000, 2) if pow(2, n - 1, n) == 1 and not es_primo(n)]
print(" ", psp2)

print("\nNúmeros de Carmichael < 100000:")
carm = [
    n
    for n in range(3, 100000, 2)
    if not es_primo(n) and all(pow(a, n - 1, n) == 1 for a in range(2, 60) if gcd(a, n) == 1)
    and all(e == 1 and (n - 1) % (p - 1) == 0 for p, e in factorizar(n).items())
]
print(" ", carm)

print("\nEuler: a^phi(n) mod n para n = 20:", {a: pow(a, phi(20), 20) for a in range(1, 20) if gcd(a, 20) == 1})

print("""
PREGUNTAS
1. Conjetura una fórmula para el número de soluciones de x^2 ≡ 1 (mod n) según la factorización de n.
   Demuéstrala con CRT (ojo con las potencias de 2).
2. Todos los números de Carmichael de la lista, ¿son producto de al menos 3 primos? Demuéstralo.
3. Verifica el criterio de Korselt en 561, 1105, 1729. ¿Por qué 1729 es famoso por otra razón?
4. Usa el test de Fermat como test probabilístico. ¿Por qué los números de Carmichael lo arruinan?
   Investiga el test de Miller–Rabin e impleméntalo.
""")
