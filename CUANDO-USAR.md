# Cuándo usar qué: índice inverso

Este índice va **del problema a la teoría**. Cuando te enfrentes a un problema que no sabes cómo atacar, busca aquí la señal que reconoces y salta al tema correspondiente.

Crece con el curso: cada vez que cierres un tema, añade sus señales con tus propias palabras. Los temas 🔜 aún no están escritos, pero la señal ya te dice qué capítulo de Burton consultar.

---

## Por forma del enunciado

| Si el problema dice o contiene… | Prueba primero con… | Tema |
|---|---|---|
| "Para todo $n\ge n_0$" + fórmula o desigualdad | Inducción | [1.1](burton/cap01/1.1-buen-orden-e-induccion.md) |
| "No existen enteros tales que…" | 1) reducir módulo un número pequeño; 2) descenso infinito | [2.1](burton/cap02/2.1-algoritmo-de-la-division.md), [1.1](burton/cap01/1.1-buen-orden-e-induccion.md), 11.2 🔜 |
| "Demuestra que $m$ divide a…" | Casos según el resto; factorizar; congruencias | [2.1](burton/cap02/2.1-algoritmo-de-la-division.md), 4.1 🔜 |
| "Demuestra que $\gcd(\ldots)=1$" o "la fracción es irreducible" | Combinación lineal que dé 1 | [2.2](burton/cap02/2.2-mcd-y-bezout.md) |
| $\gcd$ de dos expresiones en $n$ | Euclides "simbólico" | [2.3](burton/cap02/2.3-algoritmo-de-euclides.md) |
| Ecuación lineal en enteros, "¿de cuántas maneras…?" | $\gcd\mid c$ + solución general | [2.4](burton/cap02/2.4-ecuaciones-diofanticas-lineales.md) |
| "¿Qué cantidades se pueden pagar con monedas de $a$ y $b$?" | Bézout / Frobenius | [2.2](burton/cap02/2.2-mcd-y-bezout.md), [2.4](burton/cap02/2.4-ecuaciones-diofanticas-lineales.md) |
| "Existen $n$ enteros consecutivos con…" | Teorema chino del resto | 4.4 🔜 |
| "Hay infinitos primos de la forma…" | Variante de la prueba de Euclides | 3.2 🔜 |
| "$p$ divide a $a^n-1$" o "$a^n\equiv1$" | Orden multiplicativo + Fermat | 5.2 🔜, 8.1 🔜 |
| "¿Es $a$ un cuadrado módulo $p$?" | Criterio de Euler, reciprocidad cuadrática | 9.1–9.3 🔜 |
| "$n$ es suma de dos / cuatro cuadrados" | Restos módulo 4 y 8; enteros gaussianos | 12.1–12.3 🔜 |
| $x^2-dy^2=1$ | Fracciones continuas | 13.4 🔜 |

## Por objetos que aparecen

| Si ves… | Piensa en… | Tema |
|---|---|---|
| $(a+b)^n$, $(1+x)^n$, $11^n$ | Desarrollo binomial, quedarse con los primeros términos | [1.2](burton/cap01/1.2-teorema-del-binomio.md) |
| Un exponente primo $p$: $(a+b)^p$ | $(a+b)^p\equiv a^p+b^p\pmod p$ | [1.2](burton/cap01/1.2-teorema-del-binomio.md) |
| Cuadrados | Restos módulo 3, 4, 8 | [2.1](burton/cap02/2.1-algoritmo-de-la-division.md) |
| Cubos | Restos módulo 7, 9 | [2.1](burton/cap02/2.1-algoritmo-de-la-division.md) |
| Un primo que divide a un producto | Lema de Euclides | [2.2](burton/cap02/2.2-mcd-y-bezout.md) |
| $ab$ es un cuadrado y $\gcd(a,b)=1$ | Cada factor es un cuadrado | [2.2](burton/cap02/2.2-mcd-y-bezout.md) |
| Factoriales, $\binom nk$, "en cuántos ceros termina" | Valuaciones $v_p$, fórmula de Legendre | 6.3 🔜 |
| Sumas sobre divisores $\sum_{d\mid n}$ | Multiplicatividad, Möbius | 6.1–6.2 🔜 |
| Fibonacci | Inducción, Euclides, identidades | [1.1](burton/cap01/1.1-buen-orden-e-induccion.md), [2.3](burton/cap02/2.3-algoritmo-de-euclides.md), 13.1 🔜 |
| $a^4+4b^4$, $a^2-b^2$, $a^3\pm b^3$ | Factorizar algebraicamente | [L03](lecturas/L03-caja-de-herramientas.md) |

## Por método de demostración

| Método | Úsalo cuando… | Tema |
|---|---|---|
| Inducción simple | El caso $n+1$ sale del caso $n$ | [1.1](burton/cap01/1.1-buen-orden-e-induccion.md) |
| Inducción fuerte | El caso $n$ sale de casos menores cualesquiera (factores, $n-4$…) | [1.1](burton/cap01/1.1-buen-orden-e-induccion.md) |
| Mínimo contraejemplo / descenso | Quieres probar que algo no existe y una solución produciría otra menor | [1.1](burton/cap01/1.1-buen-orden-e-induccion.md), 11.2 🔜 |
| Análisis por restos | La afirmación es sobre todos los enteros y depende de la paridad o de un módulo | [2.1](burton/cap02/2.1-algoritmo-de-la-division.md) |
| Combinación lineal | Hay que probar que algo divide a algo, o que dos números son coprimos | [2.2](burton/cap02/2.2-mcd-y-bezout.md) |
| Contar de dos maneras | Identidades con sumas | [1.2](burton/cap01/1.2-teorema-del-binomio.md) |

---

Para el panorama completo de técnicas con ejemplos resueltos, ver la [Lectura 3 · caja de herramientas](lecturas/L03-caja-de-herramientas.md).
