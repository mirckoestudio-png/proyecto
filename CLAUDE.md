# Contexto del proyecto (memoria para Claude)

## Objetivo del usuario
- Construir una fuente de ingresos online y remota, a largo plazo ("ladrillo a ladrillo"), que con el tiempo genere trabajo y le dé tranquilidad económica.
- Trabaja desde su computadora, con Claude dentro de este repositorio de GitHub.
- Recursos: algo de capital inicial y mucho tiempo (hasta 16 h/día). No necesita ganar plata ya.
- Idioma de conversación: español rioplatense (usar "vos").
- Todavía no eligió idea: estamos explorando problemas de todo tipo para resolver.

## Cómo quiere trabajar
- Que le explique lo que voy haciendo en una bitácora: `docs/bitacora.txt` (la pidió en .txt) y `docs/bitacora.html` (panel lateral). Mantener las dos actualizadas en cada paso importante y reenviarlas con SendUserFile.
- También hay una copia en Google Docs, "Bitácora del proyecto" (id `1xthJ3TFQ9BgN6XPd87vkkXmTa9RyrKF0uLBCz2PWACI`). Actualizar SIEMPRE ese mismo archivo (conector Google Docs, `update_doc`), no crear otro.

## Evitar (saturado)
- Wrappers genéricos de IA, dropshipping, cursos de "hacer plata online", agencias de IA genéricas, bots de trading/cripto, canales faceless.

## Pendiente de saber del usuario
- País desde donde trabaja (define cómo cobrar), oficio/experiencia previa, si programa, capital aproximado, nivel de inglés, si se anima a vender/hablar con clientes.

## Organización del repo
- `research_notes/<título>/`: notas de investigación.
- `reports/`: informes finales de investigación.
- `docs/bitacora.txt` y `docs/bitacora.html`: bitácora visible para el usuario.

## Herramientas instaladas en el repo
- Skills en `.claude/skills/` (ponytail + agent-skills), agentes en `.claude/agents/`, navegador Playwright vía `.mcp.json`. Detalle en `.claude/SKILLS-INSTALADAS.md`.
