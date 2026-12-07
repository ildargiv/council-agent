# Council Agent

**Un revisor multiperspectiva para [OpenCode](https://opencode.ai) que devuelve hallazgos verificables, no opiniones.**

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · Español · [Deutsch](README.de.md)

Council hace que un mismo agente mire el mismo artefacto a través de varias lentes incompatibles — abogado del diablo, usuario novel, usuario agotado a las 3 de la mañana, usuario hostil, auditor, ingeniero de seguridad, abogado, ingeniero de guardia, mantenedor — y lo convierte en un informe priorizado.

`council-lead` puede además repartir varios cerebros Council entre distintos modelos y sintetizar sus informes: el consenso sube la confianza, las contradicciones se convierten en puntos de decisión.

## Por qué

La mayoría de las revisiones producen una sola voz, y una sola voz tiene puntos ciegos. Council fuerza al artefacto a pasar por perspectivas que discrepan por diseño, y luego hace cada afirmación comprobable: ubicación, escenario, esperado vs real, cómo verificar.

## Qué contiene

- `agents/council.md` — el cerebro revisor. Solo lectura. Primero steelman, luego roles, luego contrainterrogatorio. Salida: Blockers / Should fix / Disagreements / Not checked.
- `agents/council-lead.md` — el líder. Mapea el proyecto, elige roles y modelos, lanza varias instancias de `council` en paralelo y fusiona sus informes.

## Instalación

Copia los archivos en uno de estos directorios:

```text
.opencode/agents/          # solo el proyecto actual
~/.config/opencode/agents/ # global, todos los proyectos
```

OpenCode recarga los agentes en caliente: no hace falta reiniciar.

## Uso

- Selecciona `council-lead` como agente principal de la sesión y pídele que revise un proyecto.
- O ejecuta `council` como subagente sobre un artefacto concreto.
- Modos: `quick`, `council` (por defecto), `as <role>`, `red team`, `steelman`.

## Los roles

- **Antagonistas** — abogado del diablo, steelman, red team, escéptico del "demuéstralo".
- **Usuarios** — novato del primer día, agotado a las 3am, usuario hostil, usuario con limitaciones de accesibilidad, extranjero cultural.
- **Lentes profesionales** — auditor, ingeniero de seguridad, abogado, on-call, ingeniero de carga, ingeniero del caos, mantenedor dos años después, archivista.
- **Roles de producto** — quien paga, competidor, periodista de escándalo, paranoico de la privacidad.

## Política de modelos

`council-lead` clasifica los modelos por precio del catálogo de OpenCode en tiempo de ejecución, nunca de memoria:

- modelos locales — gratis, pero más lentos y peores con contexto largo;
- modelos en la nube gratuitos — para amplitud en paralelo;
- modelos de pago — solo con consentimiento explícito.

## Demo

![Council revisando un pequeño script de Python](docs/assets/terminal-demo.svg)

El ejemplo revisado: [`examples/buggy_invoice.py`](examples/buggy_invoice.py).

## Licencia

MIT. Ver [LICENSE](LICENSE).
