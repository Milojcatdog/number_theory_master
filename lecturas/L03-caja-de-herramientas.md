# Lectura 3 · La caja de herramientas del teórico de números

*Vuelve a esta lectura muchas veces mientras estudias Burton. El objetivo de esta etapa es que estas preguntas te salgan solas.*

Ante cualquier enunciado sobre enteros, recorre esta lista:

| Pregunta | Herramienta | Cuándo sospecharla |
|---|---|---|
| ¿Puedo factorizar? | TFA, $\gcd$, Euclides | Productos, $a^2-b^2$, $x^n-1$, "es primo", "es cuadrado perfecto" |
| ¿Qué pasa módulo algo? | Congruencias | "No existen soluciones", sumas de potencias |
| ¿Qué potencia de $p$ divide? | Valuaciones $v_p$ | Factoriales, coeficientes binomiales, $a^n-b^n$, "divide exactamente" |
| ¿Cuál es el orden? | $\operatorname{ord}_n(a)$ | $p\mid a^k-1$, primos que dividen $a^n\pm1$ |
| ¿Hay una solución más pequeña? | Descenso infinito | Ecuaciones homogéneas, Fermat $n=4$ |
| ¿Puedo pegar condiciones locales? | CRT | Construcciones de existencia, "existen $n$ consecutivos con…" |
| ¿Puedo acotar? | Desigualdades | Ecuaciones con pocas soluciones, $n!+1=m^2$ |
| ¿Puedo contar de dos maneras? | Doble conteo, sumas sobre divisores | Identidades con $\sum_{d\mid n}$ |

## Ejemplos resueltos, una herramienta cada uno

### 1. Módulo: $x^2+y^2=4z+3$ no tiene soluciones
Cuadrados módulo 4 son $0,1$; suma de dos cuadrados $\in\{0,1,2\}\pmod 4$. $\blacksquare$
*Moraleja:* elige el módulo donde las potencias toman pocos valores (cuadrados: 3, 4, 8; cubos: 7, 9; cuartas: 16, 5).

### 2. Factorización: $n^4+4$ es compuesto para $n>1$
Identidad de Sophie Germain: $n^4+4=(n^2+2n+2)(n^2-2n+2)$ y para $n>1$ el factor menor es $(n-1)^2+1\ge 2$. $\blacksquare$

### 3. Valuaciones: la fórmula de Legendre
$$v_p(n!)=\sum_{k\ge1}\left\lfloor\frac{n}{p^k}\right\rfloor.$$
Así $v_5(100!)=20+4=24$: $100!$ termina en 24 ceros. Consecuencia: $\binom{2n}{n}$ es divisible por cada primo $p\in(n,2n]$, y $v_p\binom{2n}{n}$ es el número de "llevadas" al sumar $n+n$ en base $p$ (Kummer).

**Lema LTE (Lifting The Exponent).** Si $p$ es primo impar, $p\mid a-b$ y $p\nmid ab$, entonces
$$v_p(a^n-b^n)=v_p(a-b)+v_p(n).$$
(Para $p=2$ hay una versión con un término extra.) Este lema es *exactamente* el tipo de cálculo de $v_2(3x+1)$ que aparece en Collatz, y es la puerta a los números $p$-ádicos.

### 4. Orden: los divisores primos de $2^{2^k}+1$
Si $p\mid F_k=2^{2^k}+1$, entonces $2^{2^k}\equiv-1$, así $2^{2^{k+1}}\equiv1$ y $\operatorname{ord}_p(2)=2^{k+1}$. Por Fermat, $2^{k+1}\mid p-1$. (Con residuos cuadráticos se mejora a $2^{k+2}\mid p-1$ para $k\ge2$.) Euler usó esto para hallar $641\mid F_5$.

### 5. Descenso: $\sqrt2$ es irracional, versión aritmética
Si $a^2=2b^2$ con $b\ge1$ mínimo, $a$ es par, $a=2a'$, luego $b^2=2a'^2$ con $a'<b$: otra solución con segunda coordenada menor. Contradicción. $\blacksquare$
Mismo esquema (más trabajo) para $x^4+y^4=z^2$.

### 6. CRT: hay 1000 enteros consecutivos ninguno libre de cuadrados
Elige primos distintos $p_1,\dots,p_{1000}$ y resuelve $x\equiv -i\pmod{p_i^2}$. Entonces $p_i^2\mid x+i$ para cada $i$. $\blacksquare$

## Cuadro de decisión rápida

```
¿Enunciado de inexistencia?          → módulo pequeño, luego descenso
¿"p divide a^n - 1"?                → orden multiplicativo + Fermat
¿Factoriales o binomiales?          → Legendre / Kummer / v_p
¿Existencia con condiciones?        → CRT
¿Ecuación polinómica en enteros?    → factorizar (quizá en Z[i] o Z[ω]), acotar
¿Suma sobre divisores?              → multiplicatividad, Möbius
```

## Práctica

Los problemas de [`practicas/P05-problemas-mixtos.md`](../practicas/P05-problemas-mixtos.md) **no indican la herramienta**. Para cada uno, escribe primero en una línea qué herramienta crees que funciona y por qué, y luego resuélvelo.
