# Problemas de flujo de trabajo de profesionales independientes y creadores (freelancers, creadores, devs, docentes/tutores, académicos, coaches/terapeutas)

Nota de método (leer antes): investigación hecha el 9-dic-2026 con unas 25 búsquedas web. **Reddit no fue accesible** (el dominio está bloqueado para el buscador y para la descarga). Tampoco se pudieron abrir páginas completas: fallaron campaignlive.com, indiehackers.com, alitu.com, wallbit.io, tubefilter.com, ehrsource.com, hn.nuxt.dev e iprofesional.com (DNS bloqueado en esta sesión). Además, **se agotó el cupo de búsquedas web** antes de cubrir newsletters, moderación de comentarios, estudiantes, coaches, i18n/docs para devs y la disponibilidad de Stripe en LATAM. Por eso las citas son fragmentos o paráfrasis que devolvió el buscador, no lecturas verificadas de la página completa. Si una fuente es vendedor interesado, va marcado.

Leyenda de puntuaciones (1–5, **estimación propia del investigador**, no dato de la fuente): **Dolor** · **Tamaño** (cuánta gente y con qué frecuencia) · **DaP** (disposición a pagar) · **Hueco** (5 = no hay buena solución) · **Facilidad** (5 = una persona + IA saca un MVP en semanas) · **Acceso** (5 = clientes fáciles de alcanzar). La **solidez de la evidencia** va como Fuerte (encuesta o dato primario), Media (varias fuentes o anécdotas convergentes) o Débil (una fuente o señal indirecta). Lo anterior a 2025 se marca **[ANTIGUO]**.

---

## 1. Freelancers: cobros internacionales (LATAM), facturación e impuestos entre países, pagos tardíos, propuestas, onboarding, scope creep, time tracking

### Takeaway
El dolor más grande y mejor documentado es que **cobran tarde** (85% de los freelancers les pagan tarde al menos a veces). Para hispanohablantes se suma un dolor específico, poco atendido por herramientas en inglés: **cobrar USD desde LATAM y dejarlo en regla fiscal y cambiariamente** (Factura E en Argentina, CFDI a extranjeros en México, Verifactu en España). El scope creep y el feedback disperso por WhatsApp o email son dolores reales, aunque con datos menos sólidos.

### Cited Findings

