# Contexto del proyecto (memoria para Claude)

## Objetivo del usuario
- Construir una fuente de ingresos online y remota, a largo plazo ("ladrillo a ladrillo"), que con el tiempo genere trabajo y le dé tranquilidad económica.
- Trabaja desde su computadora, con Claude dentro de este repositorio de GitHub.
- Recursos: algo de capital inicial y mucho tiempo (hasta 16 h/día). No necesita ganar plata ya.
- Idioma de conversación: español rioplatense (usar "vos").
- Investigación terminada (`reports/Problemas sin resolver en internet.md`); ahora en etapa de validación con gente real.

## Cómo quiere trabajar
- NO escribir más `docs/bitacora.txt` ni `docs/bitacora.html` (pedido del usuario, 9/12/2026). Quedan como registro histórico.
- La bitácora viva es el Google Doc "Bitácora del proyecto" (id `1xthJ3TFQ9BgN6XPd87vkkXmTa9RyrKF0uLBCz2PWACI`). Si hay que actualizarla, editar ESE archivo con el conector Google Docs (`update_doc`), nunca crear otro.

## Evitar (saturado)
- Wrappers genéricos de IA, dropshipping, cursos de "hacer plata online", agencias de IA genéricas, bots de trading/cripto, canales faceless.

## Perfil del usuario (9/12/2026)
- Vive en Argentina. Trabajó en el sector contable de un estudio contable familiar.
- Habla inglés. Programa muy poco (Claude construye).
- Capital: unos 100 USD para empezar.
- Se anima a vender y a hablar con gente; tiempo ilimitado.
- Cobra con Mercado Pago; necesita alternativas para cobrar desde España, EE.UU. y Chile.
- Contactos: Claude arma las listas de gente para contactar en remoto; el usuario busca en persona.
- Regla de validación acordada: seguir con un problema solo si 5 de 15 cuentan el dolor en plata u horas sin sugerírselo y 3 pagan algo.

## Organización del repo
- `research_notes/<título>/`: notas de investigación.
- `reports/`: informes finales de investigación.
- `docs/bitacora.txt` y `docs/bitacora.html`: bitácora vieja, ya no se actualiza.

## Herramientas instaladas en el repo
- Skills en `.claude/skills/` (ponytail + agent-skills), agentes en `.claude/agents/`, navegador Playwright vía `.mcp.json`. Detalle en `.claude/SKILLS-INSTALADAS.md`.
