# Lectura 0 · Panorama: ¿qué es la teoría de números?

*Tiempo estimado: 30 minutos. Sin prerrequisitos.*

## Preguntas que un niño entiende y nadie sabe responder

La teoría de números estudia los enteros. Es la rama de la matemática donde la distancia entre *enunciar* y *demostrar* es más grande:

- **Primos gemelos.** ¿Hay infinitos primos $p$ con $p+2$ también primo? (3 y 5, 11 y 13, 41 y 43…). Abierto. Desde 2013 (Zhang, luego Maynard y Tao) sabemos que hay infinitos pares de primos a distancia $\le 246$.
- **Goldbach.** ¿Todo par $\ge 4$ es suma de dos primos? Abierto. La versión impar (todo impar $\ge 7$ es suma de tres primos) fue demostrada por Helfgott en 2013.
- **Collatz.** Itera $n\mapsto n/2$ si $n$ es par y $n\mapsto 3n+1$ si es impar. ¿Siempre llegas a 1? Abierto.
- **Fermat.** $x^n+y^n=z^n$ no tiene soluciones enteras positivas para $n\ge 3$. Enunciado en 1637, demostrado por Wiles en 1994 usando curvas elípticas y formas modulares: la matemática de la Fase 6 de este programa.

Lección: las preguntas elementales necesitan herramientas que no tienen nada de elementales. Por eso el programa avanza hacia álgebra, análisis y geometría.

## Las tres grandes ramas

### Analítica: contar con análisis
¿Cuántos primos hay hasta $x$? El **Teorema de los Números Primos** dice
$$\pi(x)\sim \frac{x}{\log x}.$$
La prueba usa la función zeta de Riemann $\zeta(s)=\sum n^{-s}$ como función de variable **compleja**. La conexión es el producto de Euler
$$\sum_{n\ge1}\frac1{n^s}=\prod_{p}\frac{1}{1-p^{-s}},$$
que es el teorema fundamental de la aritmética escrito en lenguaje analítico. La Hipótesis de Riemann es la pregunta más famosa del área.

### Algebraica: ampliar el universo
¿Qué primos son suma de dos cuadrados? Respuesta (Fermat): $p=2$ y los $p\equiv 1\pmod 4$. La prueba moderna sale de factorizar en los enteros gaussianos $\mathbb{Z}[i]$:
$$p=a^2+b^2=(a+bi)(a-bi).$$
Al pasar de $\mathbb{Z}$ a anillos como $\mathbb{Z}[i]$ o $\mathbb{Z}[\sqrt{-5}]$ descubrimos que la factorización única puede fallar:
$$6=2\cdot 3=(1+\sqrt{-5})(1-\sqrt{-5}).$$
Kummer y Dedekind lo arreglaron inventando los **ideales**. El "grado de fallo" se mide con un grupo finito, el **grupo de clases**.

### p-ádica: mirar un primo a la vez
Fija un primo $p$. Dos enteros son "$p$-cercanos" si su diferencia es divisible por una potencia alta de $p$. Con esa distancia, $1+p+p^2+p^3+\cdots$ converge (a $\frac1{1-p}$). Completando $\mathbb{Q}$ con esta distancia aparecen los números $p$-ádicos $\mathbb{Q}_p$. Resolver una ecuación en $\mathbb{Q}_p$ equivale a resolverla módulo $p, p^2, p^3, \dots$ a la vez. El **principio local-global** pregunta: si una ecuación tiene solución en $\mathbb{R}$ y en cada $\mathbb{Q}_p$, ¿la tiene en $\mathbb{Q}$? A veces sí (formas cuadráticas, Hasse–Minkowski), a veces no (y medir el fallo lleva a la frontera de la investigación).

### Y donde se juntan: geometría aritmética
Las **curvas elípticas** $y^2=x^3+ax+b$ tienen puntos racionales que forman un grupo abeliano finitamente generado (Mordell). Ahí se mezclan las tres ramas: funciones $L$ (analítica), reducción módulo $p$ y cuerpos de números (algebraica), y curvas sobre $\mathbb{Q}_p$ (local). La conjetura de Birch y Swinnerton-Dyer vive aquí.

## Por qué el programa está ordenado así

1. **Burton** te da el lenguaje (congruencias) y el instinto.
2. **Ireland & Rosen y el álgebra abstracta** te muestran que las congruencias son aritmética en anillos ($\mathbb{Z}/n\mathbb{Z}$, $\mathbb{F}_q$) y que vale la pena ampliar $\mathbb{Z}$.
3. **Apostol, Marcus y Gouvêa** abren las tres ramas.
4. **Lo demás** es especialización.

Un mismo objeto reaparece en cada etapa con más estructura:
$$\mathbb{Z}/p\mathbb{Z}\ \longrightarrow\ \mathbb{F}_{p^n}\ \longrightarrow\ \mathcal{O}_K/\mathfrak{p}\ \longrightarrow\ \mathbb{Z}_p\ \longrightarrow\ \text{representaciones de }\operatorname{Gal}(\overline{\mathbb{Q}}/\mathbb{Q}).$$

## Para pensar antes de empezar

1. Calcula a mano qué primos $p<50$ son suma de dos cuadrados. ¿Ves el patrón módulo 4?
2. ¿Por qué ningún entero de la forma $4k+3$ puede ser suma de dos cuadrados? (Pista: ¿qué valores toma $x^2$ módulo 4?)
3. Verifica que $2$, $3$, $1\pm\sqrt{-5}$ no se pueden factorizar más en $\mathbb{Z}[\sqrt{-5}]$ usando la norma $N(a+b\sqrt{-5})=a^2+5b^2$.

La respuesta a la pregunta 2 es tu primera demostración del programa: guárdala en `soluciones/`.
