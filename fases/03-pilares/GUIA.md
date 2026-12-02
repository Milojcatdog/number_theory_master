# Fase 3 · Los tres pilares (≈ 10–14 meses)

Al terminar esta fase tienes el contenido de teoría de números de una **maestría**.

## Orden recomendado

```
Meses 1–2   Variable compleja (Stein–Shakarchi)   ∥   3C Gouvêa caps. iniciales
Meses 3–7   3B Marcus                              ∥   3C Gouvêa (resto) + Serre, Course in Arithmetic I
Meses 8–12  3A Apostol                             ∥   repaso 3B con Milne / Sutherland
Meses 13–14 Examen tipo "qualifying"
```

Si tu interés central son los **primos** (gemelos, Polignac, Goldbach), invierte: 3A primero, luego 3B/3C.

---

## Prerrequisito · Variable compleja (8 semanas)
Stein & Shakarchi, *Complex Analysis*: cap. 1 (preliminares), 2 (Cauchy), 3 (meromorfas, residuos, log), 5 (funciones enteras, productos de Weierstrass — selección), 6 (Γ y ζ: **continuación analítica y ecuación funcional**), 7 (ζ y el TNP — se lee de nuevo con Apostol).

## 3A · Teoría analítica — Apostol

| Bloque | Capítulos | Ideas centrales |
|---|---|---|
| 1 | 1–2 | Convolución de Dirichlet, el anillo de funciones aritméticas, $\mu$, $\Lambda$, multiplicatividad |
| 2 | 3 | Promedios: suma de Euler, $\sum_{n\le x}\tau(n)$ (hipérbola de Dirichlet), $\sum\varphi(n)$ |
| 3 | 4 | Chebyshev $\pi(x)\asymp x/\log x$, Mertens, equivalencias del TNP |
| 4 | 6–7 | Caracteres de grupos abelianos finitos, **Dirichlet: infinitos primos en progresiones** |
| 5 | 8 | Funciones periódicas, sumas de Gauss, caracteres primitivos |
| 6 | 11–12 | Series de Dirichlet, productos de Euler, $\zeta(s)$ y $L(s,\chi)$, ecuación funcional |
| 7 | 13 | **Prueba analítica del TNP** |
| 8 *(opc.)* | 14 | Particiones |

Complementos: Murty, *Problems in Analytic Number Theory*; Pollack, *Not Always Buried Deep*; la prueba corta de Newman del TNP (Zagier, *Newman's short proof of the PNT*, Amer. Math. Monthly 1997).
Laboratorio: $\pi(x)$ vs $\operatorname{li}(x)$; sesgo de Chebyshev ($\pi(x;4,3)$ vs $\pi(x;4,1)$); gráfico de $\psi(x)-x$.

## 3B · Teoría algebraica — Marcus

| Bloque | Capítulos | Ideas centrales |
|---|---|---|
| 1 | 1 | Motivación: Fermat para primos regulares (caso especial) |
| 2 | 2 | Enteros algebraicos, norma, traza, discriminante, base entera, anillos cuadráticos y ciclotómicos |
| 3 | 3 | Dedekind, factorización única de ideales, $e,f,g$ y $\sum e_if_i=n$, ramificación y discriminante |
| 4 | 4 | Galois y descomposición: grupos de descomposición e inercia, Frobenius, **reciprocidad cuadrática de nuevo** |
| 5 | 5 | Cota de Minkowski, finitud del número de clases, **teorema de las unidades de Dirichlet** |
| 6 | 6–7 | Distribución de ideales, zeta de Dedekind, **fórmula analítica del número de clases** |
| 7 *(opc.)* | 8 | Densidad de Chebotarev, introducción a cuerpos de clases |

Herramienta: PARI/GP o Sage (`NumberField`, `class_group`, `factor`) para verificar cálculos — **después** de hacerlos a mano.

## 3C · Teoría p-ádica — Gouvêa (+ Serre)

| Bloque | Contenido |
|---|---|
| 1 | Valores absolutos, ultramétrica, Ostrowski |
| 2 | Construcción de $\mathbb{Q}_p$ por completación; $\mathbb{Z}_p$ como límite inverso; desarrollos $p$-ádicos |
| 3 | **Lema de Hensel** y aplicaciones (cuadrados en $\mathbb{Q}_p$, raíces de la unidad) |
| 4 | Análisis: series, $\exp_p$, $\log_p$, radio de convergencia, Strassmann |
| 5 | Extensiones finitas de $\mathbb{Q}_p$, extensión del valor absoluto, ramificación |
| 6 | $\mathbb{C}_p$ (lectura) |
| 7 | Serre, *A Course in Arithmetic*, parte I: símbolo de Hilbert, formas cuadráticas sobre $\mathbb{Q}_p$, **Hasse–Minkowski** |

Conexión personal: valuaciones $v_2(3n+1)$ y la dinámica de Collatz en $\mathbb{Z}_2$ (Lagarias, *The 3x+1 problem and its generalizations*).

## Criterio de salida · Examen tipo *qualifying* (6 h, en dos días)

- [ ] Analítica: prueba del TNP; Dirichlet para un módulo concreto; asintótica de $\sum_{n\le x}\tau(n)$.
- [ ] Algebraica: grupo de clases de $\mathbb{Q}(\sqrt{-23})$ y de $\mathbb{Q}(\sqrt{10})$ a mano; factorización de $p$ en $\mathbb{Q}(\zeta_n)$; unidad fundamental de $\mathbb{Q}(\sqrt{7})$.
- [ ] p-ádica: Hensel aplicado; qué elementos de $\mathbb{Q}_p$ son cuadrados; una forma cuadrática sin ceros en $\mathbb{Q}$ pero con ceros en todo $\mathbb{Q}_v$ — imposible por Hasse–Minkowski: explica por qué, y da el contraejemplo de Selmer $3x^3+4y^3+5z^3=0$ para cúbicas.
