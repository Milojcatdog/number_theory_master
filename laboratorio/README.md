# Laboratorio computacional

Cada laboratorio es un script de Python 3 que **solo usa la biblioteca estándar**. Ejecútalo con:

```powershell
py laboratorio\lab01_euclides.py
```

## Protocolo

1. **Ejecuta** el script y lee la salida.
2. **Observa** las tablas: ¿qué patrón ves?
3. **Conjetura**: escribe un enunciado preciso en `soluciones/laboratorio/labXX.md`.
4. **Pon a prueba** la conjetura modificando el código (más datos, casos límite).
5. **Demuestra** la conjetura o encuentra un contraejemplo.

> Un millón de casos verificados no son una demostración. Ejemplo clásico: $\pi(x)<\operatorname{li}(x)$ se cumple para todo $x$ que se ha calculado, y sin embargo es falso (Littlewood, 1914).

| Lab | Burton | Tema |
|---|---|---|
| [lab00](lab00_induccion.py) | cap. 1 | Sumas de potencias, conjeturas por inducción |
| [lab01](lab01_euclides.py) | cap. 2 | Euclides extendido, pasos de Lamé, ecuaciones lineales |
| [lab02](lab02_criba_primos.py) | cap. 3 | Criba, $\pi(x)$, huecos entre primos, primos gemelos |
| [lab03](lab03_congruencias_crt.py) | caps. 4–5 | CRT, soluciones de $x^2\equiv1$, pseudoprimos y Carmichael |
| [lab04](lab04_ordenes_raices.py) | cap. 8 | Órdenes, raíces primitivas, conjetura de Artin |
| [lab05](lab05_residuos_cuadraticos.py) | cap. 9 | Residuos cuadráticos, reciprocidad, sesgo de Chebyshev |

Desde la Fase 2 usaremos **SageMath** / **PARI/GP** para cuerpos de números y curvas elípticas.
