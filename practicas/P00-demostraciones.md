# P00 · Demostraciones (apoyo opcional)

Pistas en [`pistas/P00.md`](pistas/P00.md). Marca con ★ los problemas más difíciles.

## §A · Lógica
1. Niega formalmente: "Todo entero par mayor que 2 es suma de dos primos."
2. Niega: "Existe $M$ tal que para todo $x\in\mathbb{R}$, $|f(x)|\le M$." ¿Qué significa en palabras la negación?
3. Decide si es verdadera y justifica: $\forall x\in\mathbb{R}\ \exists y\in\mathbb{R}: x+y=0$. ¿Y $\exists y\ \forall x: x+y=0$?
4. Muestra con una tabla de verdad que $P\Rightarrow Q$ equivale a $\neg Q\Rightarrow\neg P$, pero no a $Q\Rightarrow P$.

## §B · Directa, contrarrecíproco, contradicción
5. Si $a$ y $b$ son impares, $a^2+b^2$ es par pero no divisible por 4.
6. Si $n^2-1$ no es divisible por 8, entonces $n$ es par.
7. No existen enteros $x,y$ con $x^2-4y=2$.
8. $\log_2 3$ es irracional.
9. ★ No existe un racional $r$ con $r^3+r+1=0$.

## §C · Si y solo si, existencia, unicidad, contraejemplos
10. Un entero $n$ es impar si y solo si $n^2$ es impar.
11. Para todo entero $n$, existe un único par $(q,r)$ con $n=3q+r$ y $r\in\{0,1,2\}$.
12. Refuta: "Si $n$ es primo, $2^n-1$ es primo."
13. Refuta: "$n^2+n+41$ es primo para todo $n\ge0$." (Encuentra el menor contraejemplo.)
14. Demuestra que $A\cap(B\cup C)=(A\cap B)\cup(A\cap C)$.

## §D · Inducción
15. $\sum_{k=1}^{n}k^3=\left(\frac{n(n+1)}2\right)^2$.
16. $2^n>n^2$ para $n\ge5$.
17. Todo entero $n\ge 12$ es de la forma $4a+5b$ con $a,b\ge0$. (Inducción fuerte.)
18. Los números de Fibonacci cumplen $F_1+F_2+\cdots+F_n=F_{n+2}-1$ y $F_n<2^n$.
19. ★ Demuestra que el principio de buen orden implica el principio de inducción.
20. ★ Encuentra el error: "Todos los caballos son del mismo color. Inducción sobre $n$ caballos: con 1, trivial; si es cierto para $n$, en un grupo de $n+1$ los primeros $n$ y los últimos $n$ son del mismo color, y se solapan."

## §E · Relaciones y funciones
21. En $\mathbb{Z}\times(\mathbb{Z}\setminus\{0\})$ define $(a,b)\sim(c,d)\iff ad=bc$. Demuestra que es de equivalencia. ¿Qué conjunto conocido es el cociente?
22. Demuestra que la congruencia módulo $n$ es una relación de equivalencia con exactamente $n$ clases.
23. Si $f:A\to B$ y $g:B\to C$ son biyectivas, $g\circ f$ también, y $(g\circ f)^{-1}=f^{-1}\circ g^{-1}$.
24. Demuestra que $f:\mathbb{Z}\to\mathbb{N}$, $f(n)=2n$ si $n\ge0$ y $f(n)=-2n-1$ si $n<0$, es biyectiva (con $\mathbb{N}=\{0,1,2,\dots\}$).
25. ★ Demuestra que $\mathbb{R}$ no es numerable (diagonal de Cantor).
