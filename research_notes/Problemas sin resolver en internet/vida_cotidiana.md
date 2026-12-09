# Problemas cotidianos de personas y familias que se pueden resolver con software, automatización o un servicio online

> **Nota de método (leer primero).** Investigación hecha en dic-2026 con ~36 búsquedas web (EN y ES). **Limitaciones importantes:** (1) se agotó el presupuesto de búsquedas del turno antes de cubrir mascotas, bodas, viajes, idiomas, mudanzas, compañeros de piso y salud mental; (2) el acceso directo a páginas (WebFetch) quedó bloqueado por la red de la sesión (aarp.org, que.es, apps.apple.com, milenio.com, iprofesional.com y valenciaplaza.com fallaron), así que **casi toda la evidencia viene de los resúmenes de los resultados de búsqueda, no de lectura completa de cada fuente**; (3) no se pudo leer Reddit, Google Trends ni reseñas de tiendas de apps en forma directa. Por eso, varias cifras están marcadas como "según resumen" o "solo título". Las fechas anteriores a 2025 se marcan **[ANTIGUO]**.
>
> **Escala de puntajes (juicio propio, 1–5):** D = Dolor · T = Tamaño (cuánta gente/frecuencia) · DaP = Disposición a pagar (estricta) · H = Hueco en el mercado (5 = no existe buena solución) · F = Facilidad de construir (5 = 1 persona + IA en semanas) · A = Acceso a clientes. Total sobre 30. Idioma de mercado: EN, ES o ambos.

## 1. Burocracia y administración personal (trámites, impuestos, bajas de servicios, garantías)

### Takeaway
Donde hay un cuello de botella del Estado con plazo y dinero en juego, la gente ya paga (incluso a revendedores ilegales: 99 € por una cita del SEPE); en cambio, en suscripciones, devoluciones y garantías el dolor es real pero difuso y la disposición a pagar es baja. La renta española está bien servida (gestorías desde ~50 €, TaxDown); los casos complejos (rentas del extranjero, ganancias patrimoniales) y la devolución del SAT mexicano muestran más hueco.

### Cited Findings

