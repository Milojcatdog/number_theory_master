# Roadmap completo

Cada fase tiene: **objetivo**, **prerrequisitos**, **texto guía**, **complementos**, **contenido**, **práctica** y **criterio de salida**. No pases de fase hasta cumplir el criterio de salida: es la única garantía de que la fase siguiente será legible.

Detalle semana a semana en [`fases/`](fases/). Libros y enlaces en [`BIBLIOGRAFIA.md`](BIBLIOGRAFIA.md).

---

## Fase 0 · Reactivación (6–8 semanas)

**Objetivo.** Recuperar la fluidez para leer y escribir demostraciones, y repasar lo mínimo de álgebra lineal, cálculo y conjuntos que se usa desde el día uno.

**Guía:** [`fases/00-reactivacion/GUIA.md`](fases/00-reactivacion/GUIA.md) · **Diagnóstico:** [`diagnostico.md`](fases/00-reactivacion/diagnostico.md)

- **Texto guía:** Hammack, *Book of Proof* (gratis) o Velleman, *How to Prove It*.
- **Contenido:** lógica y cuantificadores; técnicas de prueba (directa, contrarrecíproco, contradicción, casos, inducción simple y fuerte, buen orden); conjuntos, funciones, relaciones de equivalencia y clases; cardinalidad; repaso de álgebra lineal (espacios vectoriales, bases, determinantes) y de series (convergencia, comparación, integral).
- **Práctica:** [`practicas/P00-demostraciones.md`](practicas/P00-demostraciones.md).
- **Salida:** escribes sin ayuda pruebas limpias por inducción fuerte y por contradicción; entiendes una relación de equivalencia y su conjunto cociente; resuelves el 80 % de P00.

---

## Fase 1 · Teoría elemental de números (5–6 meses)

**Objetivo.** Dominar la teoría clásica y, sobre todo, adquirir **instinto**: ante un enunciado sobre enteros, saber qué herramienta probar (factorización, congruencias, valuaciones, orden multiplicativo, descenso, CRT). Ver [`lecturas/L03-caja-de-herramientas.md`](lecturas/L03-caja-de-herramientas.md).

**Guía:** [`fases/01-elemental/GUIA.md`](fases/01-elemental/GUIA.md)

- **Texto guía:** Burton, *Elementary Number Theory* (tu ejemplar).
- **Alternativa/complemento:** Niven–Zuckerman–Montgomery, *An Introduction to the Theory of Numbers* (más exigente, mejores problemas); Stein, *Elementary Number Theory* (gratis, con Sage).
- **Problemas extra:** Andreescu–Andrica–Feng, *104 Number Theory Problems*.

| Unidad | Tema | Semanas |
|---|---|---|
| 1.1 | Inducción, binomio, divisibilidad, mcd, Euclides, Bézout, ecuaciones lineales | 3 |
| 1.2 | Primos, teorema fundamental, criba, infinitud de primos | 2 |
| 1.3 | Congruencias, $\mathbb{Z}/n\mathbb{Z}$, congruencias lineales, Teorema Chino del Resto | 3 |
| 1.4 | Fermat, Wilson, Euler, pseudoprimos, RSA | 2 |
| 1.5 | Funciones aritméticas: $\tau,\sigma,\varphi,\mu$, inversión de Möbius, parte entera, Legendre $v_p(n!)$ | 2 |
| 1.6 | Orden, raíces primitivas, índices, estructura de $(\mathbb{Z}/n\mathbb{Z})^\times$ | 3 |
| 1.7 | Residuos cuadráticos, Legendre, criterio de Euler, lema de Gauss, **reciprocidad cuadrática**, Jacobi | 3 |
| 1.8 | Ecuaciones diofánticas: ternas pitagóricas, descenso, $x^4+y^4=z^2$, sumas de dos y cuatro cuadrados | 3 |
| 1.9 | Fracciones continuas y ecuación de Pell | 2 |
| 1.10 | Primos especiales (Mersenne, Fermat, perfectos) y apéndice TNP | 1 |

