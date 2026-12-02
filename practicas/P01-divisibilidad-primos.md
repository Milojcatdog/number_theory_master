# P01 · Inducción, divisibilidad y primos (Unidades 1.1–1.2)

Pistas en [`pistas/P01.md`](pistas/P01.md).

## §A · Inducción y binomio
1. Demuestra que $6\mid n^3-n$ y que $30\mid n^5-n$ para todo entero $n$.
2. Demuestra que $\binom{n}{k}$ es entero usando solo la regla de Pascal e inducción.
3. Demuestra $\sum_{k=0}^n\binom nk=2^n$ y $\sum_{k=0}^n(-1)^k\binom nk=0$ ($n\ge1$).
4. ★ Demuestra que si $p$ es primo y $0<k<p$, entonces $p\mid\binom pk$. Deduce $(a+b)^p\equiv a^p+b^p\pmod p$.

## §B · Divisibilidad y mcd
5. Demuestra que $\gcd(a,b)=\gcd(a,b+ka)$ para todo $k\in\mathbb{Z}$.
6. Demuestra que $\gcd(n!+1,(n+1)!+1)=1$.
7. Si $\gcd(a,b)=1$, demuestra que $\gcd(a+b,a-b)\in\{1,2\}$ y que $\gcd(a+b,a^2-ab+b^2)\in\{1,3\}$.
8. Demuestra que $\gcd(2^m-1,2^n-1)=2^{\gcd(m,n)}-1$.
9. ★ Demuestra que $\frac{21n+4}{14n+3}$ es irreducible para todo $n\ge 0$ (IMO 1959).

## §C · Euclides y ecuaciones lineales
10. Calcula $\gcd(12378,3054)$ y exprésalo como combinación lineal.
11. Encuentra todas las soluciones enteras de $172x+20y=1000$ con $x,y>0$.
12. Un comerciante gasta exactamente 100 monedas en pollos a 5 y patos a 3. ¿De cuántas maneras puede hacerlo si compra al menos un ave de cada tipo?
13. Demuestra que si $\gcd(a,b)=1$ y $a,b>0$, todo entero $n>ab-a-b$ es de la forma $ax+by$ con $x,y\ge0$, y que $ab-a-b$ no lo es (Frobenius/Sylvester).

## §D · Factorización y primos
14. Demuestra que si $2^n-1$ es primo, $n$ es primo; y si $2^n+1$ es primo ($n\ge1$), $n$ es potencia de 2.
15. Demuestra que hay infinitos primos de la forma $4k+3$ y de la forma $6k+5$.
16. Demuestra que $\sqrt[n]{m}$ es irracional salvo que $m$ sea una $n$-ésima potencia perfecta.
17. Demuestra que $\sum_{k=1}^n\frac1k$ no es entero para $n\ge2$. (Valuación $v_2$.)
18. ★ Demuestra que $\sum_{p\le x}\frac1p\ge\log\log x-1$ para $x\ge 3$ (Euler/Erdős; ver NZM o Apostol cap. 1).

## §E · Criba y distribución
19. Demuestra que para todo $n$ existen $n$ enteros consecutivos compuestos.
20. Demuestra que todo primo $p\ge5$ cumple $p^2\equiv1\pmod{24}$.
21. Demuestra que entre $n$ y $n!$ hay un primo para $n\ge3$. (Considera un factor primo de $n!-1$.)
22. ★ Usa la criba de Eratóstenes y el principio de inclusión-exclusión para contar los primos menores que 100 sin listarlos.
