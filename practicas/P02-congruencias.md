# P02 · Congruencias, CRT, Fermat y Euler (Burton caps. 4, 5 y 7)

Pistas en [`pistas/P02.md`](pistas/P02.md).

## §A · Propiedades y criterios
1. Demuestra los criterios de divisibilidad por 3, 9 y 11 a partir de $10\equiv1\pmod 9$ y $10\equiv-1\pmod{11}$.
2. Encuentra el último dígito de $7^{7^7}$ y los dos últimos de $3^{400}$.
3. Demuestra que ningún número de la sucesión $11, 111, 1111,\dots$ es un cuadrado perfecto.
4. Demuestra que **ningún** entero $n\equiv\pm4\pmod 9$ es suma de tres cubos de enteros. (Curiosidad: decidir qué otros $n$ lo son es difícil; $33$ y $42$ se resolvieron recién en 2019.)

## §B · Congruencias lineales y CRT
5. Resuelve $17x\equiv 9\pmod{276}$.
6. Resuelve el sistema $x\equiv 2\pmod 3$, $x\equiv3\pmod 5$, $x\equiv 2\pmod 7$ (Sunzi).
7. ¿Cuándo tiene solución $x\equiv a\pmod m$, $x\equiv b\pmod n$ si $\gcd(m,n)\ne1$? Demuéstralo.
8. Demuestra que para todo $k$ existen $k$ enteros consecutivos, cada uno divisible por un cubo mayor que 1.
9. ★ Demuestra que el número de soluciones de $x^2\equiv x\pmod n$ es $2^{\omega(n)}$, donde $\omega(n)$ es el número de primos distintos que dividen a $n$.

## §C · Módulos potencias de primos
10. Resuelve $x^2\equiv -1\pmod{125}$ partiendo de una solución módulo 5.
11. Resuelve $x^3+x+57\equiv0\pmod{125}$.
12. Demuestra que $x^2\equiv 1\pmod{2^k}$ tiene exactamente 4 soluciones para $k\ge3$.

## §D · Fermat y Wilson
13. Demuestra que $n^7\equiv n\pmod{42}$ para todo $n$.
14. Demuestra que 341 es pseudoprimo en base 2 pero no en base 3.
15. Demuestra que si $p$ es primo impar, $2(p-3)!\equiv-1\pmod p$.
16. Demuestra que $\left(\left(\frac{p-1}2\right)!\right)^2\equiv(-1)^{(p+1)/2}\pmod p$. Deduce que $x^2\equiv-1\pmod p$ tiene solución si $p\equiv1\pmod 4$.
17. ★ Demuestra que $561=3\cdot11\cdot17$ es un número de Carmichael (criterio de Korselt).

## §E · Euler y RSA
18. Calcula $\varphi(1000)$, $\varphi(1001)$ y encuentra todos los $n$ con $\varphi(n)=12$.
19. Demuestra que $\varphi(n)$ es par para $n\ge3$ y que $\sum_{d\mid n}\varphi(d)=n$.
20. Con $n=55$, $e=3$: encuentra $d$, cifra $m=8$ y descifra.
21. ★ Demuestra que conocer $n=pq$ y $\varphi(n)$ permite factorizar $n$ en tiempo polinómico.
