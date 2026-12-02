# Fase 1 · Teoría elemental de números (≈ 24–26 semanas)

**Texto guía:** Burton, *Elementary Number Theory*. Las referencias usan **temas** y no números de sección, porque varían entre ediciones (tu ejemplar es la impresión revisada de 1980; las ediciones 6.ª–7.ª tienen 16 capítulos). Ubica cada tema en tu índice.

**Complementos:** Niven–Zuckerman–Montgomery (NZM) para problemas más duros; Stein (gratis) para la parte computacional; *104 Number Theory Problems* para entrenamiento.

**Lecturas propias:** [L01](../../lecturas/L01-divisibilidad-y-euclides.md) · [L02](../../lecturas/L02-congruencias-y-Zn.md) · [L03](../../lecturas/L03-caja-de-herramientas.md)

## Plan semana a semana

### Unidad 1.1 · Fundamentos y divisibilidad (sem. 1–3)
| Sem. | Burton | Además | Práctica |
|---|---|---|---|
| 1 | Preliminares: buen orden, inducción, binomio | — | Ejercicios del capítulo; [P01 §A](../../practicas/P01-divisibilidad-primos.md) |
| 2 | Algoritmo de la división, $\gcd$, Bézout | **L01** §1–3 | P01 §B |
| 3 | Algoritmo de Euclides, ecuaciones diofánticas lineales | L01 §4–6 · [lab01](../../laboratorio/lab01_euclides.py) | P01 §C |

### Unidad 1.2 · Primos (sem. 4–5)
| 4 | Teorema fundamental de la aritmética, infinitud de primos | Pruebas de Euclides, Euler ($\sum 1/p$ diverge, ver NZM) | P01 §D |
| 5 | Criba de Eratóstenes, Goldbach (histórico), primos en progresiones (casos $4k+3$, $6k+5$) | [lab02](../../laboratorio/lab02_criba_primos.py) | P01 §E |

### Unidad 1.3 · Congruencias (sem. 6–8)
| 6 | Congruencias: propiedades, criterios de divisibilidad | **L02** §1–2 | [P02 §A](../../practicas/P02-congruencias.md) |
| 7 | Congruencias lineales; Teorema Chino del Resto | L02 §4 | P02 §B |
| 8 | Congruencias polinómicas módulo $p^k$ (Hensel elemental) | NZM §2.6 | P02 §C · [lab03](../../laboratorio/lab03_congruencias_crt.py) |

### Unidad 1.4 · Fermat, Wilson, Euler (sem. 9–10)
| 9 | Pequeño teorema de Fermat, pseudoprimos, Wilson | L02 §3 | P02 §D |
| 10 | Función $\varphi$ y teorema de Euler; RSA | Stein cap. 3 (criptografía) | P02 §E |

### Unidad 1.5 · Funciones aritméticas (sem. 11–12)
| 11 | $\tau$, $\sigma$, multiplicatividad; números perfectos | — | [P03 §A](../../practicas/P03-funciones-aritmeticas.md) |
| 12 | Möbius e inversión; parte entera; $v_p(n!)$ | L03 §3 | P03 §B |

### Unidad 1.6 · Raíces primitivas (sem. 13–15)
| 13 | Orden de un entero, propiedades | L02 §5 | [P04 §A](../../practicas/P04-raices-primitivas-reciprocidad.md) |
| 14 | Existencia de raíces primitivas módulo $p$ | Contar elementos de cada orden: $\sum_{d\mid n}\varphi(d)=n$ | P04 §B · [lab04](../../laboratorio/lab04_ordenes_raices.py) |
| 15 | Módulos compuestos ($n=2,4,p^k,2p^k$); índices | — | P04 §C |

### Unidad 1.7 · Reciprocidad cuadrática (sem. 16–18)
| 16 | Residuos cuadráticos, Legendre, criterio de Euler | — | P04 §D |
| 17 | Lema de Gauss, $\left(\frac{2}{p}\right)$, **reciprocidad cuadrática** (prueba de Eisenstein por conteo de puntos reticulares) | K. Conrad, blurb sobre pruebas de RC | P04 §E · [lab05](../../laboratorio/lab05_residuos_cuadraticos.py) |
| 18 | Símbolo de Jacobi; módulos compuestos | Aplicación: test de Solovay–Strassen | P04 §F |

### Unidad 1.8 · Ecuaciones diofánticas no lineales (sem. 19–21)
| 19 | Ternas pitagóricas; método de la cuerda | — | [P05 §A](../../practicas/P05-problemas-mixtos.md) |
| 20 | Descenso: $x^4+y^4=z^2$; Fermat $n=4$ | L03 §5 | P05 §B |
| 21 | Sumas de dos cuadrados (prueba de Zagier en una frase y prueba de Thue) y de cuatro (Lagrange) | — | P05 §C |

### Unidad 1.9 · Fracciones continuas y Pell (sem. 22–23)
| 22 | Fracciones continuas finitas e infinitas, convergentes | — | Ejercicios de Burton |
| 23 | Ecuación de Pell $x^2-dy^2=1$ | Conexión con unidades de $\mathbb{Z}[\sqrt d]$ (Fase 3B) | Ejercicios de Burton |

### Unidad 1.10 · Cierre (sem. 24–26)
| 24 | Números de Mersenne, Fermat, perfectos; apéndice TNP | L00 | — |
| 25 | **Repaso** y P05 §D (mixtos sin herramienta indicada) | L03 completa | P05 §D |
| 26 | **Examen de salida** | — | [examen](examen-salida.md) |

## Pruebas que debes poder reconstruir sin mirar

1. Algoritmo de la división y Bézout.
2. Unicidad de la factorización en primos.
3. Infinitud de primos (dos pruebas distintas).
4. Teorema Chino del Resto.
5. Fermat, Euler y Wilson.
6. Inversión de Möbius.
7. Existencia de raíces primitivas módulo $p$.
8. Criterio de Euler y lema de Gauss.
9. Reciprocidad cuadrática (al menos una prueba completa).
10. Ternas pitagóricas primitivas; $x^4+y^4=z^2$ sin soluciones.
11. Un primo $p\equiv1\pmod4$ es suma de dos cuadrados.

## Criterio de salida

- [ ] Las 11 pruebas anteriores, reconstruidas por escrito.
- [ ] P01–P05 resueltas en un 75 % o más.
- [ ] Examen de salida aprobado.
- [ ] Al menos 4 laboratorios hechos, cada uno con una conjetura formulada y demostrada.
