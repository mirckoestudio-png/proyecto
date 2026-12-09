# Skills, agentes y herramientas instaladas en este repo

| Paquete | Versión | Fuente | Qué se instaló |
|---|---|---|---|
| ponytail | 5.3.3 (tag v5.3.3) | https://github.com/DietrichGebert/ponytail | Complemento completo (6 skills, hooks y tablero de estadísticas), activado en `.claude/settings.json` |
| agent-skills | 0.6.14 (tag 0.6.14) | https://github.com/addyosmani/agent-skills | 25 skills en `.claude/skills/` y 4 agentes en `.claude/agents/` |
| playwright | 97d48671a0c2 | https://github.com/anthropics/claude-plugins-official/tree/main/external_plugins/playwright | Servidor MCP en `.mcp.json` |

Licencias originales en `.claude/licenses/` (MIT para ponytail y agent-skills, Apache 2.0 para claude-plugins-official).

## Qué NO se instaló, y por qué
- **Hooks de agent-skills** (`session-start.sh`, caché de documentación).
- **Comandos de agent-skills** (`/plan`, `/review`, `/test`, `/build`...): pisarían comandos propios de Claude Code; las mismas funciones están en las skills.

## Playwright en la nube
`.mcp.json` usa el Chromium ya instalado en los contenedores de Claude Code en la nube (`/opt/pw-browsers/chromium`), en modo headless y con `--no-sandbox`. En una computadora propia habría que sacar esas tres opciones.

## Tablero de ponytail
- Instalado como complemento permanente del proyecto (`claude plugin install ponytail@ponytail --scope project`), versión fijada en v5.3.3 en `.claude/settings.json`.
- Después de cada turno guarda una fila (costo, turnos, tiempo, tokens, tests) en `~/.config/ponytail/band/<proyecto>.csv` y muestra el tablero arriba del cuadro de texto.
- El webhook está vacío: nada sale del contenedor.
- En la nube, ese CSV vive en el contenedor y se pierde cuando el contenedor se recicla.