- **Práctica:** [`practicas/P01`](practicas/) a [`P05`](practicas/) + ejercicios seleccionados de Burton + laboratorios [`laboratorio/`](laboratorio/).
- **Salida:** (1) demuestras de memoria reciprocidad cuadrática (al menos una prueba), existencia de raíces primitivas módulo $p$, y el teorema de los dos cuadrados; (2) resuelves un problema elemental nuevo explicando por qué elegiste la herramienta; (3) examen de salida de la fase.

---

## Fase 2 · Transición a la teoría moderna (7–9 meses)

Dos líneas en paralelo: **álgebra abstracta** (la necesitas para todo lo que sigue) y **Ireland & Rosen**.

**Guía:** [`fases/02-transicion/GUIA.md`](fases/02-transicion/GUIA.md)

### 2-Álg · Álgebra abstracta (en paralelo)
- **Texto guía:** Dummit & Foote, *Abstract Algebra* (referencia) o Artin, *Algebra*. Gratis: Judson, *Abstract Algebra: Theory and Applications*.
- **Contenido:** grupos (Lagrange, homomorfismos, cocientes, acciones, Sylow, grupos abelianos finitamente generados); anillos (ideales, cocientes, DIP, DFU, dominios euclídeos, anillos de polinomios, Eisenstein); módulos sobre DIP (lo básico); cuerpos (extensiones, grado, cuerpos de descomposición, cuerpos finitos); **teoría de Galois** completa (correspondencia, ciclotómicos, solubilidad).

### 2-TN · Ireland & Rosen, *A Classical Introduction to Modern Number Theory*
- Caps. 1–8 completos: factorización única en $\mathbb{Z}[i]$, $\mathbb{Z}[\omega]$, $k[x]$; estructura de $U(\mathbb{Z}/n\mathbb{Z})$; reciprocidad; sumas de Gauss; cuerpos finitos; sumas de Jacobi.
- Caps. 9–11: reciprocidad cúbica y bicuadrática, ecuaciones sobre cuerpos finitos, función zeta de una variedad (Weil para curvas diagonales).
- Caps. 12–13: introducción a la teoría algebraica, cuerpos cuadráticos y ciclotómicos.
- Opcional en esta fase: caps. 15–16 (Bernoulli, $L$ de Dirichlet).

- **Salida:** calculas $\#\{(x,y)\in\mathbb{F}_p^2 : x^3+y^3=1\}$ con sumas de Jacobi; pruebas reciprocidad cuadrática con sumas de Gauss; dominas la correspondencia de Galois y sabes por qué $\mathbb{Z}[\sqrt{-5}]$ no es DFU.

---

## Fase 3 · Los tres pilares (10–14 meses)

**Guía:** [`fases/03-pilares/GUIA.md`](fases/03-pilares/GUIA.md)

Recomendado: **3B y 3C en paralelo primero** (se refuerzan mutuamente), luego **3A** cuando tengas variable compleja. Si tu interés principal son los primos (gemelos, Polignac, Goldbach), puedes priorizar 3A.

### Prerrequisito: variable compleja
Stein & Shakarchi, *Complex Analysis*, caps. 1–3 y 5–7 (holomorfía, Cauchy, residuos, continuación analítica, $\Gamma$ y $\zeta$). ~8 semanas. Imprescindible antes de Apostol caps. 11–13.

### 3A · Teoría analítica — Apostol, *Introduction to Analytic Number Theory*
Caps. 1–4 (convolución de Dirichlet, promedios, Chebyshev, Mertens), 6–7 (caracteres, **teorema de Dirichlet**), 8 (sumas de Gauss), 11–13 (series de Dirichlet, $\zeta$ y $L$, **prueba analítica del TNP**), 14 (particiones, opcional).
Complemento: Murty, *Problems in Analytic Number Theory*; Tenenbaum (más avanzado).

