# Instrucciones para agentes

Estas instrucciones son para cualquier agente (Claude Code, Copilot, Codex...) que trabaje en este repositorio. Complementan [CONTRIBUTING.md](CONTRIBUTING.md), que también hay que seguir.

El idioma del proyecto es el español: commits, issues, pull requests y código se escriben en español.

## Commits

Cuando se haga o se sugiera un commit:

- Un cambio atómico, mínimo, de código o documentación.
- Referencia a un único issue, que va **al principio** de la cabecera: `#184 Añade instrucciones para agentes`.
- Explica qué cambia y por qué, de forma breve. No más de 120 caracteres en total (sin contar la línea de atribución, si la hay).

## Pull requests

Cuando se cree o se sugiera un pull request, la descripción **debe** seguir exactamente la plantilla [.github/pull_request_template.md](.github/pull_request_template.md), manteniendo sus encabezados y su orden, y sustituyendo el texto de ejemplo por el contenido real:

```markdown
# <Título del pull request>

## Descripción
<Qué cambia y por qué>

## Issue(s) asociado(s)
Closes #<número>

## Mención
TODOS | @<persona que debe revisarlo>
```

- No añadir secciones nuevas (como "Summary" o "Test plan") ni cambiar los nombres de las existentes.
- El título del PR debe coincidir con el encabezado `#` de la descripción.
- La rama se nombra empezando por el número de issue: `184-agents`.
- En "Mención" se pone `TODOS` cuando el PR lo deben revisar todos; si debe revisarlo alguien en concreto y no se sabe quién, preguntar en lugar de inventarlo.
- Cualquier línea de atribución del agente va al final, después de la sección "Mención".
