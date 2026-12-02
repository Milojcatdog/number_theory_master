# Fase 2 · Transición a la teoría moderna (≈ 32–36 semanas)

Dos líneas **en paralelo**, en proporción aproximada 50/50 del tiempo semanal:

- **Línea Álg:** álgebra abstracta (Dummit & Foote; alternativa Artin; gratis Judson).
- **Línea TN:** Ireland & Rosen (I&R), *A Classical Introduction to Modern Number Theory*.

La línea Álg va unas semanas **adelante** de lo que I&R necesita.

## Plan por bloques

| Bloque | Semanas | Álgebra (D&F) | Ireland & Rosen | Lectura extra |
|---|---|---|---|---|
| 1 | 1–4 | Grupos: subgrupos, Lagrange, homomorfismos, cocientes (caps. 1–3) | Cap. 1: factorización única en $\mathbb{Z}$, $k[x]$, $\mathbb{Z}[i]$, $\mathbb{Z}[\omega]$ | — |
| 2 | 5–8 | Acciones, Sylow, grupos abelianos f.g. (caps. 4–5) | Cap. 2: aplicaciones (infinitud de primos, $\sum 1/p$); Cap. 3: congruencias | — |
| 3 | 9–12 | Anillos: ideales, cocientes, DIP, DFU, euclídeos (caps. 7–8) | Cap. 4: estructura de $U(\mathbb{Z}/n\mathbb{Z})$ | Conrad: *Cyclicity of $(\mathbb{Z}/p)^\times$* |
| 4 | 13–16 | Polinomios, irreducibilidad, Eisenstein (cap. 9) | Cap. 5: reciprocidad cuadrática; Cap. 6: sumas de Gauss cuadráticas | — |
| 5 | 17–21 | Cuerpos: extensiones, grado, cuerpos de descomposición, **cuerpos finitos** (cap. 13) | Cap. 7: cuerpos finitos; Cap. 8: sumas de Gauss y Jacobi | — |
| 6 | 22–27 | **Teoría de Galois** (cap. 14) | Cap. 9: reciprocidad cúbica y bicuadrática; Cap. 10: ecuaciones sobre cuerpos finitos | Stewart, *Galois Theory* si D&F se hace pesado |
| 7 | 28–31 | Módulos sobre DIP (cap. 12, básico) | Cap. 11: función zeta; Cap. 12: teoría algebraica de números | Cox, *Primes of the form $x^2+ny^2$*, §1–3 |
| 8 | 32–36 | Repaso | Cap. 13: cuerpos cuadráticos y ciclotómicos; (opc.) Caps. 15–16 | — |

## Software

Desde el bloque 4, instala **SageMath** (o PARI/GP). Experimentos sugeridos:
- Contar puntos de $x^3+y^3=1$ sobre $\mathbb{F}_p$ y compararlo con la fórmula de I&R cap. 8 en términos de sumas de Jacobi (para $p\equiv1\pmod 3$).
- Factorizar primos en $\mathbb{Z}[i]$ y $\mathbb{Z}[\omega]$ y ver la dependencia de $p\bmod 4$ y $p\bmod 3$.
- Calcular sumas de Gauss numéricamente y verificar $g^2=\left(\frac{-1}{p}\right)p$.

## Pruebas clave

1. $\mathbb{F}_q^\times$ es cíclico; existe un único cuerpo de $p^n$ elementos (salvo isomorfismo).
2. Reciprocidad cuadrática vía sumas de Gauss.
3. $|J(\chi,\lambda)|=\sqrt p$ y conteo de soluciones de $x^n+y^n=1$ en $\mathbb{F}_p$.
4. Teorema fundamental de Galois.
5. $\mathbb{Z}[i]$ es euclídeo; clasificación de primos gaussianos.
6. $\operatorname{Gal}(\mathbb{Q}(\zeta_n)/\mathbb{Q})\cong(\mathbb{Z}/n\mathbb{Z})^\times$.

## Criterio de salida

- [ ] Las 6 pruebas clave por escrito.
- [ ] Ejercicios de I&R: al menos 1/3 de cada capítulo 1–8.
- [ ] Puedes explicar por qué $\mathbb{Z}[\sqrt{-5}]$ no es DFU y qué son "ideales" como respuesta.
- [ ] Mini-ensayo (3–5 páginas, LaTeX): "Tres pruebas de la reciprocidad cuadrática y lo que enseña cada una".
