# P04 · Órdenes, raíces primitivas y reciprocidad cuadrática (Unidades 1.6–1.7)

Pistas en [`pistas/P04.md`](pistas/P04.md).

## §A · Orden
1. Calcula $\operatorname{ord}_{13}(a)$ para $a=1,\dots,12$. ¿Cuántos elementos hay de cada orden? Compara con $\varphi(d)$.
2. Si $\operatorname{ord}_n(a)=hk$, demuestra que $\operatorname{ord}_n(a^h)=k$.
3. Demuestra que si $p$ es primo impar y $p\mid a^2+1$, entonces $p\equiv1\pmod 4$.
4. Demuestra que todo divisor primo de $a^4+1$ es $2$ o de la forma $8k+1$. Deduce que hay infinitos primos $\equiv1\pmod 8$.

## §B · Raíces primitivas módulo $p$
5. Encuentra una raíz primitiva módulo 23 y módulo 41.
6. Si $g$ es raíz primitiva módulo $p$, ¿qué potencias $g^k$ son también raíces primitivas? ¿Cuántas hay?
7. Demuestra que el producto de todas las raíces primitivas módulo $p$ es $\equiv1\pmod p$ para $p>3$.
8. Demuestra que $\sum_{k=1}^{p-1}k^m\equiv 0\pmod p$ si $(p-1)\nmid m$, y $\equiv -1$ si $(p-1)\mid m$.

## §C · Módulos compuestos e índices
9. Demuestra que no hay raíces primitivas módulo 8 ni módulo 15.
10. Demuestra que si $g$ es raíz primitiva módulo $p$ y $g^{p-1}\not\equiv1\pmod{p^2}$, entonces $g$ es raíz primitiva módulo $p^k$ para todo $k$.
11. Usa índices para resolver $3x^5\equiv 1\pmod{23}$ y decidir si $x^8\equiv 5\pmod{17}$ tiene solución.

## §D · Residuos cuadráticos y criterio de Euler
12. Lista los residuos cuadráticos módulo 19 y verifica que hay $(p-1)/2$.
13. Usa el criterio de Euler para calcular $\left(\frac{-1}{p}\right)$.
14. Demuestra que la suma de los residuos cuadráticos en $\{1,\dots,p-1\}$ es divisible por $p$ si $p>3$.

## §E · Lema de Gauss y reciprocidad
15. Usa el lema de Gauss para probar $\left(\frac 2p\right)=(-1)^{(p^2-1)/8}$.
16. Calcula $\left(\frac{1001}{9907}\right)$ ($9907$ es primo).
17. ¿Para qué primos $p$ es $3$ residuo cuadrático? ¿Y $-3$?
18. Demuestra que hay infinitos primos $\equiv 1\pmod 3$.
19. ★ Demuestra que si $p=2^{2^k}+1$ con $k\ge1$ es primo, entonces $3$ es raíz primitiva módulo $p$ (test de Pépin).

## §F · Jacobi
20. Calcula $\left(\frac{219}{383}\right)$ con el símbolo de Jacobi, sin factorizar.
21. Muestra que $\left(\frac{2}{15}\right)=1$ pero $2$ no es un cuadrado módulo 15.
