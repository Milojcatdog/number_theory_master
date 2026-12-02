"""Lab 02 · Distribución de primos (Burton cap. 3)."""
from math import log

from ntlib import criba

N = 10**6
P = criba(N)
S = set(P)

print("x        pi(x)    x/log x   pi(x)/(x/log x)")
for k in range(2, 7):
    x = 10**k
    pi = sum(1 for p in P if p <= x)
    print(f"{x:<8} {pi:<8} {x / log(x):<9.0f} {pi / (x / log(x)):.4f}")

# Huecos entre primos consecutivos
huecos = {}
record = 0
print("\nHuecos récord (p, siguiente primo, hueco):")
for p, q in zip(P, P[1:]):
    g = q - p
    huecos[g] = huecos.get(g, 0) + 1
    if g > record:
        record = g
        print(f"  {p:>7} -> {q:>7}  hueco {g:>3}   (log p)^2 = {log(p) ** 2:6.1f}")

print("\nFrecuencia de los huecos más comunes:", sorted(huecos.items(), key=lambda t: -t[1])[:8])

# Primos gemelos y la constante de Brun
gemelos = [p for p in P if p + 2 in S]
print(f"\nPares de gemelos <= {N}: {len(gemelos)}")
print("Suma parcial de Brun  sum (1/p + 1/(p+2)):", round(sum(1 / p + 1 / (p + 2) for p in gemelos), 5))

# Primos en progresiones módulo 4
c1 = sum(1 for p in P if p % 4 == 1)
c3 = sum(1 for p in P if p % 4 == 3)
print(f"\nPrimos <= {N}: ≡1 mod 4: {c1},  ≡3 mod 4: {c3}")

print("""
PREGUNTAS
1. ¿pi(x)/(x/log x) tiende a 1? ¿Rápido o lento? (Teorema de los Números Primos, Fase 3A.)
2. ¿Por qué el hueco 6 es más frecuente que el 2 o el 4? Explícalo con congruencias módulo 3.
3. La suma de Brun crece muy lentamente. Brun probó que converge. ¿Qué dice eso de los gemelos?
4. ¿Hay más primos ≡3 que ≡1 mod 4? Repite con N = 10^7 (sesgo de Chebyshev, Lab 05).
5. Demuestra: todo hueco p_{n+1} - p_n con p_n > 2 es par; y existen huecos arbitrariamente grandes.
""")
