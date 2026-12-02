# Método de estudio

Estudiar matemáticas avanzadas solo, después de años fuera de la universidad, es perfectamente posible. Lo que falla casi siempre no es la capacidad sino el método. Estas son las reglas del programa.

## 1. Cada tema tiene nueve partes

La estructura de cada tema (en una frase → aterrizaje → intuición → teoría → para qué sirve → cuándo acudir → hacia dónde lleva → práctica → autoevaluación) y el orden en que conviene estudiarlo están en [`PLANTILLA-TEMA.md`](PLANTILLA-TEMA.md). Debajo de esa estructura hay cinco hábitos de trabajo:

1. **Teoría** — leer con lápiz. Construir las definiciones desde su motivación: ¿qué problema resuelve esta definición?
2. **Demostraciones** — antes de leer una prueba, intentar 10–20 minutos. Después, reconstruirla sin mirar al día siguiente.
3. **Problemas** — rutinarios (para fijar) y abiertos (sin decir qué herramienta usar).
4. **Experimentación** — Python/Sage: datos → patrón → conjetura → prueba.
5. **Conexiones** — ver hacia dónde conduce cada idea ($\mathbb{Z}/n\mathbb{Z}\to\mathbb{F}_q\to\mathcal{O}_K/\mathfrak{p}\to\mathbb{Z}_p$).

## 2. Cómo leer un libro de matemáticas

- **Primera pasada (rápida):** hojea la sección; lee enunciados, ignora pruebas. ¿Cuál es el resultado principal?
- **Segunda pasada (lenta):** cada línea con lápiz. Cada "claramente" o "es fácil ver" se verifica en papel.
- **Ejemplos propios:** para cada definición, construye 2 ejemplos y 1 no-ejemplo. Para cada teorema, un caso concreto numérico, y averigua qué hipótesis falla si la quitas.
- **Velocidad realista:** 1–3 páginas por hora en un texto de posgrado es normal. No es lentitud: es leer.

## 3. Cómo atacar un problema (Pólya adaptado)

1. Prueba casos pequeños. Haz una tabla.
2. Reformula: ¿se puede escribir con congruencias? ¿con factorización? ¿con valuaciones $v_p$?
3. Busca un problema más fácil relacionado y resuélvelo.
4. Trabaja hacia atrás desde la conclusión.
5. Si llevas 45 minutos sin avance, mira **una** pista (archivos `pistas` de cada práctica), no la solución.
6. Después de resolver: ¿se generaliza? ¿qué hipótesis no usaste?

## 4. Cómo escribir una demostración

- Empieza diciendo qué vas a probar y con qué método ("Por inducción fuerte sobre $n$…").
- Una idea por párrafo. Cada afirmación justificada o citada.
- Termina mostrando explícitamente que llegaste a lo pedido.
- Relee al día siguiente; si no entiendes tu propia prueba, reescríbela.

## 5. Rutina semanal sugerida (8–12 h)

| Día | Actividad | Tiempo |
|---|---|---|
| Lun–Jue | Lectura activa de la sección de la semana + 2–3 problemas | 1 h/día |
| Vie | Repaso espaciado: reconstruir 2 pruebas de semanas anteriores sin mirar | 45 min |
| Sáb | Bloque largo de problemas difíciles | 2–3 h |
| Dom | Laboratorio computacional + escribir en limpio (LaTeX) + bitácora en `PROGRESO.md` | 2 h |

## 6. Repetición espaciada

Mantén un mazo (Anki o tarjetas físicas) **solo** con:
- Definiciones precisas.
- Enunciados de teoremas importantes (con hipótesis exactas).
- "Ideas clave" de pruebas en una línea (p. ej. "Fermat: multiplicar $\{1,\dots,p-1\}$ por $a$ permuta los residuos").

No memorices pruebas palabra por palabra: memoriza la idea y reconstruye.

## 7. Señales de alerta

- Llevas 3 semanas "leyendo" sin resolver problemas → para y haz problemas.
- No puedes enunciar el teorema principal del capítulo anterior → repasa antes de seguir.
- Copias pruebas del libro en tus soluciones → cierra el libro y escribe con tus palabras.
- Te sientes estancado: normal. Cambia de libro para la misma sección (otra exposición desbloquea).

## 8. Criterio de cierre de una unidad

Puedes: (a) explicar las definiciones con ejemplos; (b) reconstruir las pruebas centrales; (c) resolver un problema nuevo sin que te digan la herramienta; (d) justificar por qué un experimento numérico **no** demuestra un enunciado universal. Registra en `PROGRESO.md` los errores corregidos y vuelve a intentar un problema relacionado una semana después.