**B01 · Citas del SEPE (paro) que se revenden (España)**
- Descripción: desempleados que no consiguen cita para tramitar o mantener su prestación y terminan pagando a revendedores.
- Quién: desempleados en España, sobre todo con poca alfabetización digital o migrantes.
- Evidencia: titular "Para no perder su prestación, cada vez desempleados recurren a venta ilegal de citas del SEPE: les sale 99 euros" — [Genbeta](https://www.genbeta.com/laboral/para-no-perder-su-prestacion-cada-vez-desempleados-recurren-a-venta-ilegal-citas-sepe-les-sale-99-euros) (solo titular; fecha no verificada).
- Soluciones actuales y fallos: web/teléfono oficiales colapsados; revendedores (ilegales). Una solución de software que "caza" citas es zona gris (juicio).
- Puntajes: D4 · T3 · DaP3 · H2 · F3 · A3 = **18** · Idioma: ES

**B02 · Citas de la DGT (exámenes, canjes, transferencias) acaparadas por bots (España)**
- Descripción: citas presenciales de Tráfico que desaparecen en segundos por acaparamiento con bots.
- Quién: conductores, migrantes que canjean licencias, compradores de autos usados.
- Evidencia: titular "El oscuro negocio de las citas online de Extranjería y la DGT: usuarios denuncian su acaparamiento por parte de mafias que usan bots" — [Genbeta](https://www.genbeta.com/seguridad/oscuro-negocio-citas-online-extranjeria-dgt-usuarios-denuncian-su-acaparamiento-parte-mafias-que-usan-bots) (solo titular; probablemente [ANTIGUO]).
- Soluciones actuales y fallos: gestorías de tráfico (cobran), revendedores. Misma advertencia de zona gris.
- Puntajes: D3 · T3 · DaP3 · H2 · F3 · A3 = **17** · Idioma: ES

**B03 · Notificaciones electrónicas oficiales que caducan sin que te enteres (DEV de la DGT)**
- Descripción: las multas llegan a un buzón electrónico; si no lo abrís en 10 días, se te da por notificado y corre el plazo.
- Quién: conductores en España (obligatorio para empresas; voluntario para particulares).
- Evidencia: "desde que la notificación llega al buzón de la DEV se dispone de 10 días naturales para leerla o rechazarla… pasado ese plazo la notificación caduca, continuando con el procedimiento sancionador" — [RACE](https://www.race.es/area-de-prensa/direccion-electronica-vial-para-recibir-las-multas-de-trafico-obligatoria-para-empresas); tras la lectura hay 20 días para pagar o alegar — [guía DEV (Ro-Des, 2026)](https://www.ro-des.com/wp-content/uploads/2026/03/todo-sobre-notificaciones-online-dgt.pdf); [sede DGT](https://sede.dgt.gob.es/gl/multas/direccion-electronica-vial/).
- Soluciones actuales y fallos: avisos por email/SMS de la DGT ([Xataka](https://www.xataka.com/basics/como-recibir-multas-notificaciones-dgt-mail-sms-vez-correo-postal)); no hay un "monitor unificado" de todos los buzones (DGT, Hacienda, Seguridad Social) para particulares (juicio, no verificado). Acceder con credenciales del usuario a portales públicos tiene riesgo técnico/legal.
- Puntajes: D3 · T4 · DaP2 · H3 · F3 · A3 = **18** · Idioma: ES

**B04 · Cita de pasaporte mexicano y gestores fraudulentos**
- Descripción: dificultad para conseguir cita y gestores que cobran por "apartar lugar".
- Quién: mexicanos en México y en el exterior.
- Evidencia: la SRE habilitó en 2025 cita por WhatsApp oficial "100% gratuito… sin necesidad de gestores" y advierte que pedir dinero para "apartar un lugar" probablemente es fraude; costos 2025: 1.730 MXN (3 años), 2.350 (6), 4.120 (10) — [Claro Sports](https://www.clarosports.com/actualidad/como-sacar-cita-para-renovar-tu-pasaporte-por-whatsapp-numero-oficial-y-costos-2025/); [El Universal 2026](https://www.eluniversal.com.mx/tendencias/pasaporte-2026-como-agendar-tu-cita-por-whatsapp-conoce-el-paso-a-paso/).
- Soluciones actuales y fallos: el canal oficial por WhatsApp parece haber reducido el problema; no se encontró evidencia de escasez grave en 2025.
- Puntajes: D2 · T4 · DaP2 · H1 · F3 · A3 = **15** · Idioma: ES (MX)

**B05 · Revisar el borrador de la Renta (IRPF) antes de confirmarlo (España)**
- Descripción: el borrador de Hacienda trae errores u omisiones y el contribuyente no sabe detectarlos.
- Quién: ~todos los asalariados en España, cada abril-junio.
- Evidencia: la propia AEAT indica que el borrador puede contener errores — [AEAT, nota de prensa campaña Renta 2025](https://sede.agenciatributaria.gob.es/static_files/Sede/Actualidad/Notas_prensa/2026/NP_Inicio_Campana_renta_2025.pdf); "aproximadamente el 70% de los borradores generan errores" (dato sin fuente original, [ANTIGUO] 2024) — [Wolters Kluwer](https://www.wolterskluwer.com/es-es/expert-insights/errores-declaracion-renta); errores típicos: datos familiares, compensaciones pendientes, datos erróneos de terceros — [Consejo General de Gestores Administrativos](https://www.consejogestores.org/noticias/que-errores-comunes-se-esconden-en-el-borrador-de-la-renta/).
- Disposición a pagar: gestorías desde 50 € (renta simple) y 70 € (varios pagadores/alquiler) — [Veritas Gestión](https://veritasgestion.com/gestoria/declaracion-renta-hacienda/); TaxDown ofrece plan PRO gratis el primer año (según resumen) — [TaxDown](https://taxdown.es/pl/test-modulo-bruno).
- Soluciones actuales y fallos: mercado ya servido por gestorías, bancos y TaxDown (juicio: saturado).
- Puntajes: D3 · T5 · DaP4 · H1 · F3 · A3 = **19** · Idioma: ES

**B06 · Declarar rentas del extranjero (migrantes, teletrabajadores, retornados) en España**
- Descripción: ingresos, cuentas o inmuebles en el país de origen o pagos de clientes extranjeros que no aparecen en el borrador y la persona no sabe cómo declararlos.
- Quién: latinoamericanos residentes en España con bienes/ingresos en origen; nómadas digitales; trabajadores remotos para empresas extranjeras.
- Evidencia: el Consejo de Gestores alerta de "la omisión de rentas del extranjero" que no siempre se incorporan solas al borrador — [Consejo de Gestores](https://www.consejogestores.org/noticias/que-errores-comunes-se-esconden-en-el-borrador-de-la-renta/).
- Soluciones actuales y fallos: gestorías generalistas; poca especialización en casos transfronterizos LatAm–España (juicio, no verificado).
- Puntajes: D4 · T3 · DaP4 · H3 · F3 · A4 = **21** · Idioma: ES

**B07 · Ganancias patrimoniales mal calculadas al vender o donar bienes (España)**
- Descripción: al vender un inmueble se declara solo el precio de escritura y se omiten gastos e impuestos de compra; errores con donaciones.
- Quién: personas que venden o heredan/donan vivienda (evento poco frecuente pero de mucho dinero).
- Evidencia: "el contribuyente suele declarar únicamente el precio de compra que consta en la escritura" y omite notaría, registro, gestoría; Hacienda no admite compensar pérdidas de bienes donados — [Consejo de Gestores](https://www.consejogestores.org/noticias/que-errores-comunes-se-esconden-en-el-borrador-de-la-renta/); [Sage](https://www.sage.com/es-es/blog/10-razones-para-consultar-con-tu-asesor-antes-de-confirmar-el-borrador-de-la-renta/).
- Soluciones actuales y fallos: asesores fiscales; calculadoras sueltas.
- Puntajes: D3 · T3 · DaP4 · H3 · F3 · A3 = **19** · Idioma: ES

**B08 · Devoluciones del SAT rechazadas o retrasadas (México, personas físicas)**
- Descripción: el saldo a favor de la Declaración Anual no llega o se rechaza por errores de CLABE, CFDI o diferencias de ingresos.
- Quién: asalariados y personas físicas en México.
- Evidencia: titular "Declaraciones anuales caen 13.6% en 2026 y más de 3.3 millones de contribuyentes siguen sin devolución del SAT" — [Milenio](https://amp.milenio.com/negocios/declaraciones-anuales-caen-13-6-2026) (solo titular); causas: errores en CLABE, CFDI con errores de RFC/conceptos/montos, diferencias entre ingresos y retenciones — [El Imparcial (mar-2026)](https://www.elimparcial.com/dinero/2026/03/14/miles-esperan-saldo-a-favor-en-abril-pero-el-sat-puede-detener-el-deposito-si-detecta-errores-en-facturas-deducciones-o-datos-bancarios/); [Excélsior](https://www.excelsior.com.mx/finanzas/sat-que-hacer-si-rechazan-devolucion-impuestos-puedes-reclamarla); el SAT puede pedir información adicional que alarga el proceso — [Expansión](https://expansion.mx/finanzas-personales/2026/03/13/por-que-sat-podria-retrasar-devoluciones-declaracion-anual).
- Soluciones actuales y fallos: portal del SAT, contadores (tarifas no encontradas), complementarias que la persona no sabe hacer.
- Puntajes: D4 · T4 · DaP3 · H3 · F3 · A4 = **21** · Idioma: ES (MX)

**B09 · Juntar durante el año los CFDI deducibles correctos (México)**
- Descripción: facturas de gastos médicos, colegiaturas, etc., con errores o sin pedir, que luego invalidan deducciones.
- Quién: personas físicas que quieren saldo a favor.
- Evidencia: errores en facturas y deducciones detienen el depósito — [El Imparcial](https://www.elimparcial.com/dinero/2026/03/14/miles-esperan-saldo-a-favor-en-abril-pero-el-sat-puede-detener-el-deposito-si-detecta-errores-en-facturas-deducciones-o-datos-bancarios/).
- Soluciones actuales y fallos: el SAT precarga lo facturado; no se verificó qué apps de consumidor existen (hueco a confirmar).
- Puntajes: D3 · T4 · DaP2 · H3 · F4 · A3 = **19** · Idioma: ES (MX)

**B10 · Suscripciones que se pagan y no se usan**
- Descripción: gasto mensual en servicios olvidados o infrautilizados.
- Quién: hogares con tarjeta; más jóvenes.
- Evidencia: encuesta CNET/YouGov (abr-2025, n=2.440): gasto medio ~90 USD/mes, ~205 USD/año en suscripciones no usadas — [The Desk](https://thedesk.net/2025/05/cnet-subscription-survey-2025/); en jul-2026, 111 USD/mes y ~252 USD/año sin usar — [WFSB](https://www.wfsb.com/2026/07/16/average-american-now-spending-111-month-subscriptions-study-finds/?outputType=amp); Gen Z ~272 USD/año en suscripciones olvidadas (según resumen) — [ABC7](https://abc7news.com/amp/post/americans-wasting-money-unused-subscriptions-cnet-report-says-here-are-tips-how-manage/19552319/).
- Soluciones actuales y fallos: categoría con rastreadores de suscripciones y funciones bancarias (juicio: muy competida en EN; los bancos la incorporan gratis).
- Puntajes: D2 · T5 · DaP2 · H1 · F4 · A3 = **17** · Idioma: EN / ES

**B11 · Pruebas gratuitas que se convierten en cobros**
- Descripción: free trials que se olvidan de cancelar.
- Evidencia: casi la mitad de los consumidores se anotó a al menos una prueba gratis y olvidó cancelarla antes del cobro (CNET, según resumen) — [The Desk](https://thedesk.net/2025/05/cnet-subscription-survey-2025/).
- Soluciones actuales y fallos: recordatorios manuales, tarjetas virtuales (juicio).
- Puntajes: D2 · T5 · DaP1 · H2 · F4 · A3 = **17** · Idioma: EN / ES

**B12 · Cancelar suscripciones con trabas (EE.UU.)**
- Descripción: empresas que hacen difícil dar de baja; la regla federal "click to cancel" se cayó.
- Evidencia: el 8.º Circuito anuló la regla de la FTC el 8-jul-2025, días antes de entrar en vigor, por motivos procesales — [DLA Piper](https://dlapiper.com/en-us/insights/publications/2025/07/ftcs-click-to-cancel-rule-voided); [PBS](https://pbs.org/newshour/nation/click-to-cancel-rule-to-make-canceling-subscriptions-easier-blocked-by-court); siguen vigentes leyes estatales (California, Nueva York, Vermont) — [WilmerHale](https://www.wilmerhale.com/en/sitecore/content/whlaunch/home/research/news-publications/20250801-eighth-circuit-vacates-the-ftcs-click-to-cancel-rule-but-federal-and-state-regulators-likely-to-remain-active).
- Soluciones actuales y fallos: servicios de cancelación de terceros (no verificados en esta sesión).
- Puntajes: D3 · T5 · DaP2 · H2 · F3 · A3 = **18** · Idioma: EN

**B13 · Darse de baja de gimnasios con ventanas y trabas (España)**
- Descripción: bajas solo en ciertos días del mes, botones escondidos, bajas confirmadas que luego se niegan.
- Quién: socios de cadenas low-cost.
- Evidencia (reclamaciones públicas 2025-2026 en OCU, testimonios individuales): Synergym solo permite bajas entre los días 1 y 19 para que tengan efecto el mes siguiente, y el botón de baja "es prácticamente imposible de encontrar" — [OCU Reclamar](https://www.ocu.org/reclamar/lista-reclamaciones-publicas/reclamaci-C3-B3n-contra-synergym-d/62249865fe48a6a0dc); otros casos de bajas negadas y plazos no informados (Fitness Park, Go Fit, Holiday Gym, según resumen) — [OCU: baja del gimnasio](https://www.ocu.org/reclamar/lista-reclamaciones-publicas/baja-del-gimnasio/12740301ae405963e7); [OCU: trabas para darse de baja](https://www.ocu.org/reclamar/lista-reclamaciones-publicas/trabas-para-darse-de-baja-/94e6fa9013858124ed).
- Soluciones actuales y fallos: burofax/email por cuenta propia, plataforma de OCU (requiere ser socio para algunas funciones). No se encontró un "asistente de bajas" en español (juicio, no verificado).
- Puntajes: D3 · T4 · DaP2 · H3 · F4 · A3 = **19** · Idioma: ES

**B14 · Bajas de telefonía y seguros con permanencias y preavisos (España)**
- Descripción: no saber plazos, permanencias ni cómo dejar constancia de la baja.
- Evidencia: OCU: en telefonía "dos días son suficientes" para que la compañía atienda la baja y hay que revisar la permanencia; tiene una guía de bajas en su sección de seguros — [OCU: cómo darse de baja](https://www.ocu.org/dinero/seguros/informe/darse-de-baja).
- Soluciones actuales y fallos: guías genéricas; nada que automatice plazos y avisos por contrato (juicio).
- Puntajes: D3 · T4 · DaP2 · H3 · F4 · A3 = **19** · Idioma: ES

**B15 · Plazos de devolución que se vencen**
- Descripción: compras que se querían devolver y se pasa el plazo.
- Evidencia: según resumen, encuesta de LendingTree (n=1.715) indica que 44% dejó vencer un plazo de devolución (URL exacta no verificada) — [ABC7 Chicago](https://abc7chicago.com/amp/post/shoppers-frustrated-new-return-policies-what-know-before-buy/18715047/); pérdida media 78 USD por devolución no hecha — [CardRates](https://www.cardrates.com/studies/complicated-return-policies/); en Australia 1 de cada 3 "demasiado vago" para devolver, 4.300 M AUD [ANTIGUO 2024] — [Finder](https://www.finder.com.au/news/aussies-slack-to-return-online-purchases-2024).
- Soluciones actuales y fallos: historial de pedidos en tiendas; sin recordatorio transversal (juicio).
- Puntajes: D2 · T5 · DaP1 · H3 · F4 · A3 = **18** · Idioma: EN / ES

**B16 · Reclamar garantías y conservar comprobantes**
- Descripción: no encontrar el ticket o no saber cómo reclamar una garantía.
- Evidencia: 62% tiene dificultades para resolver reclamos de garantía; 1 de 3 casi nunca lee los planes de protección — [LegalShield](https://www.legalshield.com/newsroom/holiday-shoppers-beware-new-legalshield-survey-exposes-hidden-warranty-woes-as-seasonal-spending-ramps); 13% tuvo una devolución rechazada por "venta final" o falta de ticket — [LegalShield](https://www.legalshield.com/newsroom/new-legalshield-study-americans-forgo-returns-on-broken-unwanted-products-citing-barriers-from-retailers). (Encuestas de patrocinadores con interés comercial.)
- Soluciones actuales y fallos: apps de escaneo de tickets; el problema es el hábito de cargar los tickets (juicio).
- Puntajes: D3 · T4 · DaP2 · H3 · F4 · A3 = **19** · Idioma: EN / ES

**B17 · "Life admin" en general: delegar trámites personales a un asistente/conserje**
- Descripción: la suma de pequeños trámites consume horas semanales y se hace en horario laboral.
- Evidencia: adultos británicos ~8 h 48 min/semana de administración personal (fecha de publicación no confirmada) — [Brightpearl](https://www.brightpearl.com/press-and-media/press-releases/news-average-adult-spends-five-years-and-five-months-of-their-lives-doing-hated-admin); 1 de cada 4 británicos dedica más de dos semanas y media al año; 37% de los de 18–24 más de 2 h/semana — [IFA Magazine](https://ifamagazine.com/?p=798537); millones de Gen Z hacen la mayor parte de su life admin en el trabajo — [The HR Director](https://thehrdirector.com/business-news/gen-z/millions-gen-z-life-admin-work).
- Soluciones actuales y fallos: asistentes virtuales humanos (caros), apps de tareas genéricas (excluidas por saturadas).
- Puntajes: D3 · T5 · DaP3 · H3 · F3 · A3 = **20** · Idioma: EN / ES

### Inferences
- El patrón con mayor disposición a pagar en esta categoría es "trámite obligatorio + plazo + dinero en juego" (SEPE, DGT, SAT, renta compleja). Suscripciones/devoluciones/garantías tienen mucho tamaño pero poca DaP y mucha competencia.
- Las soluciones que "cazan" citas oficiales con bots son zona gris (y lo que la policía persigue en España); la vía legal es preparar al usuario (documentos, formularios, recordatorios) y derivar a profesionales.
- En España, la renta simple está saturada; el hueco está en casos de nicho con dinero en juego (rentas del extranjero, ganancias patrimoniales), donde el usuario paga más.

### Gaps
- No se encontraron tarifas de contadores en México para corregir devoluciones del SAT.
- No se verificó qué apps de consumidor existen para CFDI/deducciones en México, ni rastreadores de suscripciones en español.
- La cifra del 44% de LendingTree no se pudo vincular a su fuente original.
- No se investigaron: reclamos de vuelos (EU261), cambio de domicilio en múltiples servicios, ni trámites de AFIP/ARCA (Argentina), SII (Chile) o DIAN (Colombia) para personas, por falta de presupuesto de búsqueda.

## 2. Salud y cuidados (padres mayores, medicación, turnos, reclamos al sistema de salud)

### Takeaway
El cuidado de padres mayores es enorme (63 M de cuidadores en EE.UU.) pero las apps en inglés ya abundan; en español no apareció ninguna en la búsqueda. Lo más diferencial para un fundador hispanohablante es la "burocracia sanitaria" latinoamericana: tutelas/PQR en Colombia (312.500 tutelas de salud en 2025), licencias médicas rechazadas en Chile y turnos/reintegros en prepagas y PAMI en Argentina, donde el dolor es altísimo y casi no hay herramientas para el paciente.

### Cited Findings

**S01 · Coordinar entre hermanos el cuidado de un padre/madre mayor**
- Descripción: repartir tareas, turnos, citas médicas y gastos entre familiares sin que todo dependa de un grupo de WhatsApp.
- Quién: hijos adultos (40–65), "generación sándwich".
- Evidencia: ~63 M de cuidadores familiares en EE.UU., +45% en una década; casi 1 de cada 4 da 40+ h/semana; 44% cuidado de alta intensidad — [AARP, jul-2025](https://www.aarp.org/press/releases/2025-07-24-new-report-reveals-crisis-point-for-americas-63-million-family-caregivers.html); hilo de la comunidad AARP buscando opciones de calendario de cuidado — [AARP Community](https://community.aarp.org/t5/Caregiving/Caregiving-Calendar-Options/m-p/2042425).
- Soluciones actuales y fallos: muchas apps nuevas en inglés (CircleCare, Caily, Caregiver Planner, ClanCare, Caring Village) — [CircleCare](https://apps.apple.com/app/id6757629684), [Caily](https://apps.apple.com/us/app/id6746203787), [Caregiver Planner](https://www.coddykit.com/apps/caregiver-planner), [Caring Village](https://caringvillage.com/blog/care-coordination/coordinate-care-for-aging-parent/). Fallo probable: exigen que cada hermano instale y se registre; una página de ideas (no verificada) dice que la cuña es "no obligar a los hermanos a loguearse" — [Market Radar IDEA-045](https://market-radar-egs.pages.dev/consumer/ideas/IDEA-045) (fuente dudosa).
- Puntajes: D5 · T5 · DaP3 · H3 (EN: 2; ES: probablemente 4) · F4 · A3 = **23** · Idioma: EN (saturándose) / ES (hueco probable)

**S02 · Gestionar la medicación de un mayor en casa**
- Descripción: horarios, confirmación de toma, stock y recetas, con varios familiares involucrados.
- Evidencia: las apps de cuidado ofrecen horarios y confirmación "I took it" visible para todo el equipo — [CircleCare](https://apps.apple.com/app/id6757629684); Caregiver Planner aclara que sus recordatorios "nunca sugieren ni cambian dosis" (precaución regulatoria) — [Caregiver Planner](https://www.coddykit.com/apps/caregiver-planner).
- Soluciones actuales y fallos: pastilleros, alarmas del teléfono, apps en inglés. Riesgo: cualquier consejo de dosis acerca el producto a "dispositivo médico" (excluido).
- Puntajes: D4 · T5 · DaP2 · H2 · F4 · A3 = **20** · Idioma: EN / ES

**S03 · Carga económica del cuidador y acceso a ayudas**
- Descripción: cuidadores que pierden ingresos y no saben a qué ayudas o beneficios tienen derecho.
- Evidencia: la mitad reporta impacto financiero negativo; 1 de cada 5 no puede cubrir necesidades básicas; 6 de cada 10 cuidadores además trabajan — [AARP jul-2025](https://www.aarp.org/press/releases/2025-07-24-new-report-reveals-crisis-point-for-americas-63-million-family-caregivers.html); [AARP oct-2025, tensión financiera](https://www.aarp.org/press/releases/2025-10-28-new-data-expose-financial-strain-of-family-caregiving.html).
- Soluciones actuales y fallos: trabajadores sociales, navegadores pagados por empleadores (B2B); poco para el consumidor directo (juicio).
- Puntajes: D4 · T5 · DaP2 · H3 · F3 · A3 = **20** · Idioma: EN (ES: equivalente sería Ley de Dependencia en España — no investigado)

**S04 · Conseguir que te paguen por cuidar a un familiar (EE.UU.)**
- Descripción: existen programas que pagan a cuidadores familiares, pero muy pocos acceden.
- Evidencia: el porcentaje de cuidadores familiares que recibe pago va de 10% (Iowa) a 28% (Nueva Jersey) — [AARP, informe estatal oct-2025](https://www.aarp.org/caregiving/basics/state-caregiver-report-2025/).
- Soluciones actuales y fallos: información dispersa por estado; agencias intermediarias (juicio). Si el servicio se convierte en agencia de cuidado puede requerir licencias (riesgo).
- Puntajes: D4 · T4 · DaP3 · H3 · F3 · A3 = **20** · Idioma: EN (hispanos en EE.UU. probablemente desatendidos — no verificado)

**S05 · Generación sándwich: logística de hijos + padres a la vez**
- Evidencia: 29% de los cuidadores cuida a la vez a hijos y adultos; entre menores de 50 años sube a 47% — [AARP jul-2025](https://www.aarp.org/press/releases/2025-07-24-new-report-reveals-crisis-point-for-americas-63-million-family-caregivers.html).
- Soluciones actuales y fallos: calendarios familiares genéricos que no modelan el cuidado de mayores (juicio).
- Puntajes: D4 · T4 · DaP2 · H3 · F3 · A3 = **19** · Idioma: EN / ES

**S06 · Agotamiento del cuidador y búsqueda de relevo (respiro)**
- Evidencia: casi 1 de cada 5 cuidadores (20%) reporta salud regular o mala atribuible directamente al cuidado; 30% lleva 5+ años en el rol — [AARP jul-2025](https://www.aarp.org/press/releases/2025-07-24-new-report-reveals-crisis-point-for-americas-63-million-family-caregivers.html).
- Soluciones actuales y fallos: marketplaces de cuidadores (con responsabilidad legal y verificación, difícil para una persona sola — juicio).
- Puntajes: D4 · T4 · DaP3 · H3 · F2 · A3 = **19** · Idioma: EN / ES

**S07 · Errores en facturas médicas (EE.UU.)**
- Descripción: facturas incorrectas que el paciente no sabe ni que puede disputar.
- Evidencia: ~1 de cada 5 adultos recibió una factura médica con la que no estaba de acuerdo o no podía pagar (estudio JAMA Health Forum) — [Drugs.com](https://www.drugs.com/news/common-medical-billing-errors-keep-many-americans-care-report-120561.html); según resumen de la encuesta Commonwealth Fund 2024 (trabajo de campo 2023, [ANTIGUO]), menos de la mitad disputó, sobre todo por no saber que podía, y 38% de quienes disputaron logró reducir o anular la factura — [AJMC](https://ajmc.com/view/survey-exposes-pervasive-billing-errors-aggressive-tactics-in-us-health-insurance).
- Soluciones actuales y fallos: servicios de negociación de facturas (no verificados en esta sesión); el paciente no los conoce. Alta tasa de éxito = buena base para cobro por resultado.
- Puntajes: D5 · T5 · DaP4 · H2 · F3 · A2 = **21** · Idioma: EN (hispanos en EE.UU.: posible hueco, no verificado)

**S08 · Denegaciones de cobertura y autorizaciones previas (EE.UU.)**
- Evidencia: 21% de adultos con seguro privado sufrió en el último año una denegación de atención recomendada por un médico (13% autorización previa, 8% reclamo); la mitad de quienes apelaron logró aprobación total o parcial — [Commonwealth Fund, jun-2026 (encuesta 2025)](https://www.commonwealthfund.org/publications/surveys/2026/jun/how-health-insurance-coverage-denials-affect-americans-2025-affordability-survey).
- Soluciones actuales y fallos: el paciente redacta solo la apelación; herramientas de IA emergentes (no verificadas). Es autodefensa del paciente, no ejercicio de la abogacía (juicio).
- Puntajes: D5 · T4 · DaP4 · H3 · F3 · A2 = **21** · Idioma: EN

**S09 · Deuda médica tras una denegación (EE.UU.)**
- Evidencia: 43% de quienes tuvieron una denegación dice que les generó deuda médica que aún pagan — [Commonwealth Fund, jun-2026](https://www.commonwealthfund.org/publications/surveys/2026/jun/how-health-insurance-coverage-denials-affect-americans-2025-affordability-survey); ver también [Commonwealth Fund, sep-2026](https://www.commonwealthfund.org/publications/issue-briefs/2026/sep/how-medical-bills-and-debt-impact-americans-private-insurance).
- Soluciones actuales y fallos: negociadores de deuda (riesgo de cruzar a servicios financieros regulados).
- Puntajes: D5 · T4 · DaP3 · H3 · F3 · A2 = **20** · Idioma: EN

**S10 · Conseguir turno con especialistas en prepagas/obras sociales (Argentina)**
- Descripción: meses de espera o médicos que dejan la cartilla; el afiliado termina pagando consulta particular.
- Evidencia: 76% de los que tienen obra social o prepaga tuvo que buscar un médico fuera de su cobertura por falta de turnos (relevamiento de MiObraSocial; fecha no clara) — [El Cronista](https://www.cronista.com/negocios/prepagas-pese-a-los-aumentos-de-cuotas-mas-afiliados-deben-buscar-medicos-fuera-de-la-cartilla); la demora de turnos es una de las quejas más repetidas según Adecua, con un caso de ~105 días — [iProfesional 2026](https://www.iprofesional.com/health-tech/388083-colapso-en-prepagas-clase-media-en-odisea-para-conseguir-turnos); titular "por qué los médicos huyen de las prepagas" — [iProfesional 2026](https://www.iprofesional.com/health-tech/388921-golpe-a-la-clase-media-por-que-los-medicos-huyen-de-las-prepagas).
- Soluciones actuales y fallos: llamar todos los días, pagar particular. Una "lista de espera inteligente" o alertas de turnos liberados requiere integrarse con prestadores (difícil).
- Puntajes: D4 · T4 · DaP3 · H4 · F2 · A4 = **21** · Idioma: ES (AR)

**S11 · PAMI: jubilados que no consiguen especialistas (Argentina)**
- Quién: jubilados y, en la práctica, los hijos que les hacen los trámites.
- Evidencia: 68,2% de afiliados a PAMI del interior bonaerense tuvo problemas para acceder a alguna prestación, principalmente turnos con especialistas — [La Capital MdP](https://www.lacapitalmdp.com/pami-siete-de-cada-diez-afiliados-del-interior-bonaerense-pagaron-prestaciones-que-el-organismo-no-cubrio/).
- Soluciones actuales y fallos: app/web de PAMI, agencias presenciales; los mayores dependen de familiares (juicio).
- Puntajes: D4 · T4 · DaP2 · H4 · F3 · A3 = **20** · Idioma: ES (AR)

**S12 · PAMI: gastos de bolsillo por prestaciones no cubiertas (Argentina)**
- Evidencia: 7 de cada 10 afiliados del interior bonaerense pagaron prestaciones que PAMI no cubrió — [La Capital MdP](https://www.lacapitalmdp.com/pami-siete-de-cada-diez-afiliados-del-interior-bonaerense-pagaron-prestaciones-que-el-organismo-no-cubrio/).
- Soluciones actuales y fallos: reintegros y reclamos manuales; no se encontró herramienta para el afiliado (hueco a confirmar).
- Puntajes: D4 · T4 · DaP2 · H4 · F3 · A3 = **20** · Idioma: ES (AR)

**S13 · Elegir, cambiar o bajar de plan de prepaga ante aumentos (Argentina)**
- Evidencia: 49,5% de 2.000 afiliados considera alta la probabilidad de dejar su cobertura en 6 meses (abr–jun 2026) — [El Economista](https://eleconomista.com.ar/economia/prepagas-shock-casi-mitad-afiliados-analiza-dejar-su-cobertura-ano-n95922); más de 740.000 personas perdieron cobertura en dos años — [Infobae, may-2026](https://www.infobae.com/economia/2026/05/05/mas-de-740000-personas-dejaron-de-tener-cobertura-de-salud-en-los-ultimos-dos-anos/); 90% cree que las prepagas aumentaron más que la inflación — [iProfesional, jul-2026](https://www.iprofesional.com/salud/447388-encuesta-el-90-de-los-afiliados-creen-que-las-prepagas-aumentaron-mas-que-la-inflacion).
- Soluciones actuales y fallos: comparadores como MiObraSocial.com.ar ya existen — [Mercado](https://mercado.com.ar/economia-y-politica/miobrasocial-com-ar-midio-brecha-entre-percepcion-y-subas-oficiales-de-prepagas-en-2025).
- Puntajes: D3 · T4 · DaP2 · H2 · F4 · A4 = **19** · Idioma: ES (AR)

**S14 · Turnos en el sistema público para población vulnerable (Argentina)**
- Evidencia: 77% de personas en 24 barrios populares notó más demora en turnos respecto del año anterior [ANTIGUO, 2024] — [La Nación](https://www.lanacion.com.ar/comunidad/esperan-meses-por-un-turno-o-no-se-atienden-como-se-resintio-la-atencion-de-la-salud-en-el-sistema-nid07102024/).
- Soluciones actuales y fallos: madrugar en la fila; DaP casi nula (modelo sería B2G/ONG).
- Puntajes: D4 · T4 · DaP1 · H4 · F3 · A2 = **18** · Idioma: ES

**S15 · Reclamar a la EPS: PQR, derechos de petición y tutelas de salud (Colombia)**
- Descripción: pacientes que, para conseguir citas, medicamentos o tratamientos, deben escalar reclamos hasta la tutela.
- Quién: afiliados al sistema de salud colombiano y sus familias.
- Evidencia: las tutelas de salud pasaron de ~265.000 (2024) a ~312.500 (2025), +18%, ~34% de todas las tutelas del país; las principales solicitudes: citas, entrega de medicamentos y tratamientos — [Blu Radio](https://www.bluradio.com/salud/tutelas-por-salud-suben-18-en-colombia-mas-de-312-000-casos-en-2025-rg10); [El Espectador](https://www.elespectador.com/salud/tutelas-en-salud-aumentaron-en-un-1792-en-2025-defensoria/); el sistema habría cerrado 2025 con ~320.000 tutelas y dos millones de PQR — [Noticias RCN](https://www.noticiasrcn.com/colombia/sistema-de-salud-habria-cerrado-el-2025-con-320-000-tutelas-y-dos-millones-de-pqr-982867); Nueva EPS concentra 63.176 tutelas (23,3%) (según resumen) — [El Colombiano](https://www.elcolombiano.com/colombia/tutelas-salud-colombia-aumento-2025-defensoria-MP35811805). Nota: otra lectura de la Defensoría habla de 378.895; las cifras no coinciden entre fuentes.
- Soluciones actuales y fallos: modelos en internet, abogados, personerías. Riesgo legal moderado: generar escritos para que el propio paciente los presente es distinto de representar (ver Inferences).
- Puntajes: D5 · T5 · DaP3 · H3 · F4 · A4 = **24** · Idioma: ES (CO)

**S16 · Medicamentos "pendientes" que la EPS no entrega (Colombia)**
- Evidencia: cerca de 685.000 reclamos por medicamentos según la Superintendencia (citado por prensa) — [Portafolio](https://www.portafolio.co/economia/gobierno/defensoria-y-gobierno-reavivan-el-pulso-por-la-crisis-de-salud-en-colombia-482936).
- Soluciones actuales y fallos: volver al dispensario una y otra vez; no se encontró un rastreador de pendientes ni mapa de disponibilidad (hueco a confirmar).
- Puntajes: D5 · T4 · DaP2 · H4 · F3 · A4 = **22** · Idioma: ES (CO)

**S17 · Hacer cumplir una tutela ganada (incidentes de desacato, Colombia)**
- Evidencia: titular "Crecen a 600 los desacatos de las EPS: dónde se concentran la mayoría de casos" — [El País Cali](https://www.elpais.com.co/colombia/crecen-a-600-los-desacatos-de-las-eps-donde-se-concentran-la-mayoria-de-casos-1903.html) (solo titular; fecha no verificada).
- Puntajes: D4 · T2 · DaP3 · H4 · F3 · A3 = **19** · Idioma: ES (CO)

**S18 · Licencias médicas rechazadas o demoradas (Chile)**
- Descripción: trabajadores que quedan meses sin sueldo mientras la COMPIN/ISAPRE resuelve, y no saben apelar.
- Evidencia: reclamos ciudadanos de 2025 describen personas "más de 4 meses sin su sueldo" y "al día de hoy 12/11/2025 no tengo respuesta de COMPIN" (testimonios, no representativos) — [Reclamos.cl, oct-2025](https://www.reclamos.cl/compin/reclamo/2025/oct/compin-demora-y-poca-claridad-con-licencias); [Reclamos.cl, jun-2025](https://www.reclamos.cl/compin/reclamo/2025/jun/compin-rechazo-licencia); el reclamo se hace ante COMPIN/SUSESO con ClaveÚnica, con recurso de reposición según Ley 19.880 — [ChileAtiende](https://www.chileatiende.gob.cl/fichas/682).
- Soluciones actuales y fallos: trámite oficial complejo; abogados laboralistas; no se encontró un asistente para el trabajador.
- Puntajes: D5 · T4 · DaP3 · H4 · F4 · A3 = **23** · Idioma: ES (CL)

### Inferences
- En cuidado de mayores, la competencia en inglés crece rápido (varias apps lanzadas en 2025-2026); en español no apareció ninguna en los resultados, pero **no se hizo una búsqueda específica en español**, así que el hueco es probable, no confirmado.
- Las "escaleras de reclamo" del sistema de salud (PQR → tutela → desacato en Colombia; reclamo → COMPIN → SUSESO en Chile; reintegros en PAMI) son flujos repetitivos, documentales y con plazos: muy aptos para un asistente guiado + seguimiento, y casi exclusivos del mundo hispanohablante.
- En Colombia la tutela puede presentarla el propio ciudadano sin abogado (conocimiento general, no verificado en esta sesión); un generador de escritos para autopresentación sería de bajo riesgo comparado con "representar", pero conviene validarlo con un abogado local (antecedente: herramientas tipo "abogado robot" tuvieron problemas regulatorios en EE.UU.).
- En EE.UU., facturas médicas y denegaciones tienen alta DaP (ahorros grandes y tasas de éxito del 38–50%), pero el acceso a clientes y la confianza (datos de salud) son difíciles para un fundador sin red en EE.UU.

### Gaps
- No se encontró una encuesta nacional 2025 de tiempos de espera en prepagas argentinas; las cifras son de relevamientos parciales.
- No se buscaron: turnos de especialistas en España (solo apareció el titular de una encuesta de OCU sin datos), gestión de enfermedades crónicas, ni "administración" de salud mental (reembolsos de terapia, encontrar terapeuta).
- No se verificó la existencia de apps de cuidado en español ni de navegadores de la Ley de Dependencia (España).
- No se encontraron datos oficiales de 2025 sobre tasas de rechazo de licencias médicas en Chile.

## 3. Dinero (presupuesto con inflación, dólares, gastos compartidos, remesas)

### Takeaway
El dolor financiero en Argentina/Venezuela es masivo, pero la disposición a pagar por apps de presupuesto es baja y las soluciones que mueven dinero (ahorro en dólares, remesas) requieren licencias. El hueco viable está en herramientas informativas (presupuesto bimonetario, comparar opciones) y en gastos compartidos, donde Splitwise limitó su versión gratis y empujó usuarios a alternativas.

### Cited Findings

**M01 · Presupuesto familiar con inflación y en dos monedas (Argentina, Venezuela)**
- Descripción: registrar gastos en pesos y ahorro en dólares, y ver "dónde pega la inflación".
- Evidencia: expertos señalan que "la alta inflación y los constantes movimientos del tipo de cambio" complican que el dinero en pesos conserve su valor (dic-2025) — [Ámbito](https://www.ambito.com/economia/planifica-el-2026-los-consejos-los-expertos-ahorrar-dolares-y-no-fallar-el-intento-n6224806); se recomienda registrar y categorizar todos los gastos para "detectar rápido dónde pega la inflación" — [iProUP](https://www.iproup.com/finanzas/67875-apps-con-ia-para-controlar-gastos-evitar-inflacion-y-automatizar-el-ahorro-diario); recomendación de usar una app gratuita de control de gastos — [El Cronista](https://www.cronista.com/finanzas-mercados/que-hacer-con-tus-pesos-las-5-claves-para-ahorrar-y-poder-comprar-dolares).
- Soluciones actuales y fallos: apps genéricas y planillas; no apareció una app dominante pensada para bimonetariedad (observación de esta búsqueda).
- Puntajes: D3 · T5 · DaP2 · H3 · F4 · A4 = **21** · Idioma: ES

**M02 · Ahorrar en dólares con reglas que cambian (Argentina)**
- Evidencia: "la estrategia de ahorro tiene que ser flexible porque las reglas cambian", con límites, controles y demoras operativas — [Crónica](https://www.cronica.com.ar/tecnologia/como-los-argentinos-estan-usando-herramientas-digitales-para-proteger-sus-ahorros-frente-a-la-inflacion-y-la-inestabilidad-cambiaria-6370/); existen Belo (ahorro automático en stablecoins) — [El Cronista](https://www.cronista.com/infotechnology/criptomonedas/ahorro-automatico-en-dolares-3-trucos-para-combatir-la-inflacion-desde-casa-y-sin-limites) y Dollarize (cuentas en dólares en EE.UU. desde Argentina) — [iProfesional, jun-2026](https://www.iprofesional.com/economia/387603-como-funciona-la-app-que-ayuda-a-ahorrar-en-dolares-desde-ee-uu-).
- Soluciones actuales y fallos: fintechs reguladas ya compiten; un producto propio que mueva dinero queda **excluido** (licencias). Solo cabe la capa informativa/comparativa (juicio).
- Puntajes: D3 · T5 · DaP2 · H2 · F4 · A4 = **20** · Idioma: ES

**M03 · Comparar precios del supermercado en inflación (Argentina)**
- Evidencia: titular "Supermercados: cómo ahorrar hasta 40% al mes usando apps" — [iProUP](https://www.iproup.com/economia-digital/40605-supermercados-como-ahorrar-hasta-40-al-mes-usando-apps) (solo titular; fecha no verificada).
- Soluciones actuales y fallos: apps de descuentos bancarios y comparadores; el scraping de precios es frágil (juicio).
- Puntajes: D3 · T5 · DaP1 · H2 · F3 · A4 = **18** · Idioma: ES

**M04 · Dividir gastos compartidos (parejas, viajes, compañeros de piso)**
- Descripción: Splitwise, el estándar, limitó la versión gratis y los usuarios buscan alternativas.
- Evidencia: reseñas reportan un límite de 3 gastos por día desde dic-2023 y luego 4 por día en 2025, con anuncios y esperas antes de cargar; varios usuarios migran a Tricount o Google Sheets — [Trustpilot](https://au.trustpilot.com/review/splitwise.com); la ficha de App Store indica que la versión gratis permite hasta cuatro gastos nuevos por día — [App Store](https://apps.apple.com/us/app/splitwise/id458023433); "gratis con anuncios, hasta 4 gastos nuevos por día" — [Money Crashers](https://www.moneycrashers.com/splitwise-review/).
- Soluciones actuales y fallos: Tricount, planillas; muy fácil de construir pero DaP baja y competencia gratuita (juicio).
- Puntajes: D2 · T5 · DaP2 · H2 · F5 · A4 = **20** · Idioma: EN / ES

**Descartado por regulación (no cuenta en la lista): pagar cuentas o enviar dinero a la familia en Venezuela.** La búsqueda no encontró una app para pagar servicios en Venezuela directamente desde el exterior; existen Western Union, el portal de Mercantil para titulares, fintechs como Papaya y RemittVen, y cripto — [El Diario, sep-2025](https://eldiario.com/2025/09/23/alternativas-que-han-surgido-enviar-remesas-venezuela/); Nequi permite a venezolanos en Colombia recibir remesas; sus usuarios venezolanos crecieron 64,9% — [La República](https://www.larepublica.co/finanzas/nequi-habilita-recepcion-de-dinero-desde-el-exterior-para-venezolanos-resident-4376949). Mover dinero requiere licencias, así que queda fuera.

### Inferences
- En finanzas personales LatAm, la DaP del consumidor es estructuralmente baja (juicio: mucho "gratis" bancario y fintech); conviene usar estos problemas como funciones de un producto más grande o con monetización B2B, no como producto único.
- Gastos compartidos: el cambio de Splitwise abre una ventana, pero la competencia gratuita (Tricount) y la DaP baja la hacen poco atractiva salvo con un ángulo nuevo (p. ej., compañeros de piso + servicios + fianza, conectando con V01).

### Gaps
- No se encontraron datos de DaP por apps de presupuesto en Argentina/Venezuela, ni descargas/ingresos de apps locales.
- No se investigó a fondo el "papeleo de remesas" ni el control de gastos en Venezuela (bolívar/dólar).

## 4. Vivienda (alquiler, fianzas, estafas, mantenimiento, comunidad de vecinos / consorcio)

### Takeaway
En España, la fianza que no se devuelve y las estafas con pisos falsos son dolores agudos, con dinero en juego y un momento claro de compra; ambos se resuelven con software liviano (inventario con fotos, reclamación automática, verificación de anuncios). En Argentina, las expensas (≈250.000 $ promedio en CABA) y la nueva obligación de enviar comprobantes abren un hueco para "auditar expensas". Las apps de comunidad de vecinos en España están saturadas.

### Cited Findings

**V01 · Fianza de alquiler que no se devuelve (España; extensible a depósitos en LatAm)**
- Descripción: el propietario o la gestora retiene o demora la fianza alegando desperfectos.
- Quién: inquilinos al terminar el contrato.
- Evidencia: plazo legal de un mes desde la entrega de llaves (art. 36 LAU) y casos públicos de 2025 con retrasos o devoluciones incompletas, sobre todo con gestoras como Alquiler Seguro — [OCU Reclamar](https://www.ocu.org/reclamar/lista-reclamaciones-publicas/devoluci-C3-B3n-fianza-incompleta/37e2e0f95c6dd58ea2); el desgaste normal no justifica retenerla — [¡Hola!, mar-2026](https://www.hola.com/al-dia/20260325891701/plazo-legal-devolucion-fianza-alquiler-casero-inquilino/); se recomienda reclamar por burofax — [Idealista](https://www.idealista.com/news/node/796776); una reforma de 2026 penaliza con intereses a quien tarde más de un mes (se cita 3,25%; verificar en el BOE) — [El Español, jul-2026](https://www.elespanol.com/sociedad/20260715/oficial-ley-penaliza-propietarios-tarden-mes-devolver-fianza/1003744306199_0.html). Conflicto: un medio dice que prescribe a los 5 años — [Diario de León](https://www.diariodeleon.es/leon/260915/2097301/oficial-plazo-casero-devolver-fianza-alquiler-reclamar-paso-paso.html); Idealista dice que la LAU no fija plazo.
- Soluciones actuales y fallos: OCU, abogados (caro para 1–2 meses de renta), hacerlo uno mismo sin pruebas. Falta: inventario fechado con fotos al entrar y salir + carta automática con cálculo de intereses (juicio).
- Puntajes: D4 · T4 · DaP3 · H4 · F5 · A4 = **24** · Idioma: ES

**V02 · Estafas con anuncios de alquiler falsos (España)**
- Descripción: pisos inexistentes o con fotos robadas que piden señal/fianza por adelantado.
- Quién: inquilinos que buscan piso, especialmente migrantes y estudiantes que alquilan a distancia.
- Evidencia: según la Memoria de la Fiscalía 2025, los procedimientos por ciberestafas ligadas a la vivienda (falsos alquileres, compraventas e inversiones) pasaron de 19.646 a 22.614 en un año (citado en prensa; fuente exacta del resumen no verificada) — [Qué!, jun-2026](https://www.que.es/2026/06/28/estafas-inmobiliarias-espana-crisis-falsos-anuncios/); el sector estima un aumento de ~30% y "había pagado un mes de fianza y la casa no existía" — [El Debate, dic-2025](https://www.eldebate.com/economia/20251215/estafas-alquilar-piso-disparan-30-habia-pagado-mes-fianza-casa-no-existia_364759.html); modus operandi con fotos robadas, precios bajos y salida de la plataforma — [Maldita](https://maldita.es/timo/20250206/modus-operandi-estafas-inmobiliarias-alquiler/); usuarios del foro se quejan de que "idealista no está filtrando este tipo de estafas" (testimonio) — [Idealista, comentarios](https://www.idealista.com/news/comment/808979); guía oficial — [INCIBE](https://www.incibe.es/ciudadania/estafas-alquileres).
- Soluciones actuales y fallos: consejos genéricos ("no pagues sin visitar"); nadie verifica por el inquilino que el anunciante sea el propietario (juicio).
- Puntajes: D5 · T4 · DaP3 · H4 · F4 · A4 = **24** · Idioma: ES

**V03 · Mantenimiento del hogar postergado (EE.UU.)**
- Evidencia: 7 de cada 10 propietarios postergaron reparaciones el último año — [Stacker](https://stacker.com/stories/home-garden/7-10-homeowners-delayed-repairs-last-year-could-cost-4x-more-2026); 71% en 2025 y 49% cree que eso afectó la seguridad del hogar (Guardian Service, según resumen) — [HousingWire](https://www.housingwire.com/articles/homeowners-delay-repairs-safety-financial-risks/); la reparación diferida promedio cuesta más de 5.600 USD — [KJRH / Consumer Reports](https://www.kjrh.com/money/consumer/consumer-reports/study-reveals-delayed-maintenance-and-repairs-cost-homeowners-thousands); el dinero es la razón principal (5.650 USD promedio estimado) — [FinanceBuzz](https://financebuzz.com/homeowner-maintenance-repairs-survey); [Thumbtack](https://www.thumbtack.com/guide/content/the-great-repair-deficit-homeowners-are-falling-behind).
- Soluciones actuales y fallos: la causa principal es falta de dinero, no de recordatorios; el software resuelve poco (juicio).
- Puntajes: D3 · T5 · DaP2 · H2 · F4 · A3 = **19** · Idioma: EN

**V04 · Tareas de mantenimiento olvidadas, pólizas en riesgo y propietarios primerizos**
- Evidencia: 44% postergó mantenimiento rutinario y ~26% no sabía que eso puede afectar su póliza de hogar (Nationwide) — [Kiplinger](https://www.kiplinger.com/personal-finance/some-americans-put-their-home-insurance-policies-at-risk-by-delaying-repairs-survey-finds); el mantenimiento es una de las principales fuentes de arrepentimiento del comprador — [NAR](https://www.nar.realtor/news/real-estate-news/survey-maintenance-a-leading-source-of-buyer-s-remorse).
- Soluciones actuales y fallos: apps de mantenimiento del hogar y checklists (juicio: muchas, poca DaP).
- Puntajes: D2 · T4 · DaP1 · H2 · F5 · A3 = **17** · Idioma: EN

**V05 · Comunicación caótica en la comunidad de vecinos (grupos de WhatsApp)**
- Evidencia: lanzamiento de VillageHub con el lema "Adiós a los grupos de WhatsApp" para administradores, propietarios e inquilinos — [Diari de Tarragona](https://www.diaridetarragona.com/economia/262620/adios-grupos-whatsapp-villagehub-revoluciona-administracion-fincas.html); también VecinApp (con IA) — [VecinApp](https://www.softwaredoit.es/vecinapp/vecinapp.html), TucomunidApp (depende de lo que comparta el administrador) — [App Store](https://apps.apple.com/app/id1485583697), Plusvecinos, ResidenciAPP, ComunicAPP.
- Soluciones actuales y fallos: mercado saturado y B2B (se vende al administrador de fincas).
- Puntajes: D2 · T4 · DaP1 · H1 · F4 · A2 = **14** · Idioma: ES

**V06 · Morosidad en consorcios y comunidades**
- Evidencia: "uno de cada cuatro propietarios no paga expensas" (jun-2025) — [Ámbito](https://www.ambito.com/real-estate/uno-cada-cuatro-propietarios-no-paga-expensas-como-enfrentan-los-consorcios-la-morosidad-n6154597); en España, el art. 21 de la LPH regula las herramientas contra morosos — [CaixaBank](https://www.caixabank.es/empresa/negocios/comunidades-propietarios/gestion-impagos-en-comunidad-propietarios-p.html).
- Soluciones actuales y fallos: software de administración (B2B) que ya incluye cobro y morosidad (VillageHub, VecinApp).
- Puntajes: D3 · T3 · DaP3 · H3 · F4 · A3 = **19** · Idioma: ES

**V07 · Transparencia y auditoría de las expensas (Argentina)**
- Descripción: consorcistas que pagan expensas altas sin entender la liquidación ni poder comparar.
- Quién: propietarios e inquilinos de edificios en CABA y grandes ciudades; consejos de propietarios.
- Evidencia: expensa promedio en CABA ~250.000 $ y en la provincia de Buenos Aires ~116.000 $ (jun-2025) — [Ámbito](https://www.ambito.com/real-estate/uno-cada-cuatro-propietarios-no-paga-expensas-como-enfrentan-los-consorcios-la-morosidad-n6154597); titular "Expensas: el gasto fijo que más preocupa en los edificios de CABA y no para de crecer" — [iProfesional, jul-2026](https://www.iprofesional.com/realestate/428576-expensas-el-gasto-fijo-que-mas-preocupa-en-los-edificios-de-caba-y-no-para-de-crecer); titular "Administradores de consorcios deberán mandar comprobantes de los gastos junto con expensas" — [iProfesional, jun-2026](https://www.iprofesional.com/economia/410806-administradores-de-consorcios-deberan-mandar-comprobantes-de-los-gastos-junto-con-expensas); 539 denuncias contra administradores en ~10 meses (hasta oct-2024), [ANTIGUO] — [La Capital](https://www.lacapital.com.ar/la-ciudad/consorcios-los-ultimos-diez-meses-hubo-539-denuncias-contra-administradores-n10158602.html) (atención: La Capital es de Rosario, así que la cifra probablemente es de Rosario y no de CABA como decía el resumen); CABA tiene denuncia digital contra administradores — [Buenos Aires Ciudad](https://buenosaires.gob.ar/tramites/denuncia-digital-administradores-de-consorcio); asociación de consorcistas pide más transparencia — [Liga del Consorcista](https://ligadelconsorcista.org/medidas-necesarias-transparencia-en-gestion-consorcial).
- Soluciones actuales y fallos: leer la liquidación a mano; ir a asambleas; no se encontró herramienta que lea la liquidación (PDF) y la compare con edificios similares (hueco probable).
- Puntajes: D4 · T4 · DaP2 (individual; 3 si paga el consejo) · H4 · F4 · A4 = **22** · Idioma: ES (AR)

**V08 · Inquilino vs. propietario: quién paga cada gasto de expensas (Argentina)**
- Evidencia: titular "El dilema de las expensas: qué gastos corresponden al inquilino y cuáles a los dueños" — [La Capital](https://www.lacapital.com.ar/la-ciudad/el-dilema-las-expensas-que-gastos-corresponden-al-inquilino-y-cuales-los-duenos-n10082355.html); en las denuncias, la mayoría las presentaron inquilinos (según resumen) — [La Capital](https://www.lacapital.com.ar/la-ciudad/consorcios-los-ultimos-diez-meses-hubo-539-denuncias-contra-administradores-n10158602.html).
- Soluciones actuales y fallos: artículos explicativos; podría ser función del auditor de expensas (V07).
- Puntajes: D3 · T4 · DaP1 · H3 · F5 · A3 = **19** · Idioma: ES (AR)

### Inferences
- V01 y V02 comparten usuario (inquilino en España) y momento (entrar/salir de un piso): un producto "kit del inquilino" (verificar anuncio → inventario fechado al entrar → reclamación de fianza con intereses al salir) captura el mismo cliente dos veces. La reforma de 2026 con intereses por demora (a verificar en el BOE) le da al inquilino un argumento cuantificable.
- V07 tiene viento regulatorio a favor (obligación de enviar comprobantes con las expensas en 2026): eso genera documentos estructurables que un "auditor" con IA puede leer.
- Mantenimiento del hogar (V03/V04) es un mercado anglosajón con causa raíz económica; poco atractivo.

### Gaps
- No se buscaron: búsqueda de piso con alta competencia, pedidos de reparación al casero, mudanzas, ni convivencia entre compañeros de piso.
- No se encontró la fuente primaria de la cifra de la Fiscalía ni el texto del BOE de la reforma de fianzas.
- No se verificó si existen "auditores de expensas" en Argentina ni precios de software de administración de consorcios.

## 5. Familia y vida (escuela, carga mental, empleo, emigrar y visados)

### Takeaway
Emigrar es la categoría con más evidencia de pago en el mundo hispanohablante: revendedores de citas de extranjería (50–500 €), llamadas al Ministerio por homologación (hasta 200 €), 2,4 M de solicitudes de "ley de nietos" y unas 500.000 personas en la regularización española de 2026. En familia, la sobrecarga de apps escolares y la carga mental están bien documentadas pero compiten con herramientas genéricas; en empleo, el "ghosting" llegó a 48% en 2025.

### Cited Findings

**F01 · Sobrecarga de comunicación escolar (apps, emails, contraseñas)**
- Quién: madres y padres con hijos en edad escolar.
- Evidencia: los colegios sin plataforma unificada hacen que las familias manejen 10 a 15 apps (encuesta 2025 Cornerstone/Edsby) — [Romper](https://www.romper.com/parenting/the-hidden-back-to-school-supply-parents-cant-buy-more-bandwidth-the-rise-of-administrative-parenting); un padre o madre promedio recibe ~4 emails/día de colegio y actividades (~80/mes) [ANTIGUO 2024] — [iHeart](https://975wcos.iheart.com/alternate/amp/2024-08-29-schools-are-overwhelming-parents-with-emails); una madre desactivó notificaciones y dedica ~1 hora un par de veces por semana a revisar mensajes — [GovTech](https://www.govtech.com/education/k-12/why-some-parents-feel-overwhelmed-by-school-apps); cobertura de 2026: [Boston Globe](https://www.bostonglobe.com/2026/10/05/lifestyle/parents-schools-edtech-apps-platforms-passwords/), [dnyuz, sep-2026, "Parents are drowning in school apps"](https://dnyuz.com/2026/09/16/parents-are-drowning-in-school-apps/); los colegios creen que comunican bien y los padres no — [EdSurge](https://www.edsurge.com/news/schools-think-they-do-a-good-job-communicating-with-families-parents-disagree).
- Soluciones actuales y fallos: los distritos compran plataformas unificadas (B2B, p. ej. [Apptegy](https://www.apptegy.com/blogs/the-hidden-cost-of-app-overload-in-k12/)); del lado del padre/madre no hay un "resumen único" consolidado (juicio). Integrar muchas fuentes es técnicamente difícil.
- Puntajes: D4 · T5 · DaP3 · H3 · F3 · A4 = **22** · Idioma: EN

**F02 · Grupos de WhatsApp de madres/padres y del colegio**
- Evidencia: titular "WhatsApp: parents are drowning in school info" (Reino Unido; fecha no verificada) — [Tes](https://www.tes.com/magazine/archive/whatsapp-parents-are-drowning-school-info); en Australia, los padres tienen dificultad para poner límites cuando las alertas escolares compiten con el trabajo — [AAP](https://aapnews.aap.com.au/news/back-to-school-chaos-comes-with-mental-load-for-parents).
- Soluciones actuales y fallos: silenciar grupos y perderse información. Riesgo técnico: WhatsApp no ofrece API oficial para leer grupos personales (juicio; habría que usar reenvío a un bot o exportación de chats).
- Puntajes: D3 · T5 · DaP2 · H4 · F2 · A4 = **20** · Idioma: ES / EN (en España y LatAm el canal dominante es WhatsApp — no verificado)

**F03 · "Parentalidad administrativa": formularios, autorizaciones, pagos y fechas escolares**
- Evidencia: Romper describe "the rise of administrative parenting" como el "útil escolar" que no se puede comprar: más ancho de banda mental — [Romper](https://www.romper.com/parenting/the-hidden-back-to-school-supply-parents-cant-buy-more-bandwidth-the-rise-of-administrative-parenting).
- Soluciones actuales y fallos: calendarios familiares genéricos (juicio).
- Puntajes: D3 · T4 · DaP2 · H3 · F3 · A3 = **18** · Idioma: EN / ES

**F04 · Carga mental del hogar que recae en las madres**
- Evidencia: las madres manejan ~71% de las tareas que requieren esfuerzo mental vs. 45% de los padres (estudio EE.UU., reportado en ene-2025) — [BPS Research Digest](https://www.bps.org.uk/research-digest/mothers-report-taking-brunt-household-mental-load); en Italia, 63% de las mujeres se declara organizadora principal y las empleadas piensan en la gestión del hogar en horario laboral — [arXiv, may-2025](https://arxiv.org/html/2505.11426v1); 75% de las madres dice que ese trabajo pasa inadvertido (Her Index) — [The Bump](https://www.thebump.com/news/moms-invisible-labor-study); más de dos tercios de las madres en Europa se sienten sobrecargadas mentalmente (Make Mothers Matter, según resumen) — [Gulf News](https://gulfnews.com/amp/story/friday/the-hidden-burden-how-mental-load-impacts-working-mothers-well-being-1.500464043); ONU Mujeres LAC sobre carga mental (jul-2026) — [ONU Mujeres](https://lac.unwomen.org/en/stories/noticia/2026/07/por-que-las-mujeres-estan-agotadas-el-trabajo-de-cuidados-y-la-carga-mental).
- Soluciones actuales y fallos: apps de tareas y calendarios familiares (categoría genérica, excluida por saturada salvo un ángulo muy específico).
- Puntajes: D4 · T5 · DaP2 · H2 · F4 · A4 = **21** · Idioma: EN / ES

**F05 · Ghosting y "agujero negro" al postularse a empleos**
- Evidencia: 48% de los postulantes fue ignorado por los empleadores en 2025 (38% en 2024) — [Fortune, mar-2026](https://fortune.com/2026/03/20/job-seekers-arent-imagining-things-candidates-ghosted-by-employers-hit-three-year-high/); 81% no recibió respuesta al menos una vez en el último año (Greenhouse), en un "AI doom loop" de postulaciones masivas — [Fast Company](https://fastcompany.com/91629911/at-this-point-80-of-jobseekers-apply-and-hear-nothing).
- Soluciones actuales y fallos: rastreadores de postulaciones y auto-postulación con IA (que agravan el problema — juicio).
- Puntajes: D4 · T5 · DaP3 · H2 · F4 · A4 = **22** · Idioma: EN / ES

**F06 · Ofertas fantasma (ghost jobs)**
- Evidencia: las ofertas fantasma siguen afectando a 67% de quienes buscan empleo — [CPA Practice Advisor, abr-2026](https://www.cpapracticeadvisor.com/2026/04/30/ghost-jobs-still-haunting-67-of-job-seekers-report-finds/); mercado lleno de avisos falsos — [Fortune, ene-2025](https://dc.fortune.com/2025/01/16/job-market-rife-fake-listing-ghosting-hiring-managers); desconfianza en la contratación con IA — [Axios, ago-2026](https://www.axios.com/2026/08/21/job-seekers-ai-hiring-ghost-jobs-trust).
- Soluciones actuales y fallos: no se verificó si existen detectores de avisos viejos/reposteados.
- Puntajes: D4 · T5 · DaP2 · H3 · F3 · A4 = **21** · Idioma: EN (ES: búsqueda de empleo remoto desde LatAm — no investigado)

**F07 · Formularios de postulación largos y repetitivos**
- Evidencia: 57% abandonó una postulación a mitad de camino por requisitos complicados o lentos (encuesta LiveCareer, según resumen) — [HR Dive](https://www.hrdive.com/news/ai-barriers-complex-application-processes-lead-to-job-search-burnout/807661/).
- Soluciones actuales y fallos: extensiones de autocompletado (no verificadas).
- Puntajes: D3 · T5 · DaP2 · H2 · F4 · A4 = **20** · Idioma: EN / ES

**E01 · Citas de extranjería acaparadas por bots y revendidas (España)**
- Descripción: migrantes que no consiguen cita para trámites de residencia y pagan a revendedores o son estafados.
- Quién: migrantes en España (muchos latinoamericanos), sus familias y gestorías.
- Evidencia: la Policía desmanteló redes que bloqueaban el sistema de citas con bots que cambiaban de IP y revendían citas gratuitas — [Ministerio del Interior](https://www.interior.gob.es/opencms/es/detalle/articulo/La-Policia-Nacional-desmantela-un-entramado-que-bloqueaba-el-sistema-de-citas-online-de-extranjeria-mediante-un-bot-informatico/); otra red con ganancias estimadas de 9.000 €/mes por integrante (nov-2024, [ANTIGUO]; atribución exacta a este comunicado no verificada) — [Interior](https://www.interior.gob.es/opencms/es/detalle/articulo/La-Policia-Nacional-desarticula-un-grupo-criminal-dedicado-a-la-venta-fraudulenta-de-citas-de-extranjeria-mediante-bots/); en Valencia se cobraban 50–90 € por citas que no existían — [Interior](https://www.interior.gob.es/opencms/gl/detalle/articulo/La-Policia-Nacional-desarticula-un-grupo-criminal-dedicado-a-estafar-con-la-venta-de-citas-falsas-para-tramites-de-extranjeria/); Interior reconoció el colapso de la web por el mercado negro — [Vozpópuli](https://www.vozpopuli.com/espana/politica/interior-reconoce-el-colapso-en-la-web-de-extranjeria-por-el-mercado-negro-de-citas.html); la Fiscalía consideró que, al pagar voluntariamente, la reventa en sí no sería estafa — [Congreso](https://www.congreso.es/entradap/l15p/e11/e_0110624_n_000.pdf); el mercado negro sigue en TikTok — [Antinodo](https://antinodo.substack.com/p/el-mercado-negro-de-citas-para-extranjeria).
- Soluciones actuales y fallos: refrescar la web, gestorías/abogados, revendedores. El problema de fondo (escasez de citas) no se resuelve legalmente con software; sí la preparación del expediente (juicio).
- Puntajes: D5 · T4 · DaP4 · H2 · F3 · A4 = **22** · Idioma: ES

**E02 · Preparar el expediente de la regularización extraordinaria (España, 2026)**
- Evidencia: la regularización "dispara un mercado negro de citas que convierte en negocio un trámite gratuito", con precios de hasta 500 € — [Qué!, abr-2026](https://www.que.es/2026/04/22/regularizacion-extranjeros-mercado-negro/); caos de citas ante ~500.000 posibles beneficiarios; sistemas con códigos personalizados anunciados sin fecha — [Euro Weekly News, abr-2026](https://euroweeklynews.com/2026/04/03/spanish-residency-appointments-chaos-con-artists-call-into-question-government-preparedness-ahead-of-500000).
- Soluciones actuales y fallos: ONGs (gratis pero saturadas), abogados, revendedores. Riesgo: ventana temporal limitada.
- Puntajes: D5 · T4 · DaP3 · H3 · F4 · A4 = **23** · Idioma: ES

**E03 · Homologación de títulos universitarios: expedientes incompletos y años de espera (España)**
- Evidencia: el Tribunal de Cuentas (nov-2025) señala "deficiencias estructurales y operativas que provocan retrasos sistemáticos" por encima del plazo de 6 meses — [Infobae](https://www.infobae.com/espana/2025/11/30/el-tribunal-de-cuentas-propone-que-los-extranjeros-puedan-trabajar-sin-homologar-su-titulo-cuando-tengan-experiencia/); el Ministerio resolvió 85.564 expedientes en 2025 vs. 39.975 en 2024 y redujo 57% los pendientes — [Ministerio de Ciencia, abr-2026](https://www.ciencia.gob.es/Noticias/2026/abril/Morant-presenta-informe-homologaciones-2025.html); la plataforma Homologación Justa Ya afirma que 91% de 650+ expedientes seguían atascados y que el Ministerio atribuye 50% de los retrasos a solicitudes incompletas (afirmaciones de una plataforma reivindicativa; fuente exacta no verificada, ver [Artículo14, jun-2026](https://www.articulo14.es/economia/la-homologacion-de-los-titulos-universitarios-extranjeros-se-complica-en-pleno-proceso-de-regularizacion-20260605.html)); titular "Hasta 200 euros por una llamada con el Ministerio: homologantes de títulos denuncian la reventa de citas" — [Valencia Plaza](https://valenciaplaza.com/valenciaplaza/educacion/hasta-200-euros-por-una-llamada-con-el-ministerio-homologantes-de-titulos-denuncian-la-reventa-de-citas); nuevo real decreto en nov-2026 — [Ministerio](https://www.ciencia.gob.es/Noticias/2026/noviembre/nuevo-real-decreto-homologaciones.htm).
- Soluciones actuales y fallos: gestorías especializadas, abogados de extranjería; el solicitante no sabe qué documentación exacta (apostillas, traducciones juradas, programas de asignaturas) necesita su caso (juicio).
- Puntajes: D4 · T3 · DaP4 · H3 · F4 · A4 = **22** · Idioma: ES

**E04 · Médicos y sanitarios extranjeros que homologan para trabajar en España**
- Evidencia: el Gobierno validó 65.000 títulos extranjeros en un año, 30.000 de ellos de médicos — [El Cronista](https://www.cronista.com/espana/actualidad-es/confirmado-por-educacion-el-gobierno-valida-65000-titulos-extranjeros-en-un-ano-30000-son-de-medicos/); plan para duplicar las homologaciones médicas (feb-2025) — [Redacción Médica](https://www.redaccionmedica.com/politica/20250206/morant-anuncia-un-plan-para-duplicar-homologaciones-medicas-en/239276_0.amp.html).
- Soluciones actuales y fallos: igual que E03; segmento profesional con ingresos altos y comunidades online activas (juicio).
- Puntajes: D4 · T3 · DaP4 · H3 · F4 · A4 = **22** · Idioma: ES

**E05 · "Ley de nietos": seguimiento del expediente y pasos posteriores (nacionalidad española)**
- Descripción: millones de descendientes ya solicitaron (plazo cerrado el 22-oct-2025) y ahora esperan resolución, inscripción y documentos.
- Quién: descendientes de españoles en Argentina, Cuba, México, Venezuela, Uruguay, Brasil, etc.
- Evidencia: plazo vencido el 22-oct-2025 sin prórroga — [El Cronista](https://www.cronista.com/espana/actualidad-es/se-termina-la-ley-de-nietos-hasta-cuando-puedes-presentar-los-papeles-para-obtener-la-ciudadania-espanola); más de 2,4 M de solicitudes (otro artículo habla de 2.622.450) — [El Español, abr-2026](https://www.elespanol.com/espana/politica/20260429/albares-anuncia-millones-pedido-nacionalidad-espanola-ley-nietos/1003744227762_0.html), [El Español, jun-2026](https://www.elespanol.com/espana/politica/20260622/ley-nietos-fabrica-votantes-mes-proximas-generales-censo-crecido/1003744291818_0.html); 462.815 peticiones en los cinco consulados de Argentina (según resumen) — [Los Andes, dic-2025](https://www.losandes.com.ar/sociedad/un-millon-argentinos-descendientes-espanoles-buscan-la-nacionalidad-consulados-y-pagina-web-colapsadas-n5972118); 645.052 IDU registrados en Buenos Aires — [ESdiario](https://www.esdiario.com/nacional/261001/199160/coladero-ley-nietos-buenos-aires-sigue-tramitando-cientos-miles-nacionalidades-vencer-plazo.html); en La Habana y São Paulo la cita puede tardar más de un año (proyecciones de "décadas" en medios sensacionalistas) — [Directorio Cubano](https://www.directoriocubano.info/actualidad/colapso-total-en-consulados-la-ciudadania-espanola-por-la-ley-de-nietos-podria-tardar-decadas/); el Gobierno duplicó contratos en consulados (titular) — [El Español, jul-2026](https://www.elespanol.com/espana/politica/20260701/gobierno-duplica-numero-contratos-consulados-tramitar-ley-nietos/1003744305695_0.amp.html).
- Soluciones actuales y fallos: grupos de Facebook, gestores de ciudadanía, páginas de consulados colapsadas.
- Puntajes: D4 · T5 · DaP3 · H3 · F4 · A4 = **23** · Idioma: ES

**E06 · Nuevos españoles en el exterior: colapso consular para pasaporte, inscripción y voto**
- Evidencia: titular "Colapso en los consulados tras acatar la Junta Electoral el fallo del Supremo" (sep-2026) — [Artículo14](https://www.articulo14.es/politica/colapso-en-los-consulados-tras-acatar-la-junta-electoral-el-fallo-del-supremo-20260915.html); "La ley de nietos fabrica votantes… censo crecido" — [El Español, jun-2026](https://www.elespanol.com/espana/politica/20260622/ley-nietos-fabrica-votantes-mes-proximas-generales-censo-crecido/1003744291818_0.html) (evidencia basada sobre todo en titulares).
- Puntajes: D3 · T4 · DaP2 · H3 · F4 · A4 = **20** · Idioma: ES

**E07 · Citas de visado Schengen acaparadas por bots**
- Evidencia: bots que toman citas en segundos y brokers que las revenden a 300–500 €, hasta 1.000 € las urgentes (Turquía) — [FTN News](https://ftnnews.com/travel-news/news-from-turkey/turkeys-schengen-visa-crisis-deepens-as-black-market-slots-reach-1000-euros/); VFS Global culpa a los bots de una "limitación falsa o forzada" — [Gulf News](https://gulfnews.com/business/tourism/ai-visa-bots-are-forcing-uae-travellers-to-pay-for-free-schengen-visa-appointments-1.500546188); el Ministerio de Comercio turco investiga la reventa — [Hürriyet Daily News](https://www.hurriyetdailynews.com/ministry-investigates-bot-driven-resale-of-schengen-visa-appointments-222893); citas llenas para el verano 2026 — [Wego](https://blog.wego.com/schengen-visa-appointment-2026/).
- Soluciones actuales y fallos: agencias de viaje y revendedores; resolverlo con bots es zona gris.
- Puntajes: D4 · T4 · DaP4 · H2 · F2 · A3 = **19** · Idioma: EN (ES solo para países latinoamericanos que necesitan visado — no verificado)

### Inferences
- Los trámites migratorios España–LatAm (E01–E06) son el bloque con **mayor evidencia de pago real** de toda la investigación (revendedores, gestorías, llamadas pagadas), son casi exclusivos del público hispanohablante y el fundador (hispanohablante, migrante o con conocidos en esa situación) tiene ventaja de acceso. Riesgo: cambian por decisiones políticas (ventanas que abren y cierran) y no se puede "vender la cita"; hay que vender preparación, seguimiento y tranquilidad.
- La afirmación de que 50% de los retrasos de homologación vienen de expedientes incompletos (si se confirma) es el mejor argumento de venta para una herramienta de "expediente completo a la primera".
- En familia, F01/F02 tienen dolor y tamaño, pero el valor depende de integraciones técnicamente difíciles (apps escolares cerradas, WhatsApp sin API para grupos personales).

### Gaps
- **No investigados por falta de presupuesto de búsqueda:** cuidado de mascotas, planificación de bodas/eventos, planificación de viajes, aprender idiomas para emigrar (exámenes DELE/B1/B2, alemán para sanitarios), mudanzas, compañeros de piso, búsqueda de empleo remoto desde LatAm.
- No se encontraron cifras de cuánto cobran las gestorías por homologación o por ciudadanía por "ley de nietos".
- No se verificó qué países latinoamericanos necesitan visado Schengen ni el volumen de esa demanda.

## 6. ¿Dónde hay disposición a pagar clara y dónde el público hispanohablante está desatendido?

### Takeaway
La disposición a pagar más clara aparece cuando hay un trámite obligatorio con plazo y dinero en juego, y sobre todo en migración: la gente paga 50–500 € por citas de extranjería, hasta 200 € por una llamada al Ministerio, 99 € por una cita del SEPE y 300–1.000 € por citas Schengen. El público hispanohablante está desatendido en la burocracia sanitaria latinoamericana (CO, CL, AR), en los trámites España–LatAm y en el cuidado de mayores en español. Está bien servido en la renta española y en las apps de comunidad de vecinos.

### Cited Findings
- Pago a revendedores de citas de extranjería: 50–90 € (estafa en Valencia) — [Interior](https://www.interior.gob.es/opencms/gl/detalle/articulo/La-Policia-Nacional-desarticula-un-grupo-criminal-dedicado-a-estafar-con-la-venta-de-citas-falsas-para-tramites-de-extranjeria/); hasta 500 € en 2026 — [Qué!](https://www.que.es/2026/04/22/regularizacion-extranjeros-mercado-negro/).
- Pago por citas del SEPE: 99 € — [Genbeta](https://www.genbeta.com/laboral/para-no-perder-su-prestacion-cada-vez-desempleados-recurren-a-venta-ilegal-citas-sepe-les-sale-99-euros).
- Pago por una llamada con el Ministerio (homologación): hasta 200 € — [Valencia Plaza](https://valenciaplaza.com/valenciaplaza/educacion/hasta-200-euros-por-una-llamada-con-el-ministerio-homologantes-de-titulos-denuncian-la-reventa-de-citas).
- Pago por citas Schengen: 300–1.000 € — [FTN News](https://ftnnews.com/travel-news/news-from-turkey/turkeys-schengen-visa-crisis-deepens-as-black-market-slots-reach-1000-euros/).
- Pago a gestorías por la renta: desde 50–70 € — [Veritas Gestión](https://veritasgestion.com/gestoria/declaracion-renta-hacienda/).
- En EE.UU., quienes disputan facturas o denegaciones logran reducirlas en 38–50% de los casos, lo que sostiene modelos de cobro por resultado — [AJMC](https://ajmc.com/view/survey-exposes-pervasive-billing-errors-aggressive-tactics-in-us-health-insurance); [Commonwealth Fund](https://www.commonwealthfund.org/publications/surveys/2026/jun/how-health-insurance-coverage-denials-affect-americans-2025-affordability-survey).
- Señal contraria (DaP baja): Splitwise tuvo que limitar la versión gratis y los usuarios migran a alternativas gratuitas en lugar de pagar — [Trustpilot](https://au.trustpilot.com/review/splitwise.com).
- Mercado hispanohablante ya servido: apps de comunidad de vecinos (VillageHub, VecinApp, Plusvecinos, TucomunidApp) — [Diari de Tarragona](https://www.diaridetarragona.com/economia/262620/adios-grupos-whatsapp-villagehub-revoluciona-administracion-fincas.html); renta en España (gestorías, TaxDown) — [TaxDown](https://taxdown.es/pl/test-modulo-bruno); comparador de prepagas en Argentina — [Mercado](https://mercado.com.ar/economia-y-politica/miobrasocial-com-ar-midio-brecha-entre-percepcion-y-subas-oficiales-de-prepagas-en-2025); pasaporte mexicano con WhatsApp oficial — [Claro Sports](https://www.clarosports.com/actualidad/como-sacar-cita-para-renovar-tu-pasaporte-por-whatsapp-numero-oficial-y-costos-2025/).
- Inglés con mucha oferta: apps de coordinación de cuidado de mayores (CircleCare, Caily, Caregiver Planner, ClanCare, Caring Village) — [CircleCare](https://apps.apple.com/app/id6757629684); [Caring Village](https://caringvillage.com/blog/care-coordination/coordinate-care-for-aging-parent/).

### Inferences

**Patrones de disposición a pagar (juicio):**
1. **Lo más fuerte:** trámites obligatorios con fecha límite y consecuencias económicas o migratorias (perder la prestación, la residencia, el trabajo como médico). Aquí la gente ya paga, incluso en el mercado negro.
2. **Medio:** recuperar dinero propio retenido (fianza, saldo a favor del SAT, facturas médicas): el valor es concreto y permite cobrar una comisión por resultado.
3. **Bajo:** optimizaciones difusas (suscripciones, presupuesto, mantenimiento, gastos compartidos): mucho tamaño, poca DaP y competencia gratuita.

**Dónde el hispanohablante está desatendido frente al angloparlante (juicio basado en lo encontrado):**
- La burocracia sanitaria LatAm (tutelas/PQR, licencias médicas, PAMI/prepagas) no tiene equivalentes de las herramientas de "patient advocacy" que existen en EE.UU.
- El cuidado de mayores: oferta abundante en inglés y ninguna app en español en los resultados (sin búsqueda específica en español; a confirmar).
- Los trámites migratorios España–LatAm son un mercado propio del español, sin equivalente anglosajón directo.

**Tabla resumen de puntajes (61 problemas; D, T, DaP, H, F, A; total /30):**

| ID | Problema | D | T | DaP | H | F | A | Total | Idioma |
|---|---|---|---|---|---|---|---|---|---|
| B01 | Citas SEPE revendidas | 4 | 3 | 3 | 2 | 3 | 3 | 18 | ES |
| B02 | Citas DGT acaparadas | 3 | 3 | 3 | 2 | 3 | 3 | 17 | ES |
| B03 | Notificaciones DEV que caducan | 3 | 4 | 2 | 3 | 3 | 3 | 18 | ES |
| B04 | Pasaporte MX y gestores | 2 | 4 | 2 | 1 | 3 | 3 | 15 | ES |
| B05 | Revisar borrador de la Renta | 3 | 5 | 4 | 1 | 3 | 3 | 19 | ES |
| B06 | Rentas del extranjero en IRPF | 4 | 3 | 4 | 3 | 3 | 4 | 21 | ES |
| B07 | Ganancias patrimoniales | 3 | 3 | 4 | 3 | 3 | 3 | 19 | ES |
| B08 | Devoluciones SAT rechazadas | 4 | 4 | 3 | 3 | 3 | 4 | 21 | ES |
| B09 | CFDI deducibles durante el año | 3 | 4 | 2 | 3 | 4 | 3 | 19 | ES |
| B10 | Suscripciones no usadas | 2 | 5 | 2 | 1 | 4 | 3 | 17 | Ambos |
| B11 | Free trials olvidados | 2 | 5 | 1 | 2 | 4 | 3 | 17 | Ambos |
| B12 | Cancelaciones con trabas (EE.UU.) | 3 | 5 | 2 | 2 | 3 | 3 | 18 | EN |
| B13 | Bajas de gimnasio (ES) | 3 | 4 | 2 | 3 | 4 | 3 | 19 | ES |
| B14 | Bajas telefonía/seguros (ES) | 3 | 4 | 2 | 3 | 4 | 3 | 19 | ES |
| B15 | Plazos de devolución vencidos | 2 | 5 | 1 | 3 | 4 | 3 | 18 | Ambos |
| B16 | Garantías y comprobantes | 3 | 4 | 2 | 3 | 4 | 3 | 19 | Ambos |
| B17 | Conserjería de life admin | 3 | 5 | 3 | 3 | 3 | 3 | 20 | Ambos |
| S01 | Coordinar cuidado entre hermanos | 5 | 5 | 3 | 3 | 4 | 3 | 23 | EN/ES |
| S02 | Medicación de mayores | 4 | 5 | 2 | 2 | 4 | 3 | 20 | Ambos |
| S03 | Carga económica del cuidador | 4 | 5 | 2 | 3 | 3 | 3 | 20 | EN |
| S04 | Cobrar como cuidador familiar (EE.UU.) | 4 | 4 | 3 | 3 | 3 | 3 | 20 | EN |
| S05 | Generación sándwich | 4 | 4 | 2 | 3 | 3 | 3 | 19 | Ambos |
| S06 | Respiro del cuidador | 4 | 4 | 3 | 3 | 2 | 3 | 19 | Ambos |
| S07 | Errores en facturas médicas (EE.UU.) | 5 | 5 | 4 | 2 | 3 | 2 | 21 | EN |
| S08 | Denegaciones/autorizaciones (EE.UU.) | 5 | 4 | 4 | 3 | 3 | 2 | 21 | EN |
| S09 | Deuda médica (EE.UU.) | 5 | 4 | 3 | 3 | 3 | 2 | 20 | EN |
| S10 | Turnos con especialistas en prepagas (AR) | 4 | 4 | 3 | 4 | 2 | 4 | 21 | ES |
| S11 | PAMI: acceso a especialistas | 4 | 4 | 2 | 4 | 3 | 3 | 20 | ES |
| S12 | PAMI: gastos no cubiertos | 4 | 4 | 2 | 4 | 3 | 3 | 20 | ES |
| S13 | Elegir/cambiar prepaga | 3 | 4 | 2 | 2 | 4 | 4 | 19 | ES |
| S14 | Turnos en hospital público (AR) | 4 | 4 | 1 | 4 | 3 | 2 | 18 | ES |
| S15 | PQR/tutelas de salud (CO) | 5 | 5 | 3 | 3 | 4 | 4 | 24 | ES |
| S16 | Medicamentos pendientes EPS (CO) | 5 | 4 | 2 | 4 | 3 | 4 | 22 | ES |
| S17 | Desacatos de tutelas (CO) | 4 | 2 | 3 | 4 | 3 | 3 | 19 | ES |
| S18 | Licencias médicas rechazadas (CL) | 5 | 4 | 3 | 4 | 4 | 3 | 23 | ES |
| M01 | Presupuesto bimonetario con inflación | 3 | 5 | 2 | 3 | 4 | 4 | 21 | ES |
| M02 | Ahorro en USD con reglas cambiantes | 3 | 5 | 2 | 2 | 4 | 4 | 20 | ES |
| M03 | Comparar precios de súper | 3 | 5 | 1 | 2 | 3 | 4 | 18 | ES |
| M04 | Dividir gastos compartidos | 2 | 5 | 2 | 2 | 5 | 4 | 20 | Ambos |
| V01 | Fianza no devuelta | 4 | 4 | 3 | 4 | 5 | 4 | 24 | ES |
| V02 | Estafas de alquiler | 5 | 4 | 3 | 4 | 4 | 4 | 24 | ES |
| V03 | Mantenimiento postergado | 3 | 5 | 2 | 2 | 4 | 3 | 19 | EN |
| V04 | Tareas olvidadas/póliza | 2 | 4 | 1 | 2 | 5 | 3 | 17 | EN |
| V05 | WhatsApp de la comunidad de vecinos | 2 | 4 | 1 | 1 | 4 | 2 | 14 | ES |
| V06 | Morosidad en consorcios | 3 | 3 | 3 | 3 | 4 | 3 | 19 | ES |
| V07 | Auditoría de expensas (AR) | 4 | 4 | 2 | 4 | 4 | 4 | 22 | ES |
| V08 | Expensas: inquilino vs. dueño | 3 | 4 | 1 | 3 | 5 | 3 | 19 | ES |
| F01 | Sobrecarga de apps/emails escolares | 4 | 5 | 3 | 3 | 3 | 4 | 22 | EN |
| F02 | Grupos de WhatsApp escolares | 3 | 5 | 2 | 4 | 2 | 4 | 20 | ES/EN |
| F03 | Parentalidad administrativa | 3 | 4 | 2 | 3 | 3 | 3 | 18 | Ambos |
| F04 | Carga mental del hogar | 4 | 5 | 2 | 2 | 4 | 4 | 21 | Ambos |
| F05 | Ghosting en postulaciones | 4 | 5 | 3 | 2 | 4 | 4 | 22 | Ambos |
| F06 | Ofertas fantasma | 4 | 5 | 2 | 3 | 3 | 4 | 21 | EN |
| F07 | Formularios de postulación repetitivos | 3 | 5 | 2 | 2 | 4 | 4 | 20 | Ambos |
| E01 | Citas de extranjería revendidas | 5 | 4 | 4 | 2 | 3 | 4 | 22 | ES |
| E02 | Expediente de la regularización 2026 | 5 | 4 | 3 | 3 | 4 | 4 | 23 | ES |
| E03 | Homologación de títulos | 4 | 3 | 4 | 3 | 4 | 4 | 22 | ES |
| E04 | Homologación de sanitarios | 4 | 3 | 4 | 3 | 4 | 4 | 22 | ES |
| E05 | Ley de nietos: seguimiento | 4 | 5 | 3 | 3 | 4 | 4 | 23 | ES |
| E06 | Nuevos españoles: consulados | 3 | 4 | 2 | 3 | 4 | 4 | 20 | ES |
| E07 | Citas Schengen revendidas | 4 | 4 | 4 | 2 | 2 | 3 | 19 | EN |

### Top 10 problemas de esta área (con criterio para un fundador hispanohablante, solo, con poco capital)

1. **V02 · Estafas con anuncios de alquiler falsos (España)** — Dolor agudo con dinero en juego y un momento de compra claro (antes de pagar la señal); un verificador de anuncio y anunciante (búsqueda inversa de fotos, nota simple, señales de riesgo) se construye en semanas.
2. **V01 · Fianza no devuelta (España, luego LatAm)** — Inventario fechado al entrar + reclamación automática con cálculo de intereses (reforma de 2026, a verificar): producto simple, legal y con valor medible en euros; combina con V02 en un "kit del inquilino".
3. **E02 + E01 · Expediente "listo a la primera" para extranjería/regularización (España)** — La mayor evidencia de pago de toda la investigación (revendedores de 50–500 €); vender preparación y seguimiento, nunca la cita, para quedarse del lado legal.
4. **E03 + E04 · Homologación de títulos (especialmente sanitarios)** — Profesionales con ingresos altos, esperas de meses, expedientes incompletos como causa declarada de retrasos y comunidades online fáciles de encontrar.
5. **E05 · Ley de nietos: seguimiento del expediente y pasos posteriores** — Más de 2,4 M de solicitantes hispanohablantes con incertidumbre durante años; un rastreador + guía de "qué sigue" (inscripción, DNI, pasaporte) tiene un alcance enorme vía grupos de Facebook y WhatsApp.
6. **S18 · Licencias médicas rechazadas o demoradas (Chile)** — Trabajadores meses sin sueldo frente a un trámite de apelación complejo (COMPIN/SUSESO); flujo documental repetible y sin herramientas para el trabajador.
7. **S15 (+ S16) · PQR y tutelas de salud en Colombia** — 312.500 tutelas y ~2 M de PQR por año, con plazos claros; un asistente de escritos para presentación propia + seguimiento de medicamentos pendientes. Validar con un abogado el límite legal.
8. **V07 · Auditor de expensas (Argentina)** — Expensas de ~250.000 $ en CABA, desconfianza en los administradores y obligación de 2026 de enviar comprobantes: una IA que lee la liquidación y señala anomalías no parece existir; se le puede vender al consejo de propietarios.
9. **S01 · Coordinación familiar del cuidado de padres mayores, en español y con WhatsApp primero** — Dolor 5 y tamaño 5; en inglés el mercado se llena, pero en español no apareció oferta (a confirmar). La cuña: no obligar a cada hermano a instalar una app.
10. **B08 · Devoluciones del SAT rechazadas (México)** — Más de 3,3 M de contribuyentes sin devolución en 2026 y causas diagnosticables (CLABE, CFDI, diferencias de ingresos); un "diagnóstico + guía de complementaria" con cobro por éxito sobre el saldo recuperado.

### Gaps
- Las puntuaciones son juicios propios basados en evidencia parcial (sobre todo resúmenes de búsqueda); conviene validar cada top 10 con entrevistas a usuarios y búsquedas de competidores en español antes de elegir.
- No se pudo medir el volumen de búsqueda (Google Trends) ni leer Reddit, Forocoches o reseñas de apps directamente; tampoco se verificaron precios de gestorías de homologación, ciudadanía o extranjería.
- Categorías pedidas y no cubiertas (sin presupuesto de búsqueda): mascotas, bodas/eventos, viajes, idiomas para emigrar, mudanzas, compañeros de piso, salud mental, enfermedades crónicas y papeleo de remesas.
- Para ampliar esta investigación, la red de la sesión debería permitir aarp.org, apps.apple.com, que.es, milenio.com, iprofesional.com y valenciaplaza.com (fallaron al abrirse), y habría que pedir más búsquedas en un turno nuevo.
