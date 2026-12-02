# Lectura 2 · Congruencias: aritmética en $\mathbb{Z}/n\mathbb{Z}$

*Acompaña Burton caps. 4–7. Léela antes del tema 4.1.*

## 1. De la notación de Gauss a un anillo

Gauss (1801) escribió $a\equiv b\pmod n$ para $n\mid a-b$. Es una **relación de equivalencia** (verifícalo), y es **compatible** con suma y producto:
$$a\equiv a',\ b\equiv b' \pmod n\ \Longrightarrow\ a+b\equiv a'+b',\quad ab\equiv a'b'\pmod n.$$
(Prueba del producto: $ab-a'b'=a(b-b')+b'(a-a')$.)

Por eso el conjunto de clases $\mathbb{Z}/n\mathbb{Z}=\{\bar 0,\bar 1,\dots,\overline{n-1}\}$ hereda una suma y un producto bien definidos: es un **anillo**. Pensar "módulo $n$" es *calcular en un anillo finito*. Esto convierte preguntas infinitas en verificaciones finitas.

> **Ejemplo.** $x^2-3y^2=2$ no tiene soluciones enteras: módulo 3 queda $x^2\equiv 2$, y los cuadrados módulo 3 son $0,1$.

## 2. Unidades

$\bar a$ es invertible en $\mathbb{Z}/n\mathbb{Z}$ si y solo si $\gcd(a,n)=1$ (Bézout: $ax+ny=1\iff ax\equiv 1$). Las unidades forman un grupo
$$(\mathbb{Z}/n\mathbb{Z})^\times,\qquad |(\mathbb{Z}/n\mathbb{Z})^\times|=\varphi(n).$$
Si $n=p$ es primo, **todo** elemento no nulo es invertible: $\mathbb{Z}/p\mathbb{Z}=\mathbb{F}_p$ es un **cuerpo**. Sobre un cuerpo, un polinomio de grado $d$ tiene a lo sumo $d$ raíces (Lagrange); esto es falso módulo $8$: $x^2\equiv 1$ tiene 4 soluciones.

## 3. Fermat y Euler son el teorema de Lagrange

**Euler.** Si $\gcd(a,n)=1$, entonces $a^{\varphi(n)}\equiv 1\pmod n$.

*Prueba elemental.* Sean $r_1,\dots,r_{\varphi(n)}$ las clases invertibles. La función $x\mapsto ax$ las permuta (es inyectiva porque $a$ es invertible). Luego
$$\prod (a r_i)\equiv \prod r_i\ \Longrightarrow\ a^{\varphi(n)}\prod r_i\equiv\prod r_i,$$
y cancelamos $\prod r_i$, que es invertible. $\blacksquare$

*Prueba estructural.* En un grupo finito $G$, el orden de cada elemento divide a $|G|$ (Lagrange). Con $G=(\mathbb{Z}/n\mathbb{Z})^\times$ terminamos. **Fermat** es el caso $n=p$.

## 4. Teorema Chino del Resto: descomponer el anillo

Si $\gcd(m,n)=1$, la función $\mathbb{Z}/mn\mathbb{Z}\to\mathbb{Z}/m\mathbb{Z}\times\mathbb{Z}/n\mathbb{Z}$, $\bar x\mapsto(\bar x,\bar x)$, es un **isomorfismo de anillos**. Consecuencias inmediatas:
- $\varphi(mn)=\varphi(m)\varphi(n)$ (las unidades de un producto son productos de unidades).
- Resolver una congruencia módulo $n=\prod p_i^{e_i}$ se reduce a resolverla módulo cada $p_i^{e_i}$.
- Número de soluciones de $x^2\equiv 1\pmod n$: multiplicativo; cuéntalo para potencias de primos.

## 5. Orden multiplicativo

$\operatorname{ord}_n(a)$ es el menor $k\ge1$ con $a^k\equiv 1\pmod n$. Hecho clave:
$$a^m\equiv 1 \pmod n\iff \operatorname{ord}_n(a)\mid m.$$
(Divide $m$ entre el orden; el resto también da $1$ y es menor que el orden.) Es el mismo argumento que en Bézout: el conjunto de exponentes que dan $1$ es un ideal de $\mathbb{Z}$.

> **Ejemplo de uso.** Si $p$ es primo impar y $p\mid 2^{q}-1$ con $q$ primo, entonces $\operatorname{ord}_p(2)=q$ (divide a $q$ y no es $1$), y como divide a $p-1$, $p\equiv 1\pmod q$. Así se restringen los divisores de los números de Mersenne.

## 6. Hacia dónde va esto

| Burton | Ireland & Rosen | Después |
|---|---|---|
| $\mathbb{Z}/p\mathbb{Z}$ | cuerpos finitos $\mathbb{F}_{p^n}$ | cuerpos residuales $\mathcal{O}_K/\mathfrak{p}$ |
| $\mathbb{Z}/p^k\mathbb{Z}$ para todo $k$ | — | $\mathbb{Z}_p=\varprojlim \mathbb{Z}/p^k\mathbb{Z}$ |
| raíces primitivas | $(\mathbb{Z}/n\mathbb{Z})^\times$ cíclico $\iff n=1,2,4,p^k,2p^k$ | caracteres de Dirichlet |
| CRT | $\mathbb{Z}/n\cong\prod\mathbb{Z}/p^{e}$ | aproximación débil, adeles |

## 7. Ejercicios de la lectura

1. Demuestra que $\mathbb{Z}/n\mathbb{Z}$ es un cuerpo si y solo si $n$ es primo.
2. Encuentra todas las soluciones de $x^2\equiv 1\pmod{120}$ (usa CRT; deberían ser 16).
3. Prueba que si $p$ es primo, $(p-1)!\equiv -1\pmod p$ (Wilson) emparejando cada elemento con su inverso.
4. Prueba que $n^{13}-n$ es divisible por $2730=2\cdot3\cdot5\cdot7\cdot13$ para todo entero $n$.
5. Muestra que $\operatorname{ord}_n(a^k)=\dfrac{\operatorname{ord}_n(a)}{\gcd(k,\operatorname{ord}_n(a))}$.
