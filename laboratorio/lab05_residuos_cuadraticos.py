"""Lab 05 · Residuos cuadráticos y reciprocidad (Burton cap. 9)."""
from ntlib import criba, jacobi, legendre

P = criba(100)[1:]  # primos impares

print("¿Para qué primos p es a un residuo cuadrático? (a = -1, 2, 3, 5)")
for a in (-1, 2, 3, 5):
    si = [p for p in P if p != abs(a) and legendre(a, p) == 1]
    print(f"  a={a:>2}: {si}")
    print(f"         restos módulo {4 * abs(a) if a != -1 else 4}: {sorted({p % (4 * abs(a) if a != -1 else 4) for p in si})}")

print("\nTabla de (p/q)(q/p) para primos impares p < q < 40:")
Q = [p for p in P if p < 40]
for p in Q:
    fila = []
    for q in Q:
        fila.append(" ." if q <= p else f"{legendre(p, q) * legendre(q, p):>2}")
    print(f"  p={p:>2}: {' '.join(fila)}")
print("  columnas q =", Q)

print("\nComprobación: (1001/9907) =", jacobi(1001, 9907), "  (219/383) =", jacobi(219, 383))

# Sesgo de Chebyshev
Pg = criba(10**6)
c1 = c3 = 0
cambios = []
lider = None
for p in Pg[1:]:
    if p % 4 == 1:
        c1 += 1
    else:
        c3 += 1
    nuevo = "3" if c3 > c1 else ("1" if c1 > c3 else "=")
    if nuevo != lider and nuevo != "=":
        cambios.append(p)
        lider = nuevo
print("\nPrimos donde cambia el líder entre ≡1 y ≡3 (mod 4), p < 10^6:", cambios)

print("""
PREGUNTAS
1. Para cada a, ¿la condición "a es residuo módulo p" depende solo de p módulo 4|a|? Conjetura.
2. En la tabla, ¿cuándo aparece -1? Formula la ley de reciprocidad cuadrática a partir de los datos.
3. Demuestra la ley (Lema de Gauss + conteo de puntos reticulares de Eisenstein).
4. Sesgo de Chebyshev: los primos ≡3 mod 4 casi siempre van ganando, pero no siempre. ¿Dónde se adelanta
   la clase ≡1 por primera vez? (Rubinstein–Sarnak explican el sesgo con la Hipótesis de Riemann generalizada.)
""")
