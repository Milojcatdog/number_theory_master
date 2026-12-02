"""Lab 04 · Órdenes y raíces primitivas (Burton cap. 8). Datos -> patrón -> conjetura."""
from math import gcd

from ntlib import criba, factorizar, orden, phi, raiz_primitiva

p = 13
print(f"Órdenes módulo {p}:", {a: orden(a, p) for a in range(1, p)})
conteo = {}
for a in range(1, p):
    d = orden(a, p)
    conteo[d] = conteo.get(d, 0) + 1
print("Cantidad de elementos por orden:", dict(sorted(conteo.items())))
print("phi(d) para d | 12:", {d: phi(d) for d in sorted(conteo)})

print("\nMenor raíz primitiva módulo p (p < 200):")
print({q: raiz_primitiva(q) for q in criba(200)})

print("\n¿Para qué n existe raíz primitiva? (n <= 60)")
tiene = [n for n in range(2, 61) if any(orden(a, n) == phi(n) for a in range(1, n) if gcd(a, n) == 1)]
print(" ", tiene)

# Conjetura de Artin: ¿2 es raíz primitiva para una proporción positiva de primos?
P = criba(200000)[1:]
for g in (2, 3, 5, 10):
    tot = sum(1 for q in P if q != g and q % g != 0 and all(pow(g, (q - 1) // r, q) != 1 for r in factorizar(q - 1)))
    print(f"Proporción de primos < 2·10^5 con {g} como raíz primitiva: {tot / len(P):.4f}")

print("""
PREGUNTAS
1. Conjetura: el número de elementos de orden d módulo p es phi(d) para cada d | p-1. Demuéstralo.
2. ¿Qué tienen en común los n con raíz primitiva? Conjetura y compara con el teorema de Gauss.
3. La proporción para g = 2 se acerca a la constante de Artin ≈ 0.3739558. Lee sobre la conjetura de Artin
   (Hooley la probó condicionalmente a la Hipótesis de Riemann generalizada).
4. ¿Por qué la proporción para g = 10 coincide con la de los primos p cuyo período decimal de 1/p es p-1?
""")
