# Lectura 1 · Divisibilidad, el algoritmo de Euclides y Bézout

*Acompaña la Unidad 1.1. Tiempo: 1–2 sesiones. Hazla con lápiz.*

## 1. El punto de partida: división con resto

**Teorema (algoritmo de la división).** Si $a,b\in\mathbb{Z}$ y $b>0$, existen enteros únicos $q,r$ con
$$a=qb+r,\qquad 0\le r<b.$$

*Prueba.* **Existencia.** El conjunto $S=\{a-kb : k\in\mathbb{Z},\ a-kb\ge 0\}$ no es vacío (toma $k=-|a|$: $a+|a|b\ge a+|a|\ge 0$). Por el **principio del buen orden** tiene un mínimo $r=a-qb\ge 0$. Si $r\ge b$, entonces $r-b=a-(q+1)b\in S$ y es menor que $r$: contradicción. Luego $0\le r<b$.

**Unicidad.** Si $a=qb+r=q'b+r'$ con ambos restos en $[0,b)$, entonces $b(q-q')=r'-r$ y $|r'-r|<b$. Un múltiplo de $b$ con valor absoluto menor que $b$ es $0$. $\blacksquare$

> Observa la estructura: **buen orden** da existencia; **"un múltiplo pequeño de $b$ es cero"** da unicidad. Ambos argumentos reaparecerán cientos de veces.

## 2. Máximo común divisor como combinación lineal

Escribimos $d\mid a$ si $a=dk$ para algún $k\in\mathbb{Z}$. Para $a,b$ no ambos cero, $\gcd(a,b)$ es el mayor divisor común positivo.

**Teorema (Bézout).** Si $a,b$ no son ambos cero, entonces $\gcd(a,b)$ es el menor elemento positivo de
$$I=\{ax+by : x,y\in\mathbb{Z}\}.$$
En particular existen $x,y$ con $ax+by=\gcd(a,b)$.

*Prueba.* $I$ contiene elementos positivos ($a^2+b^2>0$). Sea $d=ax_0+by_0$ el menor. Dividimos: $a=qd+r$ con $0\le r<d$. Entonces $r=a-qd=a(1-qx_0)+b(-qy_0)\in I$; como $r<d$ y $d$ es el menor positivo de $I$, $r=0$. Así $d\mid a$, y análogamente $d\mid b$. Si $c\mid a$ y $c\mid b$, entonces $c\mid ax_0+by_0=d$, así que $c\le d$. $\blacksquare$

**Reformulación estructural (la verás en la Fase 2).** $I$ es un *ideal* de $\mathbb{Z}$, y lo que acabamos de probar es que $I=d\mathbb{Z}$: todo ideal de $\mathbb{Z}$ es principal. La prueba funciona en cualquier anillo con "división con resto" (dominio euclídeo), como $\mathbb{Z}[i]$ o $k[x]$. Ese es el motivo de fondo de la factorización única.

## 3. Lema de Euclides y sus consecuencias

**Corolario.** Si $\gcd(a,b)=1$ y $a\mid bc$, entonces $a\mid c$.
*Prueba.* $ax+by=1\Rightarrow c=acx+bcy$, y $a$ divide ambos sumandos. $\blacksquare$

**Lema de Euclides.** Si $p$ es primo y $p\mid bc$, entonces $p\mid b$ o $p\mid c$. (Si $p\nmid b$, $\gcd(p,b)=1$.)

De aquí sale la **unicidad** en el Teorema Fundamental de la Aritmética. La existencia es por inducción fuerte. Intenta escribir ambas antes de leer a Burton.

## 4. El algoritmo de Euclides

Como $\gcd(a,b)=\gcd(b,a-qb)$, dividimos repetidamente:

$$
\begin{aligned}
252 &= 1\cdot 198 + 54\\
198 &= 3\cdot 54 + 36\\
54 &= 1\cdot 36 + 18\\
36 &= 2\cdot 18 + 0
\end{aligned}
\qquad\Rightarrow\qquad \gcd(252,198)=18.
$$

Hacia atrás: $18=54-36=54-(198-3\cdot54)=4\cdot 54-198=4(252-198)-198=4\cdot252-5\cdot198$.

**Eficiencia (Lamé).** El número de pasos es $O(\log b)$: cada dos pasos el resto se reduce al menos a la mitad. *Ejercicio:* demuéstralo probando que $r_{i+2}<r_i/2$.

## 5. Ecuaciones diofánticas lineales

**Teorema.** $ax+by=c$ tiene solución entera si y solo si $d=\gcd(a,b)\mid c$. Si $(x_0,y_0)$ es una solución, todas son
$$x=x_0+\tfrac{b}{d}t,\qquad y=y_0-\tfrac{a}{d}t,\qquad t\in\mathbb{Z}.$$

*Ejercicio guiado:* demuestra la parte "todas son". Pista: si $(x,y)$ es otra solución, $a(x-x_0)=b(y_0-y)$; divide entre $d$ y usa el Corolario del §3.

## 6. Preguntas de comprensión

1. ¿Dónde se usó $b>0$ en el algoritmo de la división?
2. Da un ejemplo de $a\mid bc$ con $a\nmid b$ y $a\nmid c$. ¿Qué hipótesis del Corolario falla?
3. Demuestra que $\gcd(a,b)\cdot\operatorname{lcm}(a,b)=|ab|$.
4. Muestra que $\gcd(F_{n+1},F_n)=1$ para los números de Fibonacci, y que el par $(F_{n+1},F_n)$ es el peor caso para el algoritmo de Euclides.
5. **Conexión:** en $\mathbb{Z}[\sqrt{-5}]$ el elemento $2$ divide a $(1+\sqrt{-5})(1-\sqrt{-5})=6$ pero no a ninguno de los factores. ¿Qué paso de la prueba de Bézout se rompe en ese anillo?

Laboratorio asociado: [`laboratorio/lab01_euclides.py`](../laboratorio/lab01_euclides.py).
