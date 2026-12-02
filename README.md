# Maestría autodirigida en Teoría de Números

Programa de estudio completo para pasar de "salí del pregrado hace rato y estoy oxidado" a leer artículos de investigación en teoría de números. Es un plan de varios años, por fases, con lecturas propias, guías de estudio, listas de problemas y laboratorios computacionales.

> **Regla de oro:** el avance se mide por lo que puedes demostrar y resolver sin ayuda, no por las páginas leídas.

## Por dónde empezar

1. Lee [`METODO.md`](METODO.md): cómo estudiar matemáticas avanzadas por tu cuenta (15 min).
2. Lee [`lecturas/L00-panorama.md`](lecturas/L00-panorama.md): qué es la teoría de números y hacia dónde vamos.
3. Haz el [diagnóstico](fases/00-reactivacion/diagnostico.md) de la Fase 0. Te dirá si debes hacer la reactivación completa o saltar a la Fase 1.
4. Sigue [`ROADMAP.md`](ROADMAP.md) y marca tu avance en [`PROGRESO.md`](PROGRESO.md).

## El mapa en una imagen

```mermaid
flowchart TD
    F0["Fase 0 · Reactivación<br/>demostraciones, álgebra lineal, cálculo"] --> F1
    F1["Fase 1 · Teoría elemental<br/>Burton / Niven–Zuckerman"] --> F2
    F2["Fase 2 · Transición moderna<br/>Ireland & Rosen + Álgebra abstracta"] --> A & B & C
    A["3A · Analítica<br/>Apostol"]
    B["3B · Algebraica<br/>Marcus"]
    C["3C · p-ádica<br/>Gouvêa"]
    A --> D["4A · Davenport → Iwaniec–Kowalski"]
    B --> E["4B · Neukirch / Milne · Teoría de cuerpos de clases"]
    C --> G["4C · Serre, Local Fields"]
    D & E & G --> H["Fase 5 · Curvas elípticas<br/>Silverman–Tate → Silverman"]
    H --> I["Fase 6 · Frontera<br/>formas modulares, Galois, Iwasawa, cribas"]
```

## Estructura del repositorio

| Carpeta / archivo | Qué contiene |
|---|---|
| [`ROADMAP.md`](ROADMAP.md) | El plan completo: fases, duración, prerrequisitos, criterios de salida |
| [`METODO.md`](METODO.md) | Cómo estudiar: rutina semanal, cómo leer un libro de matemáticas, cómo escribir pruebas |
| [`BIBLIOGRAFIA.md`](BIBLIOGRAFIA.md) | Libros guía, alternativas gratuitas, notas en línea, cursos, software |
| [`lecturas/`](lecturas/) | Lecturas originales escritas para este programa (introductorias y de puente) |
| [`fases/`](fases/) | Una guía por fase con plan semana a semana, lecturas asignadas y problemas |
| [`practicas/`](practicas/) | Listas de problemas propias, con pistas separadas |
| [`laboratorio/`](laboratorio/) | Laboratorios en Python (solo biblioteca estándar): datos → patrón → conjetura → prueba |
| [`soluciones/`](soluciones/) | Aquí escribes **tus** soluciones (LaTeX o Markdown) para revisarlas |
| [`PROGRESO.md`](PROGRESO.md) | Bitácora y lista de control |

## Supuesto de dedicación

El calendario asume **8–12 horas por semana** (por ejemplo, 1 h diaria entre semana + 2 bloques de 2–3 h el fin de semana). Con más tiempo, avanza más rápido; con menos, alarga las fases, pero no te saltes los criterios de salida.

| Fase | Duración estimada | Acumulado |
|---|---|---|
| 0 · Reactivación | 6–8 semanas | ~2 meses |
| 1 · Elemental | 5–6 meses | ~8 meses |
| 2 · Transición + álgebra | 7–9 meses | ~1.5 años |
| 3 · Tres pilares | 10–14 meses | ~2.5 años |
| 4 · Nivel posgrado (una o dos ramas) | 12+ meses | ~3.5 años |
| 5 · Curvas elípticas | 8–10 meses | ~4 años |
| 6 · Frontera | abierta | — |

Al terminar la Fase 3 tienes, en contenido, el equivalente a los cursos de teoría de números de una maestría típica. Las Fases 4–6 corresponden a un primer año de doctorado y especialización.

## Cómo trabajamos juntos

Escribe tus soluciones en `soluciones/` y pídeme revisión. Yo reviso la lógica, señalo huecos, propongo problemas nuevos y actualizo la guía según cómo vayas.