### 3B · Teoría algebraica — Marcus, *Number Fields*
Caps. 1–5 completos (anillos de enteros, norma/traza/discriminante, factorización de ideales, ramificación, Galois y descomposición, grupo de clases, unidades de Dirichlet), cap. 6–7 (distribución de ideales, zeta de Dedekind, fórmula del número de clases). Los ejercicios de Marcus son el corazón del libro: hazlos.
Complemento: notas de Milne *Algebraic Number Theory*; Murty–Esmonde, *Problems in Algebraic Number Theory*; blurbs de K. Conrad.

### 3C · Teoría p-ádica — Gouvêa, *p-adic Numbers: An Introduction*
Valores absolutos, Ostrowski, construcción de $\mathbb{Q}_p$ y $\mathbb{Z}_p$, lema de Hensel, análisis elemental (series, $\exp_p$, $\log_p$), extensiones finitas de $\mathbb{Q}_p$, $\mathbb{C}_p$. Principio local-global: Hasse–Minkowski para formas cuadráticas (Serre, *A Course in Arithmetic*, parte I).

- **Salida (equivale a "maestría")**: examen tipo *qualifying* con las tres áreas: probar el TNP; calcular el grupo de clases de $\mathbb{Q}(\sqrt{-23})$ con la cota de Minkowski; factorizar $p\mathcal{O}_K$ en un cuerpo ciclotómico; resolver una congruencia con Hensel; explicar el principio local-global y un contraejemplo.

---

## Fase 4 · Nivel posgrado (12+ meses, elige 1–2 ramas)

**Guía:** [`fases/04-posgrado/GUIA.md`](fases/04-posgrado/GUIA.md)

- **4A Analítica:** Davenport, *Multiplicative Number Theory* (Siegel–Walfisz, gran criba, Bombieri–Vinogradov) → Iwaniec & Kowalski (selección) + Friedlander–Iwaniec, *Opera de Cribro*. **Ruta a primos gemelos / Polignac:** Selberg, GPY, Zhang, Maynard–Tao.
- **4B Algebraica:** Neukirch, *Algebraic Number Theory* caps. I–II, luego teoría de cuerpos de clases (Neukirch IV–VI o Milne, *Class Field Theory*); Cassels–Fröhlich como complemento.
- **4C Local:** Serre, *Local Fields* (ramificación superior, cohomología de grupos, CFT local).
- **Transversal:** álgebra conmutativa (Atiyah–Macdonald) — necesaria para 4B, 4C y Fase 5.

---

## Fase 5 · Curvas elípticas y diofánticas (8–10 meses)

**Guía:** [`fases/05-curvas-elipticas/GUIA.md`](fases/05-curvas-elipticas/GUIA.md)

Silverman & Tate, *Rational Points on Elliptic Curves* (rápido, concreto) → Silverman, *The Arithmetic of Elliptic Curves* caps. I–X (Mordell–Weil, alturas, curvas sobre cuerpos locales, Selmer y Sha, descenso). Complemento: Washington, *Elliptic Curves: Number Theory and Cryptography*; curso MIT 18.783 de Sutherland.

---

## Fase 6 · Frontera (abierta)

**Guía:** [`fases/06-investigacion/GUIA.md`](fases/06-investigacion/GUIA.md)

Formas modulares (Diamond–Shurman; Serre *A Course in Arithmetic* parte II), funciones $L$, representaciones de Galois, teoría de Iwasawa (Washington, *Cyclotomic Fields*), cohomología de Galois (Serre), cribas modernas, geometría aritmética. Lectura de artículos y preprints (arXiv `math.NT`).

---

## Hilos transversales (todo el programa)

1. **Laboratorio computacional** — Python al inicio; SageMath / PARI/GP desde la Fase 2. Siempre: datos → patrón → conjetura → **prueba**.
2. **Escritura en LaTeX** — tus soluciones en `soluciones/`.
3. **Exposiciones** — una vez por unidad, explica un teorema en voz alta (o por escrito) como si dieras clase.
4. **Formalización (opcional)** — Lean 4 + mathlib: formalizar resultados de la Fase 1 es un excelente entrenamiento de rigor.
5. **Historia** — Weil, *Number Theory: An Approach Through History*; da sentido a por qué existen las definiciones.
