# Burton: el eje del programa

**Libro principal:** David M. Burton, *Elementary Number Theory* (tu ejemplar: impresión revisada de 1980, 13 capítulos + apéndice). Avanzamos capítulo por capítulo. Cuando un tema pide más teoría de la que Burton da, **entra otro texto en ese momento**, solo lo necesario, y volvemos a Burton.

Cada tema está escrito con la [plantilla de 9 partes](../PLANTILLA-TEMA.md): en una frase → aterrizaje → intuición → teoría → para qué sirve → cuándo acudir → hacia dónde lleva → práctica → autoevaluación.

> Los números de tema son propios del curso, no de las secciones de Burton. En cada tema se indica qué buscar en el índice de tu ejemplar.

**Estado:** ✅ escrito · 🔜 se escribe al llegar a ese capítulo

**Antes de empezar:** lee la [Lectura 0 (panorama)](../lecturas/L00-panorama.md) y, si quieres saber qué tan oxidado estás, haz el [diagnóstico](../fases/00-reactivacion/diagnostico.md).

---

## Capítulo 1 · Preliminares (≈ 2 semanas)

| Tema | Estado |
|---|---|
| [1.1 Buen orden e inducción](cap01/1.1-buen-orden-e-induccion.md) | ✅ |
| [1.2 El teorema del binomio](cap01/1.2-teorema-del-binomio.md) | ✅ |

- **Práctica:** [P01 §A](../practicas/P01-divisibilidad-primos.md) · [lab00](../laboratorio/lab00_induccion.py)
- **Entra otro texto si…** una técnica de demostración (contradicción, contrarrecíproco, inducción fuerte) se te resiste → Hammack, *Book of Proof*, caps. 4–6 y 10, con la práctica [P00](../practicas/P00-demostraciones.md). Es la antigua "Fase 0", ahora como apoyo a demanda.

## Capítulo 2 · Divisibilidad (≈ 3 semanas)

| Tema | Estado |
|---|---|
| [2.1 El algoritmo de la división](cap02/2.1-algoritmo-de-la-division.md) | ✅ |
| [2.2 Máximo común divisor y Bézout](cap02/2.2-mcd-y-bezout.md) | ✅ |
| [2.3 El algoritmo de Euclides](cap02/2.3-algoritmo-de-euclides.md) | ✅ |
| [2.4 Ecuaciones diofánticas lineales](cap02/2.4-ecuaciones-diofanticas-lineales.md) | ✅ |

- **Práctica:** P01 §B–C · [lab01](../laboratorio/lab01_euclides.py)

## Capítulo 3 · Primos y su distribución (≈ 2 semanas)

| Tema | Estado |
|---|---|
| 3.1 El teorema fundamental de la aritmética | 🔜 |
| 3.2 Infinitud de primos y criba de Eratóstenes | 🔜 |
| 3.3 Goldbach, gemelos y otros problemas abiertos | 🔜 |

- **Práctica:** P01 §D–E · [lab02](../laboratorio/lab02_criba_primos.py)
- **Entra otro texto:** para la divergencia de $\sum 1/p$, Niven–Zuckerman–Montgomery cap. 8 o Apostol cap. 1.

## Capítulo 4 · Congruencias (≈ 3 semanas)

| Tema | Estado |
|---|---|
| 4.1 Congruencias y el anillo $\mathbb{Z}/n\mathbb{Z}$ | 🔜 (mientras: [Lectura 2](../lecturas/L02-congruencias-y-Zn.md)) |
| 4.2 Criterios de divisibilidad | 🔜 |
| 4.3 Congruencias lineales | 🔜 |
| 4.4 Teorema chino del resto | 🔜 |

- **Práctica:** [P02 §A–C](../practicas/P02-congruencias.md) · [lab03](../laboratorio/lab03_congruencias_crt.py)
- **Entra otro texto:** qué es un **anillo** y un anillo cociente → Judson, *Abstract Algebra: Theory and Applications*, cap. 16 (anillos), solo definiciones y ejemplos.

## Capítulo 5 · El teorema de Fermat (≈ 2 semanas)

| Tema | Estado |
|---|---|
| 5.1 El método de factorización de Fermat | 🔜 |
| 5.2 El pequeño teorema de Fermat y los pseudoprimos | 🔜 |
| 5.3 El teorema de Wilson | 🔜 |

- **Práctica:** P02 §D · lab03 (pseudoprimos, Carmichael)
- **Entra otro texto:** **grupos** y el teorema de Lagrange → Judson, caps. 3, 4 y 6. Aquí Fermat se vuelve "el orden de un elemento divide al orden del grupo".

## Capítulo 6 · Funciones aritméticas (≈ 2 semanas)

| Tema | Estado |
|---|---|
| 6.1 Las funciones $\tau$ y $\sigma$ | 🔜 |
| 6.2 La función de Möbius y la fórmula de inversión | 🔜 |
| 6.3 La función parte entera (y la fórmula de Legendre) | 🔜 |

- **Práctica:** [P03](../practicas/P03-funciones-aritmeticas.md)
- **Entra otro texto:** convolución de Dirichlet → Apostol, *Introduction to Analytic Number Theory*, cap. 2 (primer contacto con la teoría analítica).

