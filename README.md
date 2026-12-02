# Maestría autodirigida en Teoría de Números

Programa de estudio para pasar de "salí del pregrado hace rato y estoy oxidado" a leer artículos de investigación en teoría de números.

**El eje es Burton**, *Elementary Number Theory*. Avanzamos por sus capítulos, y cuando la teoría pide más de lo que Burton ofrece, entra el texto adecuado en ese momento. Al terminar Burton, el camino sigue con los textos de posgrado del [roadmap](ROADMAP.md).

**Cada tema se estudia igual**, con [nueve partes](PLANTILLA-TEMA.md): en una frase → aterrizaje con números → intuición → teoría → para qué sirve ahora → cuándo acudir a esta teoría → hacia dónde lleva → práctica → autoevaluación.

> **Regla de oro:** el avance se mide por lo que puedes explicar, demostrar y resolver sin ayuda, no por las páginas leídas.

## Por dónde empezar

1. Lee [`PLANTILLA-TEMA.md`](PLANTILLA-TEMA.md) (5 min): cómo está escrito y cómo se estudia cada tema.
2. Lee [`lecturas/L00-panorama.md`](lecturas/L00-panorama.md) (30 min): qué es la teoría de números y hacia dónde vamos.
3. *(Opcional)* Haz el [diagnóstico](fases/00-reactivacion/diagnostico.md) (2 h) si quieres medir qué tan oxidado estás.
4. Empieza por el [tema 1.1](burton/cap01/1.1-buen-orden-e-induccion.md) y sigue el índice de [`burton/`](burton/README.md).
5. Cada semana, anota tu avance en [`PROGRESO.md`](PROGRESO.md) y añade lo aprendido a [`CUANDO-USAR.md`](CUANDO-USAR.md).

## El mapa

```mermaid
flowchart TD
    B["Burton, caps. 1–13 + apéndice<br/>(eje del programa)"]
    B -. "entra cuando hace falta" .-> X["Book of Proof · Judson (grupos, anillos)<br/>Ireland & Rosen · Apostol · Marcus"]
    B --> F2["Ireland & Rosen + álgebra abstracta"]
    F2 --> A["Analítica · Apostol"] & C["Algebraica · Marcus"] & P["p-ádica · Gouvêa"]
    A --> D["Davenport → Iwaniec–Kowalski"]
    C --> E["Neukirch / Milne · cuerpos de clases"]
    P --> G["Serre, Local Fields"]
    D & E & G --> H["Curvas elípticas · Silverman–Tate → Silverman"]
    H --> I["Frontera: formas modulares, Galois, Iwasawa, cribas"]
```

## Estructura del repositorio

| Carpeta / archivo | Qué contiene |
|---|---|
| [`burton/`](burton/README.md) | **El curso principal**: un archivo por tema, capítulo por capítulo, con la plantilla de 9 partes |
| [`PLANTILLA-TEMA.md`](PLANTILLA-TEMA.md) | La estructura de cada tema y cómo estudiarlo |
| [`CUANDO-USAR.md`](CUANDO-USAR.md) | Índice inverso: del tipo de problema a la teoría que lo resuelve |
| [`ROADMAP.md`](ROADMAP.md) | El plan completo, de Burton a la investigación |
| [`METODO.md`](METODO.md) | Cómo estudiar: rutina semanal, cómo leer, cómo escribir pruebas |
| [`BIBLIOGRAFIA.md`](BIBLIOGRAFIA.md) | Libros, alternativas gratuitas, cursos, software |
| [`lecturas/`](lecturas/) | Lecturas panorámicas y transversales |
| [`practicas/`](practicas/) | Listas de problemas propias, con pistas aparte |
| [`laboratorio/`](laboratorio/) | Laboratorios en Python: datos → patrón → conjetura → prueba |
| [`fases/`](fases/) | Guías de las etapas posteriores a Burton (y el apoyo opcional de demostraciones) |
| [`soluciones/`](soluciones/) | Aquí escribes **tus** soluciones para revisarlas |
| [`PROGRESO.md`](PROGRESO.md) | Bitácora y lista de control |

## Dedicación y tiempos

El calendario asume **8–12 horas por semana**.

| Etapa | Duración estimada |
|---|---|
| Burton (con los textos que entran en el camino) | 7–9 meses |
| Ireland & Rosen + álgebra abstracta | 7–9 meses |
| Tres pilares: analítica, algebraica, p-ádica (≈ contenido de una maestría) | 10–14 meses |
| Nivel posgrado en una o dos ramas | 12+ meses |
| Curvas elípticas | 8–10 meses |
| Frontera | abierta |

## Cómo trabajamos juntos

Los temas de Burton se escriben a medida que avanzas (los capítulos 1 y 2 ya están). Escribe tus soluciones en `soluciones/` y pídeme revisión: reviso la lógica, señalo huecos y te propongo problemas nuevos.
