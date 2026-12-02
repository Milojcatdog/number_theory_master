# Diagnóstico inicial (≈ 2 horas)

Hazlo **sin libros ni internet**, en papel. No es un examen: sirve para decidir por dónde empezar. Escribe las respuestas en `soluciones/fase0/diagnostico.md` (o en papel y súbelo como foto/PDF) y pídeme revisión.

## Parte A · Lógica y demostraciones

1. Escribe la negación de: "Para todo $\varepsilon>0$ existe $N$ tal que para todo $n\ge N$, $|a_n-L|<\varepsilon$."
2. Demuestra que si $n^2$ es par, entonces $n$ es par. ¿Qué método usaste y por qué?
3. Demuestra por inducción que $1+3+5+\cdots+(2n-1)=n^2$.
4. Demuestra que todo entero $n\ge 2$ es producto de primos. (Necesitarás inducción **fuerte**.)
5. Demuestra que $\sqrt{3}$ es irracional.

## Parte B · Conjuntos, funciones, relaciones

6. Sea $f:A\to B$. Demuestra que si $g\circ f$ es inyectiva, entonces $f$ es inyectiva.
7. En $\mathbb{Z}$ define $a\sim b$ si $5\mid a-b$. Demuestra que es de equivalencia y describe las clases.
8. ¿Es $\mathbb{Q}$ numerable? Justifica en pocas líneas.

## Parte C · Álgebra y cálculo

9. Calcula el determinante y la inversa de $\begin{pmatrix}2&1\\5&3\end{pmatrix}$.
10. ¿Converge $\sum_{n\ge2}\frac{1}{n\log n}$? ¿Y $\sum_{n\ge1}\frac{1}{n^2}$? Justifica.
11. Calcula $\displaystyle\int_1^x\frac{dt}{t}$ y explica por qué $\sum_{n\le x}\frac1n=\log x+O(1)$.

## Parte D · Aritmética (lo que recuerdes)

12. Calcula $\gcd(1071,462)$ con el algoritmo de Euclides y escríbelo como combinación lineal.
13. ¿Cuál es el resto de $3^{100}$ al dividir entre $7$?
14. Demuestra que hay infinitos primos.

## Cómo interpretar

| Resultado | Recomendación |
|---|---|
| A y B casi perfectas | Empieza Burton directamente por el [tema 1.1](../../burton/cap01/1.1-buen-orden-e-induccion.md) |
| A o B con algunas dudas | Empieza Burton y usa la [guía de reactivación](GUIA.md) como apoyo en paralelo (1–2 h/semana) |
| A o B con muchas dudas | Haz 3–4 semanas de la [guía de reactivación](GUIA.md) antes de Burton |
| C flojo (sobre todo series) | No afecta a Burton; repásalo antes de la rama analítica (Apostol) |
| D flojo | Normal: es exactamente lo que enseña Burton |