## Capítulo 7 · La generalización de Euler (≈ 2 semanas)

| Tema | Estado |
|---|---|
| 7.1 La función $\varphi$ de Euler | 🔜 |
| 7.2 El teorema de Euler | 🔜 |
| 7.3 Propiedades de $\varphi$ | 🔜 |
| 7.4 Aplicación: criptografía RSA (complemento) | 🔜 |

- **Práctica:** P02 §E
- **Entra otro texto:** para RSA, Stein, *Elementary Number Theory* (gratis), cap. 3.

## Capítulo 8 · Raíces primitivas e índices (≈ 3 semanas)

| Tema | Estado |
|---|---|
| 8.1 El orden de un entero módulo $n$ | 🔜 |
| 8.2 Raíces primitivas para primos | 🔜 |
| 8.3 Números compuestos con raíces primitivas | 🔜 |
| 8.4 La teoría de índices | 🔜 |

- **Práctica:** [P04 §A–C](../practicas/P04-raices-primitivas-reciprocidad.md) · [lab04](../laboratorio/lab04_ordenes_raices.py)
- **Entra otro texto:** grupos cíclicos y **cuerpos finitos** → Ireland & Rosen caps. 4 y 7. Primer paso fuerte hacia la teoría moderna.

## Capítulo 9 · Reciprocidad cuadrática (≈ 3 semanas)

| Tema | Estado |
|---|---|
| 9.1 El criterio de Euler | 🔜 |
| 9.2 El símbolo de Legendre y el lema de Gauss | 🔜 |
| 9.3 La ley de reciprocidad cuadrática | 🔜 |
| 9.4 Congruencias cuadráticas con módulo compuesto; símbolo de Jacobi | 🔜 |

- **Práctica:** P04 §D–F · [lab05](../laboratorio/lab05_residuos_cuadraticos.py)
- **Entra otro texto:** **sumas de Gauss** → Ireland & Rosen caps. 5–6 (una segunda prueba, la que se generaliza).

## Capítulo 10 · Números perfectos (≈ 1 semana)

| Tema | Estado |
|---|---|
| 10.1 La búsqueda de números perfectos | 🔜 |
| 10.2 Primos de Mersenne | 🔜 |
| 10.3 Números de Fermat | 🔜 |

- **Práctica:** P03 §A (perfectos) · P04 #19 (Pépin)

## Capítulo 11 · La conjetura de Fermat (≈ 2 semanas)

| Tema | Estado |
|---|---|
| 11.1 Ternas pitagóricas | 🔜 |
| 11.2 Descenso infinito y el caso $n=4$ | 🔜 |
| 11.3 El último teorema de Fermat: historia y demostración de Wiles (panorama) | 🔜 |

- **Práctica:** [P05 §A–B](../practicas/P05-problemas-mixtos.md)
- **Entra otro texto:** factorización única en $\mathbb{Z}[i]$ y $\mathbb{Z}[\omega]$ → Ireland & Rosen cap. 1 y cap. 17 (Fermat para $n=3$).

## Capítulo 12 · Representación como suma de cuadrados (≈ 2 semanas)

| Tema | Estado |
|---|---|
| 12.1 Primos que son suma de dos cuadrados | 🔜 |
| 12.2 Enteros que son suma de dos cuadrados | 🔜 |
| 12.3 Suma de cuatro cuadrados (Lagrange) y de tres | 🔜 |

- **Práctica:** P05 §C
- **Entra otro texto:** enteros gaussianos como anillo euclídeo → Ireland & Rosen cap. 1; teorema de Minkowski (geometría de números) → Marcus cap. 5, como adelanto.

## Capítulo 13 · Fibonacci y fracciones continuas (≈ 3 semanas)

| Tema | Estado |
|---|---|
| 13.1 La sucesión de Fibonacci y sus identidades | 🔜 |
| 13.2 Fracciones continuas finitas | 🔜 |
| 13.3 Fracciones continuas infinitas | 🔜 |
| 13.4 La ecuación de Pell | 🔜 |

- **Entra otro texto:** unidades de $\mathbb{Z}[\sqrt d]$ → Marcus cap. 5 (teorema de las unidades de Dirichlet), como adelanto de la teoría algebraica.

## Apéndice · El teorema de los números primos (≈ 1 semana)

| Tema | Estado |
|---|---|
| A.1 El teorema de los números primos: enunciado, historia e ideas de la prueba | 🔜 |

- **Entra otro texto:** Apostol cap. 4 (Chebyshev, versión elemental) y la prueba corta de Newman (Zagier, 1997).

---

## Cierre de Burton

1. Problemas mixtos sin herramienta indicada: [P05 §D](../practicas/P05-problemas-mixtos.md), usando tu [índice "cuándo usar qué"](../CUANDO-USAR.md).
2. [Examen de salida](examen-salida.md).
3. Decidimos juntos la siguiente etapa del [roadmap](../ROADMAP.md) según lo que más te haya atraído: la rama algebraica (Ireland & Rosen → Marcus), la analítica (Apostol) o la p-ádica (Gouvêa).