**F1. Cobrar USD desde LATAM se pierde por comisiones apiladas (SWIFT, retiro, conversión), de 2% a ~10% del ingreso**
- Quién: freelancers y devs remotos en Argentina, Venezuela, Colombia y otros países de LATAM que facturan a clientes de EE. UU. o Europa.
- Evidencia: El Cronista titula "Cobrar desde el exterior: las claves para no perder hasta 10% de los ingresos" — [Cronista](https://www.cronista.com/finanzas-mercados/cobrar-desde-el-exterior-las-claves-para-no-perder-hasta-10-de-los-ingresos/). Las transferencias SWIFT cuestan entre 20 y 150 USD según el banco receptor — [iProfesional](https://www.iprofesional.com/finanzas/444811-conviene-payoneer-comisiones-actualizadas-para-pasar-dolares-a-un-banco-local). Payoneer cobra hasta 2% por retirar a cuentas en USD en Argentina — [Payoneer ES](https://www.payoneer.com/es/resources/business/estrategias-para-usar-y-mover-tus-fondos-en-argentina/). Cobra además 1% en transferencias USD — [Payoneer LATAM](https://payoneer.com/resources/general-payments/paying-contractors-and-remote-employees-in-latin-america) — y una cuota anual de 29,95 USD si se reciben menos de 2.000 USD/año — [Wise blog](https://wise.com/us/blog/online-earning-with-payoneer). Wise recibe por ACH sin costo, pero cobra 0,4–0,7% al convertir, y algunos usuarios reportan problemas para verificar cuentas desde ciertos países de LATAM — [VaultLeap, competidor](https://vaultleap.com/blog/top-5-platforms-to-receive-usd-in-latin-america-2026). Recibir un wire en Wise cuesta 6,11 USD — [Wallbit, competidor](https://www.wallbit.io/en/blog/wallbit-fees-wise-payoneer-comparison-2026).
- Soluciones actuales y por qué fallan: Payoneer, Wise, Deel, Wallbit, VaultLeap y stablecoins. Ninguna sirve para todos los casos. La prensa recomienda combinar dos plataformas y comparar comisión total y tipo de cambio según monto, cliente y urgencia — [Cronista, 3 vías](https://www.cronista.com/infotechnology/finanzas-digitales/freelancers-argentinos-las-3-vias-para-recibir-dolares-del-exterior-y-evitar-errores/); [iProUP](https://www.iproup.com/empleo/69818-como-evitar-perder-ingresos-por-comisiones-al-cobrar-del-exterior). **Mover dinero exige licencia (excluido).** Lo construible es un simulador o comparador del costo total por ruta, sin custodia de fondos.
- Puntuación: Dolor 4 · Tamaño 5 · DaP 2 · Hueco 2 · Facilidad 3 · Acceso 5 — Idioma: ES — Evidencia: Media (prensa + vendedores).

**F2. Conciliar los cobros del exterior con las reglas cambiarias y fiscales argentinas (BCRA/ARCA)**
- Quién: freelancers argentinos (monotributistas o responsables inscriptos) que cobran en USD.
- Evidencia: según Deel, la contratación de argentinos por empresas del exterior creció 25% en 2025, y el 93% de sus contratistas argentinos retiró en dólares (may-2025 a abr-2026). Según iProfesional, "el dinero no viaja de forma simple", y las reglas del BCRA y los controles de ARCA suman complejidad. Los bancos locales no pueden cobrar por acreditar divisas, pero sí trasladar costos documentados de bancos del exterior — [iProfesional, jul-2026](https://www.iprofesional.com/tecnologia/460003-como-cobrar-en-dolares-desde-argentina-pagando-menos-comisiones).
- Soluciones actuales y por qué fallan: contador más planilla. En esta ronda no encontré una herramienta específica que concilie cobros (Payoneer, Wise, Deel, cripto) con facturas E y registros para ARCA.
- Puntuación: Dolor 4 · Tamaño 4 · DaP 3 · Hueco 4 · Facilidad 3 · Acceso 5 — Idioma: ES — Evidencia: Media.

**F3. Cobrar en stablecoins (USDC/USDT): registro, salida a moneda local y respaldo fiscal**
- Quién: freelancers de LATAM que cobran en cripto para evitar comisiones o controles.
- Evidencia: según Innovación Digital 360, las stablecoins ganan terreno como forma de cobro — [Innovación Digital 360, jun-2026](https://www.innovaciondigital360.com/pago-electronico/como-prefieren-cobrar-argentinos-trabajan-exterior/). Deel lanzó una billetera USDC para freelancers — [Cronista](https://www.cronista.com/infotechnology/finanzas-digitales/freelancers-argentinos-las-3-vias-para-recibir-dolares-del-exterior-y-evitar-errores/).
- Soluciones actuales y por qué fallan: exchanges y billeteras. El registro contable y fiscal queda a cargo del usuario (inferencia). Evitar custodia y exchange, que son actividades reguladas; una herramienta de registro y reportes sí es construible.
- Puntuación: Dolor 3 · Tamaño 3 · DaP 3 · Hueco 4 · Facilidad 3 · Acceso 4 — Idioma: ES — Evidencia: Débil.

**F4. Facturación de exportación de servicios (Factura E) y elección de régimen en Argentina**
- Quién: devs, diseñadores y redactores argentinos que facturan al exterior.
- Evidencia: lo habitual es inscribirse como monotributista o responsable inscripto y facturar exportación de servicios — [Coderhouse](https://www.coderhouse.com/mx/coderlibrary/cobrar-dolares-freelancer-tech-argentina).
- Soluciones actuales y por qué fallan: portal de ARCA y contadores. No encontré un asistente especializado (en esta ronda no se buscó a fondo).
- Puntuación: Dolor 3 · Tamaño 4 · DaP 3 · Hueco 3 · Facilidad 3 · Acceso 5 — Idioma: ES — Evidencia: Débil-Media. Riesgo: la normativa cambia seguido.

**F5. Emitir CFDI a clientes extranjeros desde México (RFC genérico, régimen 616, IVA 0% condicionado)**
- Quién: freelancers mexicanos (muchos en RESICO) con clientes de EE. UU. o Europa.
- Evidencia: a un cliente extranjero sin RFC se le factura con la clave genérica XEXX010101000 y el régimen del receptor 616 "Sin obligaciones fiscales". Solo los servicios que la ley considera exportación (art. 29 LIVA) van a tasa 0%. Un riesgo práctico: el cliente es extranjero, pero el depósito llega desde la cuenta local de un intermediario. Un CFDI mal llenado se cancela y se vuelve a emitir — [Praxium](https://praxiumconsultores.com/blog/puedo-facturar-a-un-cliente-extranjero); [Siempre al Día](https://siemprealdia.co/mexico/fiscal/rfc-generico-para-extranjeros-en-el-cfdi/); [El Conta](https://elconta.mx/cfdi-emitidos-residentes-extranjero/).
- Soluciones actuales y por qué fallan: facturadores CFDI genéricos y contador. No guían el caso de exportación de servicios ni guardan la evidencia (contrato, estados de cuenta) que recomiendan las fuentes (inferencia).
- Puntuación: Dolor 3 · Tamaño 3 · DaP 3 · Hueco 3 · Facilidad 3 · Acceso 4 — Idioma: ES — Evidencia: Media (blogs contables).

**F6. Errores frecuentes al emitir CFDI en RESICO (régimen simplificado mexicano)**
- Quién: personas físicas en RESICO, entre ellas muchos freelancers.
- Evidencia: hay guías dedicadas a "7 errores frecuentes al emitir CFDI en el RESICO" y a sus consecuencias — [Siempre al Día](https://siemprealdia.co/mexico/fiscal/errores-al-emitir-cfdi-en-el-resico/), y al "CFDI global en el RESICO" en 2025 — [IDC Online](https://idconline.mx/fiscal-contable/2025/07/21/cfdi-global-en-el-resico-claves-para-cumplir-con-el-sat).
- Soluciones actuales y por qué fallan: facturadores con validación básica, mercado con mucha oferta local (inferencia).
- Puntuación: Dolor 3 · Tamaño 4 · DaP 2 · Hueco 2 · Facilidad 3 · Acceso 4 — Idioma: ES — Evidencia: Débil.

**F7. Verifactu (España): software de facturación certificado obligatorio con fechas que cambian**
- Quién: autónomos españoles que facturan con software.
- Evidencia: según los artículos más recientes, la obligación arranca el 1-ene-2027 para sociedades y el 1-jul-2027 para autónomos (RDL 15/2025) — [wwwhatsnew, oct-2026](https://wwwhatsnew.com/2026/10/26/verifactu-factura-electronica-obligatoria-autonomos-fechas/). Se aplazó un año en dic-2025 — [Última Hora](https://www.ultimahora.es/noticias/nacional/2025/12/02/2523773/verifactu-sistema-facturacion-digital-pymes-autonomos-aplaza-ano.html). El software debe estar certificado y mostrar QR — [B2Brouter](https://www.b2brouter.net/es/blog/verifactu-obligatorio-autonomos). La AEAT ofrece una aplicación gratuita de facturación — [Cronista España](https://www.cronista.com/espana/economia-finanzas/buenas-noticias-la-agencia-tributaria-lanza-una-aplicacion-gratuita-de-facturacion-para-todos-estos-trabajadores).
- Soluciones actuales y por qué fallan: muchos facturadores españoles más la app gratuita de la AEAT. **Mercado saturado, con cumplimiento técnico exigente.**
- Puntuación: Dolor 3 · Tamaño 5 · DaP 3 · Hueco 1 · Facilidad 2 · Acceso 4 — Idioma: ES — Evidencia: Media. Las fechas se contradicen entre fuentes.

**F8. Pagos tardíos y persecución manual de facturas**
- Quién: prácticamente todos los freelancers. Peor para mujeres y para cobros internacionales.
- Evidencia: al 85% de los freelancers les pagan tarde al menos a veces, y al 21% le pagan tarde o no le pagan más de la mitad de las veces (Remote, 2025) — [Remote](https://remote.com/en-ca/blog/contractor-management/reversing-late-payment-culture). Bonsai analizó facturas de más de 100.000 freelancers: el 29% se pagó tarde, con 31% de facturas tardías para mujeres frente a 24% para hombres — [Clockify, agregador](https://clockify.me/late-invoice-statistics); [Agiled, agregador](https://agiled.app/statistics/late-payment-statistics). El 56% de las pequeñas empresas de EE. UU. tiene facturas impagas, con un promedio adeudado de 17.500 USD — [QuickBooks 2025](https://quickbooks.intuit.com/r/small-business-data/small-business-late-payments-report-2025/). En el Reino Unido, el 32% sufrió un retraso de pago en 12 meses — [IPSE, Q1-2024, ANTIGUO](https://www.ipse.co.uk/policy/research/financial-wellbeing/late-payment-within-the-self-employed-sector.html). Los pagos a agencias y freelancers se retrasan cada vez más — [MediaPost](https://mediapost.com/publications/article/415441/payments-to-agencies-freelancers-increasingly-del.html).
- Soluciones actuales y por qué fallan: Bonsai, FreshBooks, Plutio y QuickBooks envían recordatorios genéricos, en inglés y sin escalamiento. Contra clientes de otro país no hay mecanismo práctico de cobro (inferencia).
- Puntuación: Dolor 5 · Tamaño 5 · DaP 4 · Hueco 2 en EN / 3–4 en ES · Facilidad 4 · Acceso 4 — Idioma: ambos — Evidencia: Fuerte. La atribución del 85% varía entre fuentes (Remote frente a Freelancers Union/Plutio).

**F9. Flujo de caja impredecible: no saber qué entra el mes próximo (freelancers y microagencias)**
- Quién: freelancers y microagencias con clientes que pagan tarde.
- Evidencia: las agencias de EE. UU. sufren una "cash flow crunch" por pagos tardíos y scope creep — [The Drum, may-2025](https://www.thedrum.com/news/2025/05/22/cash-flow-crunch-us-agencies-struggle-grow-late-payments-and-scope-creep-bite). Al 21% de los freelancers le pagan tarde o no le pagan más de la mitad de las veces — [Remote](https://remote.com/en-ca/blog/contractor-management/reversing-late-payment-culture).
- Soluciones actuales y por qué fallan: planillas y herramientas contables. Las previsiones no consideran la probabilidad de que cada cliente pague tarde (inferencia).
- Puntuación: Dolor 4 · Tamaño 4 · DaP 3 · Hueco 3 · Facilidad 4 · Acceso 4 — Idioma: ambos — Evidencia: Media.

**F10. Scope creep: cambios y revisiones que no se facturan**
- Quién: diseñadores, devs, redactores, agencias.
- Evidencia: según Ignition 2025 (cita secundaria), el 57% de freelancers y agencias pierde entre 1.000 y 5.000 USD al mes en scope creep no facturado — [DEV, cita de Ignition](https://dev.to/wilsonhoe/57-of-freelancers-lose-1kmonth-to-scope-creep-heres-the-tracking-system-that-stops-the-bleed-ban). El dato de que el 67% de los freelancers absorbe scope creep en todos sus proyectos **no está verificado** — [DEV](https://dev.to/wilsonhoe/67-of-freelancers-absorb-scope-creep-on-every-project-and-its-costing-them-7800year-in-29d1). En una encuesta a 1.060 creativos independientes, el 80% dice trabajar horas no pagadas con regularidad — [Prolific North](https://www.prolificnorth.co.uk/?p=143096). Hay hilos sobre el tema en la comunidad de Fiverr (nov-2025) — [Fiverr Community](https://community.fiverr.com/public/blogs/scope-creep-got-you-stressed-heres-how-to-take-back-control-2025-11-05) — y productos dedicados como RevisionDesk — [Product Hunt](https://www.producthunt.com/products/revisiondesk).
- Soluciones actuales y por qué fallan: contratos, plantillas de Notion, RevisionDesk. No hay un flujo simple que convierta cada pedido de cambio en una cotización aprobada por el cliente en el canal donde ya conversa con él (inferencia).
- Puntuación: Dolor 4 · Tamaño 5 · DaP 3 · Hueco 3 · Facilidad 4 · Acceso 4 — Idioma: ambos — Evidencia: Media (los porcentajes son de segunda mano).

**F11. Horas no facturadas: el time tracking no se traduce en cobro**
- Quién: freelancers por hora o por proyecto.
- Evidencia: el 80% de los creativos independientes trabaja horas no pagadas con regularidad — [Prolific North](https://www.prolificnorth.co.uk/?p=143096).
- Soluciones actuales y por qué fallan: Toggl, Clockify, Harvest. **Categoría saturada.** Miden horas, pero no detectan horas de comunicación o administración que deberían cobrarse (inferencia).
- Puntuación: Dolor 3 · Tamaño 5 · DaP 3 · Hueco 1 · Facilidad 4 · Acceso 4 — Idioma: ambos — Evidencia: Débil.

**F12. Feedback del cliente disperso entre email, Slack, WhatsApp y notas de voz**
- Quién: diseñadores, editores de video, desarrolladores web. En LATAM, WhatsApp es el canal principal (inferencia).
- Evidencia: en un post del foro de Figma (nov-2025), un freelancer cuenta que el feedback le llega por email, Slack y WhatsApp — [Figma Forum](https://forum.figma.com/ask-the-community-7/how-i-manage-clients-proposals-invoices-and-revisions-in-one-place-46899). Un concepto de SaaS describe perseguir feedback por WhatsApp, cadenas de email y notas de voz como una de las partes más frustrantes del diseño freelance — [Contra](https://contra.com/p/b7YM3REv-approve-flow-landing-page-saa-s).
- Soluciones actuales y por qué fallan: Approval Studio, Workflow, Frame.io, ClickUp. Obligan al cliente a entrar a otra herramienta y no integran WhatsApp (inferencia).
- Puntuación: Dolor 3 · Tamaño 4 · DaP 3 · Hueco 4 · Facilidad 3 (la API de WhatsApp tiene costos y límites) · Acceso 4 — Idioma: ambos (hueco en ES) — Evidencia: Débil-Media.

**F13. Rondas de revisión interminables y aprobaciones de diseño sin cierre**
- Quién: diseñadores y agencias creativas.
- Evidencia: según Adobe, el exceso de ciclos de feedback alarga los plazos, consume recursos y genera fricción — [Adobe](https://business.adobe.com/blog/basics/how-to-get-design-approval-from-clients). En las reseñas de Approval Studio se valoran la comparación de versiones y el seguimiento de revisiones — [G2](https://g2.com/products/approval-studio/reviews); también existe [Workflow.design](https://workflow.design/).
- Soluciones actuales y por qué fallan: herramientas de proofing pensadas para equipos y con precio de equipo (inferencia).
- Puntuación: Dolor 3 · Tamaño 4 · DaP 3 · Hueco 2 · Facilidad 4 · Acceso 4 — Idioma: EN/ambos — Evidencia: Débil-Media.

**F14. Herramientas fragmentadas para propuestas, contratos, facturas y revisiones**
- Quién: freelancers creativos y técnicos.
- Evidencia: el propio título del post del foro de Figma, "How I manage clients, proposals, invoices and revisions in one place", muestra la búsqueda de un todo-en-uno — [Figma Forum](https://forum.figma.com/ask-the-community-7/how-i-manage-clients-proposals-invoices-and-revisions-in-one-place-46899). Freelancers Union (may-2026) publica sobre los errores comunes que "keep costing people real money" (solo vi el título) — [Freelancers Union](https://blog.freelancersunion.org/2026/05/13/the-most-common-freelancer-mistakes-and-why-they-keep-costing-people-real-money/).
- Soluciones actuales y por qué fallan: Bonsai, HoneyBook, Dubsado, Plutio (conocimiento previo, no verificado en esta ronda). **Saturado en inglés.** En español hay poca oferta pensada para freelancers que cobran al exterior (inferencia).
- Puntuación: Dolor 3 · Tamaño 5 · DaP 3 · Hueco 2 · Facilidad 2 · Acceso 4 — Idioma: ambos — Evidencia: Débil.

**F15. Residencia fiscal y conteo de días por país para nómadas digitales (183 días, Schengen 90/180) con pruebas de presencia**
- Quién: nómadas digitales y freelancers que viajan.
- Evidencia (varias guías): la regla de 183 días no es universal. Alemania y Reino Unido aplican pruebas adicionales, y Estonia cuenta 183 días en cualquier ventana móvil de 12 meses. Confundir visa de nómada con residencia fiscal es "uno de los errores más comunes y caros". Los viajes dentro de Schengen a menudo no dejan sello, así que conviene guardar vuelos, trenes y estados de tarjeta. Se mencionan apps como TaxCalendar o Nomad Tax — [Europe Visa Check](https://europevisacheck.com/digital-nomad-visa/183-day-rule); [Global Citizen Solutions](https://www.globalcitizensolutions.com/183-day-rule/); [IMI Daily](https://www.imidaily.com/analysis/the-dangerous-183-day-tax-myth-that-could-cost-you-everything/); [DEV](https://dev.to/jettfu/tax-residency-guide-for-digital-nomads-2026-1mmh); [Nomad Tax Calendar](https://nomad-tax-calendar.pages.dev/guides/tax-residency). Según TNT Magazine (2026), "the digital nomad free ride is over" porque las visas y los impuestos se regulan cada vez más — [TNT Magazine](https://www.tntmagazine.com/life/expat-life/digital-nomad-visa-taxes-regulated-2026/).
- Soluciones actuales y por qué fallan: hay apps de conteo de días, pero no verifiqué su calidad ni si combinan reglas por país con un archivo de pruebas.
- Puntuación: Dolor 3 · Tamaño 3 · DaP 3 · Hueco 3 · Facilidad 4 · Acceso 4 — Idioma: EN (+ES) — Evidencia: Media (guías secundarias). Ojo: no debe dar asesoría fiscal, solo calcular y documentar.

**F16. Cobros que llegan por un intermediario local y complican probar la exportación de servicios**
- Quién: freelancers mexicanos (y probablemente de otros países) que cobran vía plataformas.
- Evidencia: el cliente es extranjero, pero el depósito llega desde la cuenta local de un intermediario. Se recomienda conservar como evidencia contrato, correspondencia y estados de cuenta — [Praxium](https://praxiumconsultores.com/blog/puedo-facturar-a-un-cliente-extranjero).
- Soluciones actuales y por qué fallan: archivo manual.
- Puntuación: Dolor 2 · Tamaño 2 · DaP 2 · Hueco 3 · Facilidad 3 · Acceso 3 — Idioma: ES — Evidencia: Débil.

### Inferences
- F1 a F5 y F16 forman un clúster que llamo "back-office del freelancer hispano que cobra afuera": cobro, conciliación, factura de exportación y evidencia fiscal. Casi todo el contenido disponible está en prensa en español y blogs contables, no en herramientas. Eso sugiere un hueco real en ES, con el riesgo de que la normativa cambia seguido (Argentina, España) y cada país es distinto, lo que obliga a elegir un solo país para el MVP.
- F8 (pagos tardíos) tiene la mejor evidencia cuantitativa de toda la investigación. En inglés hay oferta, pero los competidores la tratan como función secundaria de suites grandes. Un producto vertical de cobranza (recordatorios escalonados, intereses de mora, links de pago, plantillas en ES/EN, aviso por WhatsApp) puede competir por foco y por idioma.
- F10 y F12 se pueden combinar en "pedido de cambio → cotización → aprobación" vía WhatsApp o enlace, pensado para LATAM.

### Gaps
- No pude leer Reddit (r/freelance, r/devsarg, r/digitalnomad). Faltan citas textuales de usuarios.
- No encontré datos 2025–2026 sobre onboarding de clientes, propuestas o time tracking como dolor medido.
- No pude verificar el dato de Moovila/CRN (58,7% de proveedores de servicios citan el scope creep como su principal "profit killer" en 2025) porque no tenía la URL primaria.
- Tampoco quedó confirmada la versión de que Verifactu se postergaría hasta octubre de 2028, que menciona una sola fuente.
- Faltan precios y cuota de mercado de facturadores en español (Holded, Quipu, Alegra, Facturama, etc.).

---

## 2. Creadores: reutilización de contenido, patrocinios y brand deals, analítica multiplataforma, comunidad, edición, derechos y música, monetización en mercados hispanohablantes

### Takeaway
Los dolores con dinero detrás son los **brand deals**: pagos tardíos, gestión en hojas de cálculo, precios mal fijados y contratos. Hay muchos lanzamientos en inglés en Product Hunt (demanda validada, pero competencia), mientras que en español no encontré oferta. Los reclamos de **Content ID** y las licencias musicales son masivos y están mal resueltos. Los clips con IA, la analítica multiplataforma y la edición de podcasts están **saturados**.

### Cited Findings

**C1. Marcas y agencias pagan tarde a los creadores**
- Quién: creadores de YouTube, TikTok e Instagram con patrocinios, sobre todo micro y mid-tier.
- Evidencia: el 56% de los creadores sufrió pagos tardíos; de ellos, 48% dice que afectó su motivación y 46% reporta tensión financiera — [Tipalti, 2023, ANTIGUO](https://tipalti.com/blog/the-booming-creator-economy-what-brands-need-to-know/). En una encuesta Kolsquare/NewtonX 2025 a 783 creadores europeos, la comunidad sigue "grappling with financial instability, late payments, and creative burnout" — [Kolsquare](https://www.kolsquare.com/en-gb/free-ressources/voices-of-the-creator-economy-by-kolsquare-newtonx). Una investigación de Campaign concluye que los pagos tardíos son "often the norm, not the exception", junto con comisiones ocultas — [Campaign](https://campaignlive.com/article/inside-creator-economys-late-payment-crisis/1930374); [Campaign, informe](https://www.campaignlive.com/article/1930824).
- Soluciones actuales y por qué fallan: agencias de talento (que cobran comisión) y facturadores genéricos. No hay seguimiento de pagos por campaña con escalamiento (inferencia).
- Puntuación: Dolor 4 · Tamaño 4 · DaP 3 · Hueco 3 · Facilidad 4 · Acceso 4 — Idioma: ambos — Evidencia: Media (el dato duro es de 2023).

**C2. Brand deals gestionados en hojas de cálculo (pipeline, entregables, fechas, pagos)**
- Quién: YouTubers y creadores de 5.000 a 500.000 seguidores sin mánager.
- Evidencia: circulan plantillas gratuitas de Excel con 100 filas para registrar deals y pagos — [MySocial](https://mysocial.io/blog/brand-deal-tracker-template.md). Una agencia aconseja empezar con planilla, porque los creadores saltan a un CRM complejo "they don't update consistently" — [Creators Agency](https://creatorsagency.co/blog/how-to-track-youtube-brand-deals). Hay un tracker pago de 19 € para YouTubers de 5.000 a 100.000 suscriptores — [Payhip](https://payhip.com/b/nokrM). En Product Hunt hay al menos seis lanzamientos de nicho: [Sponsorship Manager](https://www.producthunt.com/p/sponsorship-manager/sponsorship-manager), [Creator Deal Tracker](https://www.producthunt.com/products/creator-deal-tracker), [Creator Deal Desk (multimoneda)](https://www.producthunt.com/products/creator-deal-desk), [SponsorTrack](https://www.producthunt.com/products/sponsortrack/reviews), [PitchToPaid](https://www.producthunt.com/products/pitchtopaid/alternatives) y [GetSponsored](https://peerlist.io/danielmo06/project/getsponsored). ClickUp tiene una plantilla de CRM para YouTubers — [ClickUp](https://clickup.com/p/crm-software/youtube-channel-manager).
- Soluciones actuales y por qué fallan: planillas o CRMs genéricos que se abandonan. Las apps de nicho son nuevas y no se ve ninguna dominante. No encontré ninguna en español.
- Puntuación: Dolor 3 · Tamaño 4 · DaP 3 · Hueco 3 (4 en ES) · Facilidad 5 · Acceso 4 — Idioma: EN (hueco ES) — Evidencia: Media (señal de oferta, no de demanda medida).

**C3. Precios mal fijados en brand deals (tarifas, derechos de uso, exclusividad)**
- Quién: creadores pequeños y medianos.
- Evidencia: un post de Product Hunt se titula "Creators are losing money on brand deals and don't realize it" — [Product Hunt](https://www.producthunt.com/p/undefined/creators-are-losing-money-on-brand-deals-and-don-t-realize-it). Según CreatorIQ 2025, el promedio por creador en campañas pagadas fue 11.400 USD y la mediana 3.000 USD, y el 10% superior se llevó el 62% de los pagos (53% en 2023) — [CreatorIQ](https://creatoriq.com/press/releases/state-of-creator-compensation-). El ingreso anual promedio de los creadores es menor a 45.000 USD — [TheWrap](https://www.thewrap.com/industry-news/industry-trends/creatoriq-creator-compensation-report). El 56% se siente infravalorado por compensación injusta (50%), expectativas irreales (42%) y pagos tardíos (34%) — [Tipalti, 2023, ANTIGUO](https://tipalti.com/blog/the-booming-creator-economy-what-brands-need-to-know/).
- Soluciones actuales y por qué fallan: calculadoras de tarifas sueltas y consejos en comunidades. No hay benchmarks por nicho e idioma (inferencia).
- Puntuación: Dolor 4 · Tamaño 4 · DaP 3 · Hueco 3 · Facilidad 4 · Acceso 4 — Idioma: ambos — Evidencia: Media.

**C4. Revisar contratos de patrocinio (exclusividades, derechos de uso, plazos de pago net-60/90)**
- Quién: creadores sin abogado ni mánager.
- Evidencia: existen automatizaciones de "YouTube Brand Deal Contract Approval with AI" — [Taskade](https://www.taskade.com/automate/youtube/youtube-brand-deal-approval). El 42% cita expectativas irreales como causa de sentirse infravalorado — [Tipalti, ANTIGUO](https://tipalti.com/blog/the-booming-creator-economy-what-brands-need-to-know/), y Campaign documenta comisiones ocultas — [Campaign](https://campaignlive.com/article/inside-creator-economys-late-payment-crisis/1930374).
- Soluciones actuales y por qué fallan: abogados caros y plantillas genéricas. **Cuidado:** debe ser una lista de verificación o un señalador de cláusulas, no asesoría legal.
- Puntuación: Dolor 3 · Tamaño 4 · DaP 3 · Hueco 3 · Facilidad 4 · Acceso 4 — Idioma: ambos — Evidencia: Débil.

**C5. Ingresos episódicos y falta de deals consistentes**
- Quién: la mayoría de los creadores monetizados.
- Evidencia: según CreatorIQ, "Revenue remains episodic and unpredictable, driven by one-off campaigns" — [CreatorIQ](https://creatoriq.com/press/releases/state-of-creator-compensation-). En una encuesta de jul-2025, la falta de deals consistentes es la barrera número 2 (17%) — [eMarketer](https://www.emarketer.com/content/creators--biggest-threat-business-growth-isn-t-burnout).
- Soluciones actuales y por qué fallan: marketplaces de marcas y outreach manual. Los creadores dependen de que la marca los encuentre (inferencia).
- Puntuación: Dolor 4 · Tamaño 4 · DaP 3 · Hueco 2 · Facilidad 3 · Acceso 4 — Idioma: ambos — Evidencia: Media-Fuerte.

**C6. Finanzas del creador con ingresos de varias fuentes y monedas (AdSense, marcas, Patreon, afiliados)**
- Quién: creadores, sobre todo en LATAM, que cobran en USD o EUR.
- Evidencia: los creadores reparten su atención entre YouTube Studio, Instagram Insights, TikTok, métricas de email y Patreon — [InfluenceFlow](https://influenceflow.io/resources/analytics-dashboard-for-creators-complete-guide-to-tracking-growing-monetizing-in-2026). Creator Deal Desk destaca como función el soporte multimoneda — [Product Hunt](https://www.producthunt.com/products/creator-deal-desk). Kolsquare reporta inestabilidad financiera — [Kolsquare](https://www.kolsquare.com/en-gb/free-ressources/voices-of-the-creator-economy-by-kolsquare-newtonx).
- Soluciones actuales y por qué fallan: planillas y contadores, porque las herramientas contables no entienden fuentes como AdSense (inferencia).
- Puntuación: Dolor 4 · Tamaño 4 · DaP 3 · Hueco 3 · Facilidad 3 · Acceso 4 — Idioma: ambos — Evidencia: Débil-Media.

**C7. Volatilidad del algoritmo como principal barrera de crecimiento**
- Evidencia: es la barrera número 1 (18%) — [eMarketer, encuesta CreatorIQ jul-2025](https://www.emarketer.com/content/creators--biggest-threat-business-growth-isn-t-burnout).
- Soluciones actuales y por qué fallan: herramientas de analítica. Es difícil de resolver con software.
- Puntuación: Dolor 4 · Tamaño 5 · DaP 2 · Hueco 2 · Facilidad 2 · Acceso 4 — Idioma: ambos — Evidencia: Fuerte (la encuesta), pero el problema es poco accionable.

**C8. Analítica fragmentada entre plataformas, con métricas que no se pueden comparar**
- Evidencia: una vista no se cuenta igual en YouTube, TikTok e Instagram — [InfluenceFlow](https://influenceflow.io/resources/multi-platform-creator-analytics-dashboard-the-complete-2026-guide). Varias herramientas listan soporte "parcial" para Shorts y Reels, y los planes enterprise tienen precio a medida — [Opus](https://opus.pro/blog/best-multi-platform-analytics-dashboards-for-shorts). Ejemplo de lanzamiento: [CreatorHub](https://www.producthunt.com/products/creatorhub/launches).
- Soluciones actuales y por qué fallan: Metricool, Dash Hudson y muchas más. **Categoría bastante saturada.**
- Puntuación: Dolor 3 · Tamaño 5 · DaP 2 · Hueco 2 · Facilidad 3 · Acceso 4 — Idioma: ambos — Evidencia: Media (fuentes de vendedores).

**C9. Reportes para sponsors y media kit con métricas verificables**
- Evidencia: Metricool publica guías para "show results to sponsors" — [Metricool](https://metricool.com/content-creator-social-media-reports/). Los creadores dependen de los brand deals pero temen la tensión con su audiencia, y solo el 15% confía plenamente en el contenido patrocinado de otros creadores — [Tubefilter, ago-2026](https://www.tubefilter.com/2026/08/16/creators-rely-on-brand-deals-but-worry-about-the-tension-between-sponsors-and-viewers-and-just-15-say-they-fully-trust-sponsored-content-from-other-creators/).
- Soluciones actuales y por qué fallan: capturas de pantalla y Canva. Los dashboards no generan un informe post-campaña por deal (inferencia).
- Puntuación: Dolor 3 · Tamaño 4 · DaP 3 · Hueco 3 · Facilidad 4 · Acceso 4 — Idioma: ambos — Evidencia: Débil-Media.

**C10. Encaje marca-audiencia: aceptar patrocinios sin erosionar la confianza**
- Evidencia: el mismo dato de Tubefilter, 15% de confianza plena — [Tubefilter](https://www.tubefilter.com/2026/08/16/creators-rely-on-brand-deals-but-worry-about-the-tension-between-sponsors-and-viewers-and-just-15-say-they-fully-trust-sponsored-content-from-other-creators/). Desde el lado de las marcas, "creator fit beats follower count" — [Marketing Dive](https://www.marketingdive.com/news/creator-fit-beats-follower-count-for-brands-heres-the-numbers-say/828421/).
- Puntuación: Dolor 3 · Tamaño 4 · DaP 2 · Hueco 3 · Facilidad 3 · Acceso 4 — Idioma: ambos — Evidencia: Débil.

**C11. Reclamos de Content ID a escala y disputas costosas en tiempo**
- Quién: YouTubers, especialmente de música, gaming, reacciones y educación.
- Evidencia: en 2025 hubo 2.502.941.368 reclamos de Content ID (+14%). Solo se disputaron 12.840.608 (0,51%), en más del 90% el titular eligió monetizar el video, y quienes disputan "come out as the winner more often than not" — [TorrentFreak](https://torrentfreak.com/youtube-processed-2.5-billion-content-id-copyright-claims-in-2025/). Un paper del NBER que probó Content ID con grabaciones propias apunta a incentivos que fomentan reclamos falsos — [NBER](https://conference.nber.org/conf_papers/f243285.pdf). YouTube restringió los reclamos manuales por usos muy cortos, pero eso no aplica a los automáticos — [YouTube Blog](https://blog.youtube/news-and-events/updates-to-manual-claiming-policies?m=1).
- Soluciones actuales y por qué fallan: el flujo nativo de disputa, uno por uno. Como pocos disputan y la mayoría gana, el inferido es que se pierde dinero por fricción (inferencia).
- Puntuación: Dolor 4 · Tamaño 5 · DaP 3 · Hueco 3 · Facilidad 3 · Acceso 4 — Idioma: ambos — Evidencia: Fuerte.

**C12. Música con licencia que igual recibe reclamos, sin un registro de licencias para defenderse**
- Evidencia: los sistemas automáticos pueden identificar música licenciada y generar reclamos; el consejo es guardar registros de procedencia y contactar al proveedor — [Skool, comunidad de creadores](https://www.skool.com/creatorboost/copyright-claims?p=b7253258). No todos los reclamos son falsos aunque se haya comprado una licencia — [Tunepocket, vendedor](https://www.tunepocket.com/false-copyright-claims-youtube/).
- Soluciones actuales y por qué fallan: cada biblioteca (Epidemic, Artlist, según conocimiento previo) protege solo su catálogo. No vi un "cofre" de licencias de varias bibliotecas que genere la disputa automáticamente.
- Puntuación: Dolor 3 · Tamaño 4 · DaP 3 · Hueco 4 · Facilidad 4 · Acceso 4 — Idioma: ambos — Evidencia: Débil-Media.

**C13. RPM bajo en mercados hispanohablantes de LATAM**
- Evidencia: los CPM de LATAM son más bajos por menor competencia de anunciantes. Venezuela está entre 0,20 y 0,80 USD, y el RPM efectivo puede quedar muy por debajo del 55% del CPM por saltos de anuncios y baja penetración de Premium — [Fluxnote](https://fluxnote.io/guides/youtube-cpm-latin-america-by-country). Una guía española estima CPM de 2 a 8 USD en LATAM — [Fluxnote España](https://fluxnote.io/guides/youtube-cpm-spain-2026).
- Soluciones actuales y por qué fallan: diversificar ingresos (marcas, membresías, productos), algo que hoy se arma a mano.
- Puntuación: Dolor 4 · Tamaño 4 · DaP 2 · Hueco 3 · Facilidad 2 · Acceso 5 — Idioma: ES — Evidencia: Media (blogs de vendedores).

**C14. Localización (subtítulos regionales, doblaje, metadatos) para llegar a Brasil o a audiencias en inglés**
- Evidencia: "generic subtitles won't cut it", y en Brasil, por el bajo nivel de inglés, sin portugués quedas fuera — [AIR Media-Tech](https://air.io/en/audience-growth/growing-your-youtube-audience-in-latam-mena-sea). El 50% de los ingresos de Ninja Kidz TV Português vino de Brasil pese a un RPM de 0,045 USD — [AIR Media-Tech](https://air.io/en/youtube-hacks/youtube-in-2025-10-countries-you-cant-ignore).
- Soluciones actuales y por qué fallan: autodoblaje de YouTube y doblaje con IA. **Categoría que se satura rápido.**
- Puntuación: Dolor 3 · Tamaño 4 · DaP 3 · Hueco 2 · Facilidad 3 · Acceso 4 — Idioma: ambos — Evidencia: Débil-Media (vendedor).

**C15. Podcasters: crecer la audiencia y ser descubiertos**
- Evidencia: es el desafío número 1 para el 72% en Alitu 2025 (558 podcasters independientes) — [Alitu](https://alitu.com/creator/content-creation/the-independent-podcaster-report-2025/). En RSS.com, crecimiento 70% y descubribilidad 32% (n=195) — [RSS.com](https://rss.com/blog/podcaster-insights-survey/). El 60% de quienes quieren empezar ve el marketing como barrera — [The Podcast Host](https://www.thepodcasthost.com/business-of-podcasting/fear-of-podcast-marketing/). Uno de cada tres podcasts abandona — [The Podcast Host](https://www.thepodcasthost.com/business-of-podcasting/1-in-3-podcast-quit/) (fecha no verificada).
- Puntuación: Dolor 4 · Tamaño 4 · DaP 2 · Hueco 2 · Facilidad 2 · Acceso 4 — Idioma: EN — Evidencia: Fuerte.

**C16. Podcasters: monetizar**
- Evidencia: lo cita el 39% en Alitu y el 24% en RSS.com — [Alitu](https://alitu.com/creator/content-creation/the-independent-podcaster-report-2025/); [RSS.com](https://rss.com/blog/podcaster-insights-survey/).
- Puntuación: Dolor 4 · Tamaño 4 · DaP 3 · Hueco 2 · Facilidad 3 · Acceso 4 — Idioma: EN — Evidencia: Fuerte.

**C17. Podcasters: tiempo de producción y burnout**
- Evidencia: tiempo y burnout 30%, problemas técnicos 21% — [Alitu](https://alitu.com/creator/content-creation/the-independent-podcaster-report-2025/). Edición y tiempo 13% — [RSS.com](https://rss.com/blog/podcaster-insights-survey/).
- Soluciones actuales y por qué fallan: Descript, Alitu, Riverside (conocimiento previo). **Saturado.**
- Puntuación: Dolor 4 · Tamaño 4 · DaP 3 · Hueco 1 · Facilidad 3 · Acceso 4 — Idioma: EN — Evidencia: Fuerte.

**C18. Podcasters: el costo del stack de herramientas**
- Evidencia: el 23% cita los costos de mantener el podcast — [Alitu](https://alitu.com/creator/content-creation/the-independent-podcaster-report-2025/).
- Puntuación: Dolor 3 · Tamaño 4 · DaP 2 · Hueco 2 · Facilidad 3 · Acceso 4 — Idioma: EN — Evidencia: Fuerte (el dato), Débil (como oportunidad).

**C19. El paso a video-podcast aumenta la carga de edición y equipo**
- Evidencia: el giro a video-first trajo "higher time, equipment, and editing demands" para independientes — [Radio Ink, dic-2025](https://radioink.com/2025/12/11/podcast-growth-masks-sustainability-gap-new-report-warns/).
- Puntuación: Dolor 3 · Tamaño 3 · DaP 3 · Hueco 2 · Facilidad 3 · Acceso 4 — Idioma: EN — Evidencia: Media.

**C20. Streamers y creadores de formato largo: encontrar momentos clipeables en VODs de horas (repurposing)**
- Evidencia: revisar un VOD largo es lo que más tiempo consume, y por eso muchos VODs "never get clipped at all" — [Programming Insider, 2026](https://programminginsider.com/your-best-plays-are-buried-in-a-six-hour-vod-how-streamers-actually-pick-clipping-software-in-2026/). Hay muchas herramientas de clips con IA, por ejemplo Choppity, que afirma 90% menos tiempo (dato del vendedor) — [Choppity](https://www.choppity.com/tools/free-ai-clip-maker/ai-clip-maker-for-twitch); [Opus API](https://www.opus.pro/blog/twitch-vod-to-clips-api); [VODcraft](https://www.producthunt.com/products/vodcraft-turn-your-stream-into-content).
- Puntuación: Dolor 3 · Tamaño 4 · DaP 3 · Hueco 1 · Facilidad 3 · Acceso 4 — Idioma: ambos — Evidencia: Media. **Saturado (excluir).**

### Inferences
- La plata de los creadores pequeños se pierde en la **parte administrativa de los brand deals** (C1–C4, C6, C9). Que haya seis o más lanzamientos de nicho en Product Hunt valida la necesidad, aunque ninguno parece dominar y no encontré oferta en español. Para un fundador hispanohablante, un "CRM + cobranza + tarifas + reporte post-campaña" en español y multimoneda es un ángulo defendible por idioma y mercado (creadores de LATAM y España cobrando a marcas en USD o EUR).
- C11 y C12 tienen escala enorme (2.500 millones de reclamos) y pocas disputas, aunque quien disputa suele ganar. Hay espacio para "gestión de licencias + disputa asistida", con el riesgo de depender de APIs de YouTube y de que la herramienta no parezca abuso del sistema de disputas.
- Lo ya saturado y a evitar: clips con IA (C20), edición de podcast (C17), analítica multiplataforma genérica (C8) y doblaje con IA (C14).
- Contraevidencia útil: encontrar invitados para un podcast lo cita solo el 7% — [Alitu](https://alitu.com/creator/content-creation/the-independent-podcaster-report-2025/). No es un dolor prioritario.

### Gaps
- No cubrí newsletters (Beehiiv, Substack, entregabilidad, sponsors) ni gestión de comentarios y comunidad (spam, estafas en comentarios) porque se agotó el cupo de búsquedas.
- No obtuve citas textuales de r/NewTubers, r/PartneredYoutube ni r/podcasting (Reddit bloqueado).
- Faltan datos sobre retención de VODs en Twitch: los números de 14 y 60 días los atribuye un vendedor que no pude identificar con certeza.
- No encontré datos de monetización específica de creadores hispanohablantes más allá del CPM (por ejemplo, tarifas de brand deals en LATAM).

---

## 3. Desarrolladores: encuestas (Stack Overflow 2025, JetBrains 2025), side projects, monitoreo, costos de cloud y APIs de IA, documentación, i18n

### Takeaway
El dolor nuevo, con evidencia y disposición a pagar (porque ahorra dinero directo), es el **gasto descontrolado e invisible en APIs de IA y cloud** en proyectos chicos: facturas sorpresa, ningún desglose por función o cliente, ningún tope duro y claves comprometidas. La frustración con el **código de IA "casi correcto"** es masiva (66%), pero ese espacio lo dominan jugadores grandes. Ojo: los devs tienden a construirse sus propias herramientas simples en lugar de pagar.

### Cited Findings

**D1. Código de IA "casi correcto" y desconfianza en su precisión**
- Evidencia: el 84% usa o planea usar IA. El 66% cita "AI solutions that are almost right, but not quite". El 46% desconfía de la precisión frente a un 33% que confía, y solo el 3% confía mucho — [Stack Overflow Blog](https://stackoverflow.blog/2025/07/29/developers-remain-willing-but-reluctant-to-use-ai-the-2025-developer-survey-results-are-here/); [VentureBeat](https://venturebeat.com/ai/stack-overflow-data-reveals-the-hidden-productivity-tax-of-almost-right-ai-code); [The Register](https://www.theregister.com/2025/07/29/coders_are_using_ai_tools/). Conflicto: un texto del blog de Stack Overflow presenta el 45% como la frustración número 1; la mayoría de los medios toma el 66%.
- Soluciones actuales y por qué fallan: los propios asistentes y los bots de revisión. Mercado dominado por actores grandes (inferencia).
- Puntuación: Dolor 4 · Tamaño 5 · DaP 3 · Hueco 2 · Facilidad 2 · Acceso 5 — Idioma: EN — Evidencia: Fuerte.

**D2. Depurar código generado por IA lleva más tiempo**
- Evidencia: lo dice el 45% — [Stack Overflow Blog](https://stackoverflow.blog/2025/07/29/developers-remain-willing-but-reluctant-to-use-ai-the-2025-developer-survey-results-are-here/); [The Register](https://www.theregister.com/2025/07/29/coders_are_using_ai_tools/).
- Puntuación: Dolor 4 · Tamaño 5 · DaP 3 · Hueco 2 · Facilidad 2 · Acceso 5 — Idioma: EN — Evidencia: Fuerte.

**D3. Facturas de APIs de IA sin desglose por función ni alertas**
- Quién: indie hackers, devs con side projects, SaaS pequeños con IA.
- Evidencia: un fundador vio su factura de Gemini pasar de unos cientos de dólares a más de 6.000 USD en un mes, "with no breakdown by feature and no alerts" (dic-2025) — [Indie Hackers](https://www.indiehackers.com/post/my-ai-saas-costs-were-a-black-box-so-i-built-a-dashboard-to-track-them-4f033064bb). Hubo un cargo inesperado de 80,17 USD de Claude — [DEV](https://dev.to/godnick/what-happened-when-i-got-a-surprise-80-claude-bill-5d83), y otro de 85 USD en una semana para un proyecto casi sin usuarios — [Indie Hackers](https://www.indiehackers.com/post/i-built-a-claude-chatgpt-api-relay-because-my-api-bill-was-eating-my-side-project-budget-9df60a6a52). Un hilo de Product Hunt pregunta "Has an AI tool ever sent you a surprise bill?" — [Product Hunt](https://www.producthunt.com/p/general/has-an-ai-tool-ever-sent-you-a-surprise-bill).
- Soluciones actuales y por qué fallan: los dashboards de cada proveedor no desglosan por función ni por cliente. Existen herramientas LLM-ops (por ejemplo [LLM Ops en IH](https://www.indiehackers.com/product/llm-ops); Helicone y Langfuse según conocimiento previo), pero varias apuntan a equipos más grandes (inferencia).
- Puntuación: Dolor 4 · Tamaño 4 · DaP 4 · Hueco 3 · Facilidad 4 · Acceso 5 — Idioma: EN — Evidencia: Media (anécdotas, varias autopromocionales).

**D4. No hay topes de gasto duros (hard caps o kill-switch) en proveedores de IA y cloud**
- Evidencia: un fundador construyó un "safety-first LLM gateway" después de ver a indie hackers recibir facturas de IA de 1.000 USD — [Indie Hackers](https://www.indiehackers.com/post/i-saw-indie-hackers-getting-1-000-ai-bills-so-i-built-a-safety-first-llm-gateway-and-you-can-steal-the-patterns-f290cb4c10). Otro creó alertas de gasto "because surprise invoices kept winning" — [Indie Hackers](https://www.indiehackers.com/post/i-built-ai-api-spend-alerts-scout-because-surprise-invoices-kept-winning-SsfSf2U0HBdYfhycvpgU). Un post en DEV dice que "the surprise AI bill problem is killing small products" — [DEV](https://dev.to/johns23424234324234/the-surprise-ai-bill-problem-is-killing-small-products-3298). La práctica recomendada es precargar créditos — [Product Hunt](https://www.producthunt.com/p/general/has-an-ai-tool-ever-sent-you-a-surprise-bill).
- Puntuación: Dolor 5 · Tamaño 4 · DaP 4 · Hueco 3 · Facilidad 4 · Acceso 5 — Idioma: EN — Evidencia: Media.

**D5. Facturas sorpresa de cloud y hosting en side projects sin ingresos**
- Evidencia: una factura de AWS de 340 USD en un proyecto sin ingresos — [DEV](https://dev.to/chnby/how-i-got-a-340-aws-bill-from-a-side-project-and-what-i-built-to-prevent-it-gi3). Más de 600 € de Google Maps sin aviso previo — [Indie Hackers, ~2020, ANTIGUO](https://www.indiehackers.com/post/got-hit-by-a-600-bill-by-google-maps-api-e4b495b6be).
- Puntuación: Dolor 4 · Tamaño 4 · DaP 3 · Hueco 3 · Facilidad 3 · Acceso 5 — Idioma: EN — Evidencia: Media.

**D6. Claves de API comprometidas que generan facturas enormes**
- Evidencia: The Register (may-2026) cubrió facturas sorpresa de IA en AWS y Google Cloud ligadas a claves de Google Cloud comprometidas con acceso a Gemini; los devs chicos pueden quedar "with debt far outside their budget" — [The Register](https://www.theregister.com/ai-ml/2026/05/18/surprise-ai-bills-leave-aws-and-google-cloud-users-aghast/5241348).
- Soluciones actuales y por qué fallan: escáneres de secretos que no detectan uso anómalo en tiempo real (inferencia).
- Puntuación: Dolor 5 · Tamaño 3 · DaP 4 · Hueco 3 · Facilidad 3 · Acceso 4 — Idioma: EN — Evidencia: Media.

**D7. No saber el margen por cliente o por uso en un SaaS con IA (pricing a ciegas)**
- Evidencia: "$211 MRR: a customer complaint exposed that I was losing money on every scan" — [Indie Hackers](https://www.indiehackers.com/post/211-mrr-a-customer-complaint-exposed-that-i-was-losing-money-on-every-scan-876a611474). Una app perdía el 40% de su ganancia en comisiones ocultas de APIs — [Indie Hackers](https://www.indiehackers.com/post/we-checked-an-app-that-was-losing-40-of-its-profit-to-hidden-api-fees-here-is-exactly-what-we-found-e34670ebde).
- Puntuación: Dolor 4 · Tamaño 3 · DaP 4 · Hueco 3 · Facilidad 4 · Acceso 5 — Idioma: EN — Evidencia: Media-Débil.

**D8. Mantenedores de open source sin pago y con burnout**
- Evidencia: el 60% de los mantenedores no cobra, cerca del 60% dejó o pensó dejar un proyecto, y el 61% de los no pagados mantiene solo — [The Register, feb-2025, sobre la encuesta Tidelift 2024](https://www.theregister.com/2025/02/16/open_source_maintainers_state_of_open/); [DEV/Tidelift](https://dev.to/tidelift/60-of-maintainers-are-still-not-paid-for-their-work-35jo). Solo el 3% recibe ingresos de fundaciones (misma fuente).
- Puntuación: Dolor 4 · Tamaño 3 · DaP 1 · Hueco 3 · Facilidad 3 · Acceso 4 — Idioma: EN — Evidencia: Fuerte, pero datos de 2024 **[ANTIGUO para el criterio pedido]**.

**D9. Fricción de herramientas lentas o inestables y procesos ineficientes (DevEx)**
- Evidencia: la encuesta JetBrains 2025 tuvo 24.534 desarrolladores y su eje es la productividad — [JetBrains](https://blog.jetbrains.com/research/2025/10/state-of-developer-ecosystem-2025/). Entre managers técnicos descontentos, el 41% cita procesos ineficientes y el 14% falta de presupuesto para herramientas — [JetBrains DevEx](https://lp.jetbrains.com/devex-productivity-report-full-2025-dataviz/). Las herramientas lentas producen "long feedback loops, high cognitive load" — [JetBrains Research](https://blog.jetbrains.com/research/2025/06/hidden-truths-about-developer-experience-three-key-insights-from-our-research/).
- Puntuación: Dolor 3 · Tamaño 5 · DaP 2 · Hueco 2 · Facilidad 2 · Acceso 3 — Idioma: EN — Evidencia: Fuerte (pero es un comprador B2B, no individual).

**D10. Gasto acumulado en suscripciones SaaS de fundadores solos**
- Evidencia: "I replaced 5 SaaS subscriptions with one tool I built as a solo dev" — [Indie Hackers](https://www.indiehackers.com/post/i-replaced-5-saas-subscriptions-with-one-tool-i-built-as-a-solo-dev-Vi8z2ExHTQ9bgENqtSCx). "The 'best tools for small business' lists are lying to solopreneurs" — [Indie Hackers](https://www.indiehackers.com/post/the-best-tools-for-small-business-lists-are-lying-to-solopreneurs-x9lhFWUYmxKoIDjuJhjX).
- Puntuación: Dolor 2 · Tamaño 4 · DaP 2 · Hueco 2 · Facilidad 4 · Acceso 4 — Idioma: EN — Evidencia: Débil.

### Inferences
- D3, D4, D6 y D7 forman un solo producto posible: un "guardián de gasto de IA para proyectos chicos", con proxy o gateway, tope duro por clave, función o cliente, alerta de anomalías y margen por cliente. Ahorra dinero medible, que es lo que más facilita la disposición a pagar. Los compradores son devs indie, alcanzables en IH, HN, X y r/SideProject. Es construible por una persona, pero la competencia LLM-ops crece y conviene un ángulo nicho (por ejemplo, "kill-switch" para indie o "margen por cliente").
- Contraevidencia sobre disposición a pagar de los devs: en un Ask HN de may-2025 ("Do people actually pay for small web tools?"), un comentario dice que el público técnico resuelve sus necesidades con scripts propios, y otro prefiere una licencia de pago único a una suscripción — [HN](https://hn.nuxt.dev/item/44019193). Un post de IH dice "if LLMs can make that simple tool, make don't buy" — [Indie Hackers](https://www.indiehackers.com/post/if-llms-can-make-that-simple-tool-make-dont-buy-5288ed29b9). Implicación: a los devs solo se les vende si el producto ahorra dinero o riesgo concreto (D3–D7), no por conveniencia.

### Gaps
- No pude revisar los issues de GitHub con más reacciones (falló el conector de GitHub y se agotó el cupo de búsquedas).
- Faltó evidencia sobre monitoreo y uptime de side projects, documentación desactualizada e i18n en SaaS pequeños (costo de Crowdin/Lokalise).
- Falta lo que para un fundador hispano puede ser clave: **vender SaaS desde países de LATAM donde Stripe no opera** (merchant of record, Lemon Squeezy, Paddle). Queda como hipótesis sin evidencia en esta ronda.
- No obtuve el ranking completo de frustraciones de JetBrains 2025 a nivel desarrollador.

---

## 4. Docentes, tutores particulares, estudiantes e investigadores: corrección, planificación, alumnos particulares y cobros, preparación de exámenes, escritura académica y citas, gestión de literatura

### Takeaway
Para los docentes, la **corrección** es el dolor más medido (unas 10 h/semana; un tercio pensó dejar la docencia por esa carga), pero el docente individual paga poco y la planificación con IA ya está saturada. Para los **tutores independientes**, el dolor monetizable son las **comisiones de los marketplaces (18–33%, y 100% de la primera clase en Preply)** y la necesidad de tener sistema propio. En lo académico, las **citas inventadas por IA se multiplicaron por más de 12 entre 2023 y 2025**, lo que crea demanda de verificación de referencias.

### Cited Findings

**E1. La corrección consume unas 10 horas semanales**
- Evidencia: 9,9 horas por semana en promedio. Un tercio de los docentes de EE. UU. consideró dejar la profesión en los últimos 12 meses por la carga de corrección, y el 75% estaría abierto a una herramienta de IA si la reduce a la mitad (encuesta Learnosity, n=258, ene-2025; **Learnosity vende software de corrección**) — [Business Wire](https://www.businesswire.com/news/home/20250326730498/en/A-Third-of-US-Teachers-Considered-Leaving-Education-Due-to-Grading-Workload-Says-New-Research-by-Learnosity).
- Soluciones actuales y por qué fallan: correctores con IA y funciones de los LMS. La compra suele decidirla la escuela, no el docente (inferencia).
- Puntuación: Dolor 5 · Tamaño 5 · DaP 2 · Hueco 2 · Facilidad 3 · Acceso 4 — Idioma: ambos — Evidencia: Fuerte (con sesgo del vendedor).

**E2. Feedback de calidad en respuestas abiertas: la IA solo sirve para corrección "de bajo nivel"**
- Evidencia: los chatbots sirven para corrección "low-level", como opción múltiple, y son "less effective when nuance is required" — [The 74](https://www.the74million.org/article/survey-60-of-teachers-used-ai-this-year-and-saved-up-to-6-hours-of-work-a-week/).
- Puntuación: Dolor 4 · Tamaño 5 · DaP 3 · Hueco 3 · Facilidad 3 · Acceso 4 — Idioma: ambos — Evidencia: Media.

**E3. Planificación de clases y creación de materiales**
- Evidencia: los docentes que usan IA cada semana estiman ahorrar 5,9 horas por semana (encuesta Gallup/Walton, 2.232 docentes, autorreportado). El 60% usó IA ese año — [Walton Family Foundation](https://nextgeninsights.waltonfamilyfoundation.org/resources/how-ai-gives-teachers-time-back/); [Fortune](https://fortune.com/2025/06/25/teachers-ai-tools-grading-lessons-say-it-saves-them-6-hours-a-week/).
- Soluciones actuales y por qué fallan: muchas herramientas de IA para docentes. **Saturado.**
- Puntuación: Dolor 3 · Tamaño 5 · DaP 2 · Hueco 1 · Facilidad 4 · Acceso 4 — Idioma: ambos — Evidencia: Fuerte.

**E4. Usar IA sin una política escolar clara (privacidad de datos de alumnos)**
- Evidencia: solo el 19% de los docentes trabaja en escuelas con política de IA — [Fortune](https://fortune.com/2025/06/25/teachers-ai-tools-grading-lessons-say-it-saves-them-6-hours-a-week/).
- Puntuación: Dolor 2 · Tamaño 4 · DaP 1 · Hueco 3 · Facilidad 3 · Acceso 3 — Idioma: ambos — Evidencia: Fuerte (el dato), Débil (como oportunidad).

**E5. Comisiones altas de los marketplaces de tutoría**
- Quién: tutores de idiomas y de materias en Preply, italki y similares, con muchos profesores de español (inferencia).
- Evidencia: Preply cobra entre 33% y 18% según volumen, y el 100% de la primera clase con cada alumno — [Pensight, competidor](https://pensight.com/post/how-much-does-preply-actually-cost-tutors-2026-commission-breakdown). italki pasó de un 15% fijo a una tabla escalonada, con cerca de 21% por clase suelta (vigente al 16-feb-2025) — [SupaTutor, competidor](https://supatutor.in/italki-commission-increase-explained/); [Pensight](https://pensight.com/post/italki-commission-teachers).
- Puntuación: Dolor 4 · Tamaño 4 · DaP 3 · Hueco 3 · Facilidad 4 · Acceso 5 — Idioma: ambos — Evidencia: Media (fuentes competidoras; verificar con los términos oficiales).

**E6. Dependencia de la plataforma: llevar alumnos propios a un sistema propio y vender paquetes o cursos**
- Evidencia: cualquier plataforma "can change its commission at any time". italki restringe enseñar fuera de la plataforma, y vender cursos allí "no es posible" — [Pensight](https://pensight.com/post/italki-commission-teachers). Preply retiene tutores con pagos instantáneos — [Sacra](https://sacra.com/research/preply).
- Soluciones actuales y por qué fallan: Calendly + PayPal + WhatsApp, o suites como TutorBird. Faltan opciones simples en español con cobro internacional integrado (inferencia).
- Puntuación: Dolor 4 · Tamaño 4 · DaP 3 · Hueco 3 · Facilidad 4 · Acceso 5 — Idioma: ambos — Evidencia: Media.

**E7. Ausencias (no-shows) y cobro anticipado en clases particulares, también para coaches**
- Evidencia: Tutors.com promueve depósitos y recordatorios automáticos y reporta una caída del 89% en ausencias (dato del vendedor) — [Tutors.com](https://tutors.com/for-business). Hay guías de recordatorios contra ausencias — [Doodle](https://doodle.com/en/reduce-no-shows-reminder-strategies-that-work-for-tutors/), y Koalendar cobra antes de cada clase — [Koalendar](https://koalendar.com/scheduling-software-for/tutors). TutorBird apunta a tutores solos con precio plano, mientras que TutorCruncher apunta a agencias — [Guideflow](https://www.guideflow.com/et-ee/blog/tutoring-software).
- Soluciones actuales y por qué fallan: muchas opciones en inglés. **Hueco bajo en EN, medio en ES.**
- Puntuación: Dolor 3 · Tamaño 5 · DaP 3 · Hueco 2 · Facilidad 5 · Acceso 4 — Idioma: ambos — Evidencia: Media (vendedores).

**E8. Citas y referencias inventadas por IA en trabajos de estudiantes y autores**
- Evidencia: en un análisis de 2,5 millones de artículos, la proporción con al menos una referencia fabricada se multiplicó por más de 12 entre 2023 y 2025 — [GovTech](https://www.govtech.com/education/higher-ed/ai-hallucinated-citations-are-changing-academic-research). En un estudio multimodelo citado de segunda mano, solo el 26,5% de las referencias generadas era totalmente correcto — [Enago](https://www.enago.com/academy/ai-hallucinations-research-citations/).
- Puntuación: Dolor 4 · Tamaño 5 · DaP 3 · Hueco 3 · Facilidad 4 · Acceso 4 — Idioma: ambos — Evidencia: Fuerte (el dato de 12x).

**E9. Verificar referencias para revisores, docentes y editores (DOI, existencia, correspondencia con la cita)**
- Evidencia: Enago recomienda tratar las referencias de IA como pistas y verificar DOI, editorial y texto completo — [Enago](https://www.enago.com/academy/ai-hallucinations-research-citations/). Elsevier permite asistencia de IA pero insiste en que el autor verifique cada cita — [Elsevier](https://www.elsevier.com/de-de/academic-and-government/ai-in-research-and-higher-education/why-trusted-content-matters-in-ai-research).
- Puntuación: Dolor 4 · Tamaño 4 · DaP 3 · Hueco 3 · Facilidad 4 · Acceso 4 — Idioma: ambos — Evidencia: Media.

**E10. Revisión de literatura con IA en la que los investigadores no confían**
- Evidencia: los participantes "don't trust AI to accurately retrieve or summarize related work due to frequent hallucinations" — [arXiv 2512.11661](https://arxiv.org/html/2512.11661v1). Entrevistas a investigadores sobre IA y confianza — [Silverchair](https://www.silverchair.com/news/five-things-researcher-interviews-taught-us-about-ai-and-trust/).
- Soluciones actuales y por qué fallan: Elicit, Consensus, SciSpace (conocimiento previo). Fallan en confianza y verificabilidad.
- Puntuación: Dolor 4 · Tamaño 4 · DaP 3 · Hueco 2 · Facilidad 3 · Acceso 4 — Idioma: EN — Evidencia: Media.

**E11. Errores al reformatear referencias al estilo de cada revista o norma (APA, Vancouver)**
- Evidencia: un artículo de los resultados (atribución probable: THE Campus) señala que incluso reformatear una referencia al estilo de una revista puede introducir errores, y recomienda Zotero, Mendeley o EndNote — [THE Campus](https://www.timeshighereducation.com/campus/safeguards-against-genai-hallucination-literature-reviews).
- Puntuación: Dolor 3 · Tamaño 5 · DaP 2 · Hueco 2 · Facilidad 4 · Acceso 4 — Idioma: ambos — Evidencia: Débil.

**E12. Saber qué permite cada revista o universidad sobre el uso de IA y cómo declararlo**
- Evidencia: JAMA actualizó su guía en 2026 y desaconseja usar IA para generar o formatear referencias, mientras que Elsevier la permite con verificación (según el resumen del buscador) — [Elsevier](https://www.elsevier.com/de-de/academic-and-government/ai-in-research-and-higher-education/why-trusted-content-matters-in-ai-research); [Enago](https://www.enago.com/academy/ai-hallucinations-research-citations/).
- Puntuación: Dolor 3 · Tamaño 3 · DaP 2 · Hueco 3 · Facilidad 4 · Acceso 3 — Idioma: ambos — Evidencia: Débil.

### Inferences
- **Tutores (E5–E7):** el dolor por comisión es concreto y medible. Un tutor con 20 clases semanales de 20 USD que paga 25% pierde unos 100 USD por semana (cálculo ilustrativo). Pagaría con gusto 15–30 USD al mes por un sistema propio de reservas, paquetes, prepago y recordatorios. Es fácil de construir y de alcanzar (grupos de tutores, Facebook, foros de italki y Preply). El riesgo es que es una categoría con oferta en inglés; el hueco está en español y en el cobro internacional (inferencia).
- **Académico (E8–E9):** el dato de 12x hace creíble un "verificador de referencias" (sube el PDF o el .bib → valida DOI y metadatos en Crossref/OpenAlex → marca referencias inexistentes o que no coinciden). Compradores: estudiantes de posgrado, docentes que corrigen tesis y revistas pequeñas, incluidas las latinoamericanas en español y portugués. Es construible en semanas con APIs abiertas (inferencia; no verifiqué la competencia directa).

### Gaps
- No obtuve evidencia sobre preparación de exámenes, flashcards ni dolores de estudiantes de grado.
- No pude leer r/Teachers, r/GradSchool ni r/PhD.
- No verifiqué competidores directos de verificación de citas.
- Faltan datos de docentes hispanohablantes (horas de corrección en LATAM y España).

---

## 5. Coaches, consultores y terapeutas en práctica privada: agenda, cobros, notas de clientes, empaquetar y vender servicios

### Takeaway
La única evidencia sólida de esta ronda es de **terapeutas en EE. UU.**: SimplePractice subió el plan inicial de 29 a 49 USD al mes (+69%) y empaquetó funciones (telesalud, seguros) que un profesional que cobra directo, sin seguros, no usa, lo que empuja a buscar alternativas más baratas. No conseguí evidencia directa sobre coaches o consultores.

### Cited Findings

**T1. Suba de precio del software clínico (EHR) para profesionales que trabajan solos**
- Evidencia: el plan Starter pasó de 29 a 49 USD al mes (+69%) y Essential de 69 a 79 USD en 2025 — [Micro-SaaS Corner](https://mihais7.substack.com/p/simplepractice-just-raised-its-prices); [PricingSaaS](https://pricingsaas.com/companies/simplepractice/diffs/2025Q1). Un reseñador escribió que el aumento quedó "outside of my budget for a one-person practice" — [Capterra](https://www.capterra.com/p/130710/SimplePractice/reviews/?page=2).
- Soluciones actuales y por qué fallan: alternativas como Carepatron (39 USD al mes con notas IA) — [Carepatron, competidor](https://www.carepatron.com/comparison/simplepractice-pricing) — y Upheal (1 USD por sesión) — [Upheal, competidor](https://www.upheal.io/blog/best-simplepractice-alternatives). **Regulación:** en EE. UU. implica HIPAA y BAA, una carga de cumplimiento relevante.
- Puntuación: Dolor 4 · Tamaño 3 · DaP 4 · Hueco 3 · Facilidad 3 · Acceso 4 — Idioma: EN — Evidencia: Media (varias fuentes son competidoras).

**T2. Pagar por funciones irrelevantes: hace falta software simple para quien cobra directo, sin seguros**
- Evidencia: la reestructuración "bundled telehealth and insurance billing that self-pay therapists have never touched" — [Micro-SaaS Corner](https://mihais7.substack.com/p/simplepractice-just-raised-its-prices).
- Inferencia de mercado: en LATAM y España casi todos los psicólogos, nutricionistas, coaches y consultores cobran directo. Un gestor simple en español (agenda, cobro, notas cifradas, recordatorios por WhatsApp) cubriría ese perfil.
- Puntuación: Dolor 3 · Tamaño 4 · DaP 4 · Hueco 3 · Facilidad 3 · Acceso 4 — Idioma: ES (hueco) — Evidencia: Débil-Media. Hay protección de datos de salud (más liviana que HIPAA, pero existe).

**T3. Notas de sesión que consumen tiempo (documentación clínica)**
- Evidencia: las alternativas compiten con "AI session notes" incluidas: Upheal a 1 USD por sesión y Carepatron a 39 USD al mes — [Upheal](https://www.upheal.io/blog/best-simplepractice-alternatives); [Carepatron](https://www.carepatron.com/comparison/simplepractice-pricing).
- Puntuación: Dolor 4 · Tamaño 3 · DaP 4 · Hueco 2 · Facilidad 3 · Acceso 3 — Idioma: EN — Evidencia: Débil (es señal de oferta). Datos clínicos sensibles: mucha carga regulatoria.

### Inferences
- E7 (ausencias y cobro anticipado) aplica tal cual a coaches y consultores, aunque es inferencia, no evidencia directa.
- Para un fundador solo es más seguro el segmento sin datos clínicos (coaches, consultores, nutricionistas) que el de terapeutas, por la carga regulatoria.

### Gaps
- No obtuve evidencia sobre coaches y consultores (empaquetar servicios, propuestas, captación, la ICF Global Coaching Study) porque se agotó el cupo de búsquedas.
- No pude leer r/coaching ni r/therapists.
- Tampoco hay datos de precios del software de consultorio en LATAM.

---

## 6. ¿Qué dolores tienen disposición a pagar clara y hueco (herramientas solo en inglés, caras o complejas)? Tabla resumen y Top 10

### Takeaway
La disposición a pagar es más clara donde el problema **cuesta dinero directo y medible**: pagos tardíos, comisiones de plataformas, facturas sorpresa de IA, brand deals mal cobrados, precios de software clínico. El hueco más claro para un fundador hispanohablante está en **el back-office financiero de freelancers, creadores y tutores de habla hispana que cobran en USD o EUR**, donde la oferta es casi toda en inglés y no contempla el cumplimiento local.

### Cited Findings
- Los devs técnicos tienden a construir sus propias herramientas simples y prefieren pagos únicos — [HN](https://hn.nuxt.dev/item/44019193); [Indie Hackers](https://www.indiehackers.com/post/if-llms-can-make-that-simple-tool-make-dont-buy-5288ed29b9). Señal de baja disposición a pagar por conveniencia en este segmento.
- La AEAT ofrece una app de facturación gratuita, lo que reduce la disposición a pagar en el nicho Verifactu — [Cronista España](https://www.cronista.com/espana/economia-finanzas/buenas-noticias-la-agencia-tributaria-lanza-una-aplicacion-gratuita-de-facturacion-para-todos-estos-trabajadores).
- Hay al menos seis lanzamientos de nicho para gestionar patrocinios de creadores en Product Hunt (ver C2) y un tracker pago de 19 € — [Payhip](https://payhip.com/b/nokrM). Señal de demanda con disposición a pagar baja a media; no encontré oferta en español.
- Los terapeutas buscan alternativas tras la suba de precios de SimplePractice — [Capterra](https://www.capterra.com/p/130710/SimplePractice/reviews/?page=2).
- El 75% de los docentes estaría abierto a una herramienta de IA que reduzca la corrección a la mitad — [Business Wire/Learnosity](https://www.businesswire.com/news/home/20250326730498/en/A-Third-of-US-Teachers-Considered-Leaving-Education-Due-to-Grading-Workload-Says-New-Research-by-Learnosity). Apertura no es lo mismo que pagar de su bolsillo.

### Gaps
- Sin Reddit ni páginas completas, la disposición a pagar se infiere de señales indirectas: productos de pago existentes, montos perdidos, encuestas de apertura. No hay datos de conversión ni de precio aceptado por segmento.
- Faltan por cubrir en una segunda ronda: newsletters, moderación de comunidad, estudiantes, coaches y consultores, i18n y documentación, issues de GitHub, Stripe en LATAM.

### Inferences

#### Tabla resumen (puntuaciones propias; Total sobre 30)
| ID | Problema | Dolor | Tamaño | DaP | Hueco | Facilidad | Acceso | Total | Idioma |
|---|---|---|---|---|---|---|---|---|---|
| F8 | Pagos tardíos y cobranza | 5 | 5 | 4 | 3* | 4 | 4 | 25 | ambos (*hueco ES) |
| D4 | Sin topes duros de gasto IA/cloud | 5 | 4 | 4 | 3 | 4 | 5 | 25 | EN |
| D3 | Facturas IA sin desglose ni alertas | 4 | 4 | 4 | 3 | 4 | 5 | 24 | EN |
| F2 | Conciliación de cobros del exterior (AR) | 4 | 4 | 3 | 4 | 3 | 5 | 23 | ES |
| F10 | Scope creep no facturado | 4 | 5 | 3 | 3 | 4 | 4 | 23 | ambos |
| D7 | Margen por cliente desconocido (SaaS IA) | 4 | 3 | 4 | 3 | 4 | 5 | 23 | EN |
| E5 | Comisiones de marketplaces de tutoría | 4 | 4 | 3 | 3 | 4 | 5 | 23 | ambos |
| E6 | Sistema propio para tutores (salir de plataformas) | 4 | 4 | 3 | 3 | 4 | 5 | 23 | ambos |
| E8 | Citas fabricadas por IA | 4 | 5 | 3 | 3 | 4 | 4 | 23 | ambos |
| F9 | Flujo de caja impredecible | 4 | 4 | 3 | 3 | 4 | 4 | 22 | ambos |
| C1 | Marcas pagan tarde a creadores | 4 | 4 | 3 | 3 | 4 | 4 | 22 | ambos |
| C2 | Brand deals en planillas | 3 | 4 | 3 | 3 | 5 | 4 | 22 | EN (hueco ES) |
| C3 | Precios mal fijados en brand deals | 4 | 4 | 3 | 3 | 4 | 4 | 22 | ambos |
| C11 | Reclamos de Content ID | 4 | 5 | 3 | 3 | 3 | 4 | 22 | ambos |
| C12 | Licencias musicales sin registro | 3 | 4 | 3 | 4 | 4 | 4 | 22 | ambos |
| D5 | Facturas cloud sorpresa en side projects | 4 | 4 | 3 | 3 | 3 | 5 | 22 | EN |
| D6 | Claves API comprometidas | 5 | 3 | 4 | 3 | 3 | 4 | 22 | EN |
| E2 | Feedback a respuestas abiertas | 4 | 5 | 3 | 3 | 3 | 4 | 22 | ambos |
| E7 | Ausencias y cobro anticipado (tutores/coaches) | 3 | 5 | 3 | 2 | 5 | 4 | 22 | ambos |
| E9 | Verificación de referencias (revisores) | 4 | 4 | 3 | 3 | 4 | 4 | 22 | ambos |
| F1 | Comisiones al cobrar USD desde LATAM | 4 | 5 | 2 | 2 | 3 | 5 | 21 | ES |
| F4 | Factura E de exportación (AR) | 3 | 4 | 3 | 3 | 3 | 5 | 21 | ES |
| F12 | Feedback disperso (WhatsApp/email) | 3 | 4 | 3 | 4 | 3 | 4 | 21 | ambos |
| C4 | Contratos de patrocinio | 3 | 4 | 3 | 3 | 4 | 4 | 21 | ambos |
| C6 | Finanzas multifuente y multimoneda del creador | 4 | 4 | 3 | 3 | 3 | 4 | 21 | ambos |
| C9 | Reportes a sponsors / media kit | 3 | 4 | 3 | 3 | 4 | 4 | 21 | ambos |
| D1 | Código IA "casi correcto" | 4 | 5 | 3 | 2 | 2 | 5 | 21 | EN |
| D2 | Depurar código IA | 4 | 5 | 3 | 2 | 2 | 5 | 21 | EN |
| E1 | Carga de corrección | 5 | 5 | 2 | 2 | 3 | 4 | 21 | ambos |
| T1 | Suba de precio de EHR | 4 | 3 | 4 | 3 | 3 | 4 | 21 | EN |
| T2 | Software simple sin seguros en ES | 3 | 4 | 4 | 3 | 3 | 4 | 21 | ES |
| F3 | Cobros en stablecoins | 3 | 3 | 3 | 4 | 3 | 4 | 20 | ES |
| F11 | Horas no facturadas | 3 | 5 | 3 | 1 | 4 | 4 | 20 | ambos |
| F13 | Rondas de revisión de diseño | 3 | 4 | 3 | 2 | 4 | 4 | 20 | EN |
| F15 | Residencia fiscal de nómadas | 3 | 3 | 3 | 3 | 4 | 4 | 20 | EN/ES |
| C5 | Ingresos episódicos | 4 | 4 | 3 | 2 | 3 | 4 | 20 | ambos |
| C13 | RPM bajo en LATAM | 4 | 4 | 2 | 3 | 2 | 5 | 20 | ES |
| C16 | Monetizar un podcast | 4 | 4 | 3 | 2 | 3 | 4 | 20 | EN |
| E10 | Revisión de literatura con IA | 4 | 4 | 3 | 2 | 3 | 4 | 20 | EN |
| E11 | Formateo de referencias | 3 | 5 | 2 | 2 | 4 | 4 | 20 | ambos |
| F5 | CFDI a extranjeros (MX) | 3 | 3 | 3 | 3 | 3 | 4 | 19 | ES |
| F14 | Herramientas fragmentadas para freelancers | 3 | 5 | 3 | 2 | 2 | 4 | 19 | ambos |
| C7 | Volatilidad del algoritmo | 4 | 5 | 2 | 2 | 2 | 4 | 19 | ambos |
| C8 | Analítica multiplataforma | 3 | 5 | 2 | 2 | 3 | 4 | 19 | ambos |
| C10 | Encaje marca-audiencia | 3 | 4 | 2 | 3 | 3 | 4 | 19 | ambos |
| C14 | Localización y doblaje | 3 | 4 | 3 | 2 | 3 | 4 | 19 | ambos |
| C17 | Tiempo y burnout de podcasters | 4 | 4 | 3 | 1 | 3 | 4 | 19 | EN |
| E3 | Planificación de clases | 3 | 5 | 2 | 1 | 4 | 4 | 19 | ambos |
| T3 | Notas de sesión | 4 | 3 | 4 | 2 | 3 | 3 | 19 | EN |
| F6 | Errores CFDI RESICO | 3 | 4 | 2 | 2 | 3 | 4 | 18 | ES |
| F7 | Verifactu | 3 | 5 | 3 | 1 | 2 | 4 | 18 | ES |
| C15 | Crecimiento de podcasts | 4 | 4 | 2 | 2 | 2 | 4 | 18 | EN |
| C18 | Costo del stack de podcast | 3 | 4 | 2 | 2 | 3 | 4 | 18 | EN |
| C19 | Carga de edición en video-podcast | 3 | 3 | 3 | 2 | 3 | 4 | 18 | EN |
| C20 | Clips de VODs largos | 3 | 4 | 3 | 1 | 3 | 4 | 18 | ambos |
| D8 | Mantenedores OSS sin pago | 4 | 3 | 1 | 3 | 3 | 4 | 18 | EN |
| D10 | Gasto acumulado en suscripciones SaaS | 2 | 4 | 2 | 2 | 4 | 4 | 18 | EN |
| E12 | Políticas de IA por revista | 3 | 3 | 2 | 3 | 4 | 3 | 18 | ambos |
| D9 | Fricción DevEx | 3 | 5 | 2 | 2 | 2 | 3 | 17 | EN |
| E4 | IA sin política escolar | 2 | 4 | 1 | 3 | 3 | 3 | 16 | ambos |
| F16 | Cobro por intermediario local | 2 | 2 | 2 | 3 | 3 | 3 | 15 | ES |

Son 61 problemas en total. Categorías saturadas o a evitar: clips con IA (C20), edición de podcast (C17), planificación docente con IA (E3), time tracking (F11), Verifactu (F7), analítica multiplataforma genérica (C8).

#### Top 10 (ajustado al perfil del fundador: hispanohablante, solo con IA, poco capital, mucho tiempo)
1. **Cobranza de facturas para freelancers hispanohablantes (F8 + F9 + F10)**: recordatorios escalonados en ES/EN, intereses de mora, cambios aprobados y previsión de caja. Es el dolor mejor medido (85% cobra tarde), con disposición a pagar probada en inglés y poca oferta enfocada en español.
2. **Guardián de gasto de IA para proyectos chicos (D3 + D4 + D6 + D7)**: tope duro por clave, función o cliente, alertas de anomalías y margen por cliente. Ahorra dinero medible, los compradores están en IH/HN y un dev solo puede construir el MVP rápido.
3. **Back-office del freelancer argentino que cobra en USD (F2 + F4 + F3 + F1 como simulador)**: conciliación de cobros (Payoneer, Wise, Deel, cripto) con Factura E y registros para ARCA. Es un hueco solo en español, con un mercado en crecimiento (+25% de contrataciones en 2025) y comunidad alcanzable (r/devsarg). El riesgo es que la normativa cambia.
4. **CRM de brand deals en español y multimoneda (C2 + C1 + C3 + C9)**: pipeline, entregables, cobro, tarifas de referencia y reporte post-campaña. Hay al menos seis lanzamientos en inglés (demanda validada) y nada en español para creadores de LATAM y España.
5. **Kit de independencia para tutores (E5 + E6 + E7)**: página de reservas con paquetes, prepago internacional y recordatorios para dejar Preply o italki. La comisión del 18–33% es un dolor en dólares, el MVP es sencillo y los tutores de español son un nicho natural.
6. **Verificador de referencias académicas (E8 + E9 + E11)**: valida DOI y metadatos y marca citas inventadas o que no coinciden, con soporte APA 7 en español. El dato de 12x da urgencia, se construye con APIs abiertas y sirve a estudiantes, docentes y revistas pequeñas.
7. **Aprobaciones y pedidos de cambio por WhatsApp para freelancers creativos (F12 + F10 + F13)**: el cliente aprueba versiones y cambios cotizados desde un enlace o WhatsApp. En LATAM el feedback vive en WhatsApp y las herramientas de proofing obligan a abrir otra cuenta.
8. **Archivo de licencias musicales con disputa asistida de Content ID (C12 + C11)**: hay 2.500 millones de reclamos al año, menos del 1% se disputa y quien disputa suele ganar. Hay fricción monetizable y ninguna herramienta transversal a todas las bibliotecas.
9. **Gestor de consulta simple, sin seguros, en español para psicólogos, nutricionistas, coaches y consultores (T2 + E7)**: agenda, cobro anticipado, recordatorios por WhatsApp y notas cifradas. La suba de SimplePractice muestra disposición a pagar por algo más simple y barato. Empezar por coaches y nutricionistas reduce la carga regulatoria.
10. **Rastreador de residencia fiscal y días por país con archivo de pruebas, para nómadas (F15)**: el error es caro, las reglas difieren por país, el MVP es fácil (calendario + reglas + subida de comprobantes) y la audiencia está muy concentrada online. Debe calcular y documentar, nunca asesorar.

Mención honorable: E2 (feedback a respuestas abiertas con matices). El dolor es alto, pero el docente individual paga poco y la compra suele decidirla la escuela.
