# Skills, agentes y herramientas instaladas en este repo

| Paquete | Versión | Fuente | Qué se instaló |
|---|---|---|---|
| ponytail | 5.3.3 (tag v5.3.3) | https://github.com/DietrichGebert/ponytail | 6 skills en `.claude/skills/ponytail*` |
| agent-skills | 0.6.14 (tag 0.6.14) | https://github.com/addyosmani/agent-skills | 25 skills en `.claude/skills/` y 4 agentes en `.claude/agents/` |
| playwright | 97d48671a0c2 | https://github.com/anthropics/claude-plugins-official/tree/main/external_plugins/playwright | Servidor MCP en `.mcp.json` |

Licencias originales en `.claude/licenses/` (MIT para ponytail y agent-skills, Apache 2.0 para claude-plugins-official).

## Qué NO se instaló, y por qué
- **Hooks de ponytail** (scripts JS que corren en cada turno, guardan un registro de costos en `~/.config/ponytail/` y pueden mandarlo a un webhook). Sin ellos, las skills funcionan igual al invocarlas; lo que no anda es el "tablero" automático (`/ponytail-gain`, `band import`).
- **Hooks de agent-skills** (`session-start.sh`, caché de documentación).
- **Comandos de agent-skills** (`/plan`, `/review`, `/test`, `/build`...): pisarían comandos propios de Claude Code; las mismas funciones están en las skills.

## Playwright en la nube
`.mcp.json` usa el Chromium ya instalado en los contenedores de Claude Code en la nube (`/opt/pw-browsers/chromium`), en modo headless y con `--no-sandbox`. En una computadora propia habría que sacar esas tres opciones.
