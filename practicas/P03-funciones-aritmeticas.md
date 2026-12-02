# P03 · Funciones aritméticas (Burton cap. 6)

Pistas en [`pistas/P03.md`](pistas/P03.md).

## §A · $\tau$, $\sigma$, multiplicatividad, perfectos
1. Calcula $\tau(n)$ y $\sigma(n)$ para $n=360$ y $n=2^{10}\cdot 3^5$.
2. Demuestra que $\tau(n)$ es impar si y solo si $n$ es un cuadrado perfecto. Deduce que $\sigma(n)$ es impar si y solo si $n$ es un cuadrado o el doble de un cuadrado.
3. Demuestra que $\prod_{d\mid n}d=n^{\tau(n)/2}$.
4. Demuestra (Euclides–Euler) que un par $n$ es perfecto si y solo si $n=2^{k-1}(2^k-1)$ con $2^k-1$ primo.
5. Demuestra que si $f$ es multiplicativa, $F(n)=\sum_{d\mid n}f(d)$ también lo es.
6. ★ Demuestra que un número perfecto impar, si existe, no es de la forma $p^a$ con $p$ primo ni $p^aq^b$ con $p<q$ primos.

## §B · Möbius, parte entera, valuaciones
7. Demuestra $\sum_{d\mid n}\mu(d)=[n=1]$.
8. Usa inversión de Möbius para probar $\varphi(n)=n\sum_{d\mid n}\frac{\mu(d)}d=n\prod_{p\mid n}\left(1-\frac1p\right)$.
9. Demuestra $\sum_{d\mid n}\mu(d)\tau(d)=(-1)^{\omega(n)}$ y $\sum_{d\mid n}\mu(d)\sigma(d)=(-1)^{\omega(n)}\prod_{p\mid n}p$.
10. Demuestra $\sum_{k=1}^n\tau(k)=\sum_{d=1}^n\left\lfloor\frac nd\right\rfloor$.
11. ¿En cuántos ceros termina $1000!$? ¿Cuál es la mayor potencia de 12 que divide a $100!$?
12. Demuestra que $\frac{(2n)!}{n!\,n!}$ y $\frac{(m+n)!}{m!\,n!}$ son enteros usando $\lfloor x+y\rfloor\ge\lfloor x\rfloor+\lfloor y\rfloor$.
13. ★ Demuestra que $\frac{(2m)!(2n)!}{m!\,n!\,(m+n)!}$ es entero.
14. ★ (Kummer) Demuestra que $v_p\binom{m+n}{m}$ es el número de llevadas al sumar $m$ y $n$ en base $p$.
