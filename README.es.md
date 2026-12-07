# Council Agent

**Un revisor multiperspectiva para [OpenCode](https://opencode.ai) que devuelve hallazgos verificables, no opiniones.**

![License: MIT](https://img.shields.io/badge/license-MIT-f0b429) ![For OpenCode](https://img.shields.io/badge/for-OpenCode-67e8f9)

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · Español · [Deutsch](README.de.md) · [Français](README.fr.md) · [Português](README.pt.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [हिन्दी](README.hi.md) · [العربية](README.ar.md)

**Sitio:** https://ildargiv.github.io/council-agent/

---

Council hace que un mismo agente mire el mismo artefacto a través de varias lentes incompatibles — abogado del diablo, usuario novel, usuario agotado a las 3 de la mañana, usuario hostil, auditor, ingeniero de seguridad, abogado, ingeniero de guardia, mantenedor — y lo convierte en un informe priorizado.

La mayoría de las revisiones producen una sola voz, y una sola voz tiene puntos ciegos. Council fuerza al artefacto a pasar por perspectivas que discrepan por diseño, y luego hace cada afirmación comprobable: **ubicación, escenario, esperado vs real, cómo verificar**. Nunca dice solo "esto podría ser un problema".

## Por qué Council

- **Steelman primero.** La versión más fuerte de tu intención se enuncia antes de que nadie la ataque, así la crítica golpea lo real, no un hombre de paja.
- **Evidencia o no es un hallazgo.** Cada hallazgo lleva ubicación, escenario, esperado vs real y una forma de verificarlo.
- **La discrepancia es una función.** Cuando dos roles quieren cosas opuestas, Council no las promedia. Convierte el conflicto en una decisión con un precio de cada lado.
- **No gana.** El objetivo es claridad para quien debe decidir, no la lista más larga de quejas.

## Cómo funciona una revisión

1. **Pasaporte** — qué es, para quién, qué promete. De tres a cinco líneas.
2. **Steelman** — la versión más fuerte de la intención, antes de cualquier ataque.
3. **Selección de roles** — qué lentes encajan con este artefacto y por qué. Una línea por rol.
4. **Ejecución** — cada rol informa: qué revisó, qué encontró, qué no pudo.
5. **Contrainterrogatorio** — donde los roles se contradicen, el conflicto se convierte en una decisión con un precio por cada lado.
6. **Orden** — `Blockers` → `Should fix` → `Polish` → `Open questions`.
7. **Veredicto** — una línea y el siguiente paso.

## Los roles

- **Antagonistas** — abogado del diablo, steelman, red team, escéptico del "demuéstralo".
- **Usuarios** — novato del primer día, agotado a las 3am, usuario hostil, usuario con limitaciones de accesibilidad, extranjero cultural.
- **Lentes profesionales** — auditor, ingeniero de seguridad, abogado, on-call, ingeniero de carga, ingeniero del caos, mantenedor dos años después, archivista.
- **Roles de producto** — quien paga, competidor, periodista de escándalo, paranoico de la privacidad.

Council elige 3–7 roles que encajan con el artefacto. Una herramienta CLI no necesita las mismas lentes que un flujo de pagos o un README público.

## Modos

| Modo | Qué hace |
|---|---|
| `quick` | 3 roles, informe corto |
| `council` | por defecto: 5–7 roles |
| `as <role>` | una lente, en profundidad |
| `red team` | solo ataque |
| `steelman` | solo defensa |

## Modo multi-cerebro

`council-lead` puede repartir varias instancias de Council entre distintos modelos y sintetizar lo que vuelve. Cada cerebro recibe un foco para que los informes no se conviertan en cuatro copias de la misma revisión:

| Cerebro | Foco |
|---|---|
| A | Red team — abogado del diablo + ataque |
| B | Usuario — novato, agotado, hostil, accesibilidad |
| C | Operaciones — auditor, on-call, mantenedor, caos |
| D | Defensa — steelman, abogado, competidor, privacidad |

El valor está en la síntesis:

- **Consenso** (2+ cerebros independientes) → alta confianza.
- **Hallazgo de un solo cerebro** → verificar antes de confiar.
- **Contradicción** → no se promedia. Se convierte en una decisión con el precio de cada opción.

## Política de modelos

`council-lead` clasifica los modelos por precio del catálogo de OpenCode en tiempo de ejecución, nunca de memoria:

- **Modelos locales** — gratis, pero más lentos y peores con contexto largo. Ideales para cortes breves y borradores.
- **Modelos en la nube gratuitos** — para amplitud en paralelo sin factura.
- **Modelos de pago** — solo con consentimiento explícito. Nunca se gastan por defecto.

## Informe de ejemplo

Revisado: [`examples/buggy_invoice.py`](examples/buggy_invoice.py) en modo `quick`.

![Council revisando un pequeño script de Python](docs/assets/terminal-demo.svg)

> **Veredicto: needs work** — el camino feliz imprime, pero la entrada vacía, los descuentos deshonestos y las monedas mezcladas producen dinero incorrecto.
>
> **Bloqueantes:** `average_invoice([])` divide por cero; `apply_discount(data, 150)` produce facturas negativas; USD y EUR se suman como si fueran la misma moneda.

## Qué hay en el repositorio

```text
agents/
  council.md        # el cerebro revisor (solo lectura)
  council-lead.md   # el líder: mapea, elige, lanza, sintetiza
docs/
  index.html        # la página de aterrizaje (GitHub Pages)
  assets/           # demo de terminal
examples/
  buggy_invoice.py  # el artefacto de demo
```

## Instalación

Copia los agentes en uno de estos directorios:

```text
.opencode/agents/          # solo el proyecto actual
~/.config/opencode/agents/ # global, todos los proyectos
```

OpenCode recarga los agentes en caliente: no hace falta reiniciar. Sin dependencias ni build: solo agentes Markdown.

## Uso

- Selecciona `council-lead` como agente principal de la sesión y pídele que revise un proyecto.
- O ejecuta `council` como subagente sobre un artefacto concreto.
- Ejemplos: `Revisa este PR como council`, `Haz red team de este diseño de API`, `Revisa este documento como abogado`.

## FAQ

**¿Council edita mi código?**
No. El revisor se ejecuta en solo lectura (`edit` está denegado por permisos). Informa; tú decides.

**¿Qué puedo revisar?**
Código, diffs, documentos, prompts, especificaciones de UI, esquemas, conjuntos de datos, READMEs.

**¿Cuántos roles se ejecutan?**
3–7 por ejecución, según el modo y el artefacto.

**¿Envía mi código a algún sitio?**
Se ejecuta en tu sesión de OpenCode con el modelo que configuraste. No hay servicio externo.

**¿Cómo activo el modo multi-cerebro?**
Selecciona `council-lead`. Propone una lista de modelos y focos, y pregunta antes de gastar.

**¿Puedo añadir mis propios roles?**
Sí. Edita el catálogo de roles en `agents/council.md`.

## Limitaciones

- Es un revisor, no una suite de pruebas completa. Puede ejecutar comprobaciones seguras, pero no reemplaza CI.
- Los hallazgos que no pudo verificar se marcan **Not checked** en lugar de inventarse.
- La calidad de las personas depende del modelo. Los modelos débiles pueden derivar en teatro de personajes.
- No toma decisiones de producto por ti. Hace visibles los compromisos.

## Licencia

MIT. Ver [LICENSE](LICENSE).
