# Problemas operativos sin resolver de pymes y oficios en mercados hispanohablantes (Latinoamérica y España)

**Nota metodológica (leer primero).** En esta sesión hice 23 búsquedas web antes de quedarme sin búsquedas: el límite de la sesión se comparte con otros agentes. Tampoco pude descargar ninguna página completa. WebFetch falló en todos los dominios que probé (mercado.com.ar, iprofesional.com, elcontribuyente.mx, emprendedores.es, capterra.com, ambito.com, perfil.com, forbesargentina.com) porque esos dominios no están permitidos en la red de la sesión. Por eso **toda la evidencia sale de los extractos y resúmenes del buscador**, no de lecturas completas. Las frases entre comillas son extractos tal como los devolvió el buscador y conviene verificarlas antes de citarlas en público. Para algunas notas solo tengo el titular, y lo indico. Las búsquedas que no llegué a hacer (institutos de idiomas, seguros, estudios jurídicos, logística, DIAN Colombia, SII Chile, precios de la API de WhatsApp, registro horario en España) aparecen en la sección **Gaps** como "candidatos sin evidencia verificada".

**Niveles de evidencia de cada problema:**
- **A** = prensa, organismo, encuesta o queja directa de usuarios de 2025 o 2026.
- **B** = material de un proveedor o blog comercial (prueba que existe un mercado, pero está sesgado), o fuente anterior a 2025 o sin fecha clara.
- **C** = sin evidencia verificada en esta sesión. Estos problemas solo aparecen en Gaps.

**Puntajes del 1 al 5.** Son una estimación subjetiva mía, no datos:
- **D**: Dolor
- **T**: Tamaño (cuántos negocios lo sufren y con qué frecuencia)
- **P**: Disposición a pagar
- **H**: Hueco en el mercado (5 = no existe una buena solución)
- **F**: Facilidad para construir (5 = una persona con IA hace el MVP en semanas)
- **A**: Acceso a clientes (5 = compradores fáciles de alcanzar)
- **Σ**: suma de los seis, sobre 30.

---

## 1. Salud y bienestar (consultorios, kinesiología, psicología, odontología, veterinarias, peluquerías y barberías, gimnasios)

### Takeaway
El dolor más fuerte y con menos soluciones está en el **cobro a obras sociales y prepagas en Argentina**. Los prestadores individuales (kinesiólogos, psicólogos, terapeutas de discapacidad) atienden, esperan entre 4 y 5 meses para cobrar y lidian con autorizaciones, portales distintos y aranceles desactualizados. Lo que existe es la intermediación de colegios y círculos, más planillas. En cambio, los **recordatorios de turnos y la reducción de ausencias** son un dolor real pero una categoría ya saturada: AgendaPro, Booksy, Treatwell, Medesk, Cliengo, Wati y otros. En México el punto de fricción es el **CFDI 4.0 para honorarios médicos**: el paciente puede perder la deducción si la factura sale mal, y además hay que separar lo que paga la aseguradora del copago del paciente.

### Cited Findings

**[S1] Ausentismo a turnos (no-shows) en consultorios privados.** Países: AR, con el mismo patrón en MX, CO y ES. Quién lo sufre: médicos, odontólogos, kinesiólogos y psicólogos independientes. Evidencia: A/B.
- Una nota comercial patrocinada en Perfil sitúa el ausentismo en Argentina **hasta en el 30% de los turnos** de consultorios externos — [Perfil (contenido comercial)](https://perfil.com/comercial/como-reducir-las-esperas-medicas-en-argentina-la-estrategia-para-recuperar-un-21-de-consultas-aigpU8h2WeYW)
- Medesk cita un artículo de BMC Health Services Research según el cual las ausencias pueden costar **hasta el 14% de los ingresos mensuales** de un consultorio privado. No pude confirmar en cuál de los artículos de su blog aparece la cita — [Medesk blog](https://www.medesk.net/es/blog/recordatorios-automaticos-de-citas/)
- Cliengo afirma que los recordatorios automáticos bajan el ausentismo al 8–12%. Es marketing sin metodología publicada — [Cliengo](https://guiawabusiness.cliengo.com/recordatorios-turnos-whatsapp)
- Wati advierte que el consultorio debe minimizar los datos sensibles en cada mensaje de WhatsApp para cumplir la normativa de protección de datos (Ley 25.326 en Argentina) — [Wati AR](https://www.wati.io/geo-argentina-es/automatiza-los-turnos-clinicos-por-whatsapp-sin-perder-el-cont.md)
- Coderhouse recomienda empezar por el flujo de confirmación y recordatorio con herramientas sin código (Zapier, Make, n8n). Eso indica que muchos consultorios lo arman por su cuenta — [Coderhouse](https://www.coderhouse.com/coderlibrary/ia-para-odontologos-consultorios-automatizar-turnos)
- Una tesis de MBA de la UdeSA propone "MedicalReminder", con recordatorios por WhatsApp integrados al sistema de turnos — [UdeSA](https://repositorio.udesa.edu.ar/jspui/bitstream/10908/23888/1/%5bP%5d%5bW%5d%20MBA%20S.%20Benedetti%2c%20Mar%c3%ada%20Josefina.pdf)
- Soluciones actuales: AgendaPro, Medesk, Cliengo, Wati, Doctoralia y automatizaciones caseras. **Por qué fallan:** el hueco es pequeño. El margen está en el precio para profesionales individuales y en la confirmación con cobro de seña, no en el recordatorio en sí (inferencia).
- Puntaje: D4 · T5 · P3 · H2 · F5 · A4 → **Σ 23**

**[S2] Atrasos de 4 a 5 meses en el cobro a obras sociales y falta de seguimiento de lo adeudado por cada una.** País: AR. Quién: kinesiólogos, psicólogos, terapeutas y transportistas de pacientes con discapacidad que facturan a IOMA, OSEP, PAMI y obras sociales provinciales. Evidencia: A.
- Mayo de 2025, Mendoza: prestadores denuncian que algunas obras sociales no les pagan desde enero y que siguen atendiendo casi sin cobrar — [Los Andes](https://www.losandes.com.ar/sociedad/prestadores-salud-aconcagua-radio-trabajamos-cobrar-vocacion-pero-ya-es-insostenible-n5949911)
- Titular: "Atender en diciembre y cobrar en mayo: los psicólogos van al paro por la cadena de deudas de IOMA". Fecha no verificada — [Perfil](https://www.perfil.com/noticias/politica/atender-en-diciembre-y-cobrar-en-mayo-los-psicologos-van-al-paro-por-la-cadena-de-deudas-de-ioma.phtml)
- El colegio de kinesiólogos de la provincia de Buenos Aires señala que IOMA pagaba $1288 por sesión sin aumentos desde octubre de 2023. La fecha de la nota probablemente sea 2024 — [La Capital MdP](https://www.lacapitalmdp.com/kinesiologos-piden-el-pago-urgente-y-la-actualizacion-de-honorarios-a-ioma-y-obras-sociales/)
- En Mendoza, OSEP paga aproximadamente un tercio del valor ético sugerido de la sesión — [Unidiversidad](https://www.unidiversidad.com.ar/kinesiologos-reclaman-a-osep-que-regularice-y-actualice-los-pagos-por-las-prestaciones)
- Noviembre de 2026 (titular): preocupación en Catamarca por el retraso en los pagos a prestadores de discapacidad. Confirma que el problema sigue vigente — [El Ancasti](https://www.elancasti.com.ar/edicion-impresa/preocupacion-el-retraso-prestadores-discapacidad-n506617)
- El colegio de kinesiólogos de Catamarca dice que PAMI lleva más de cuatro años sin prestar servicios formales a través de la entidad, por falta de pago y un conflicto judicial — [El Ancasti](https://www.elancasti.com.ar/informacion-general/kinesiologos-lamentan-que-pami-no-preste-servicios-formal-hace-anos-n612982/amp)
- Soluciones actuales: presentación a través de colegios y círculos, planillas y sistemas de gestión pensados para clínicas. **Por qué fallan:** ningún software resuelve que el financiador pague tarde. Sí puede resolver la parte que hoy no gestiona nadie: qué se facturó, qué se debitó, qué está pendiente con cada obra social, la antigüedad de la deuda, la proyección de caja y los reclamos formales (inferencia).
- Puntaje: D5 · T4 · P3 · H4 · F3 · A4 → **Σ 23**

**[S3] Autorizaciones previas de terapias (discapacidad o rehabilitación) que vencen o se demoran y frenan la atención y la facturación.** País: AR. Evidencia: A.
- Abril de 2025, Rosario: "suelen haber grandes demoras y desfasaje entre las autorizaciones de los trabajos y la facturación de los mismos". Además, las obras sociales interrumpen la prestación hasta tener la autorización en mano — [La Capital](https://www.lacapital.com.ar/la-ciudad/discapacidad-malestar-pacientes-y-prestadores-las-obras-sociales-deudas-millonarias-n10190827.html)
- Soluciones actuales: carpetas en papel, mails y el portal de cada obra social. No encontré un producto especializado en controlar vencimientos de autorizaciones por paciente (gap).
- Puntaje: D5 · T3 · P3 · H4 · F3 · A4 → **Σ 22**

**[S4] Cobro de "plus" o copago al paciente por aranceles desactualizados.** País: AR, sobre todo Córdoba y San Juan. Evidencia: A/B.
- Febrero de 2025: los kinesiólogos de San Juan deciden cobrar un plus a todas las obras sociales por el desfase con el valor ético de $13.900 — [Diario de Cuyo](https://www.diariodecuyo.com.ar/sanjuan/kinesiologos-sanjuaninos-se-ponen-firmes-aseguran-que-van-a-cobrar-plus-a-todas-las-obras-sociales-1706097.html)
- Titulares en Córdoba: "Copagos en salud, un laberinto sin salida" y "con la suba del dólar... los profesionales de la salud reactivan los copagos". Las fechas no son claras — [La Voz](https://grupoclarin-la-voz-prod.cdn.arcpublishing.com/ciudadanos/copagos-en-salud-un-laberinto-sin-salida); [La Voz](https://grupoclarin-la-voz-prod.cdn.arcpublishing.com/ciudadanos/con-la-suba-del-dolar-y-el-aumento-de-la-inflacion-los-profesionales-de-la-salud-reactivan-los-copagos)
- Necesidad que deduzco: cobrar el plus con un link o QR, emitir el comprobante, informar al paciente de antemano y llevar la conciliación (inferencia).
- Puntaje: D3 · T4 · P2 · H3 · F5 · A4 → **Σ 21**

**[S5] Carga de la facturación en el portal o proforma de cada obra social.** País: AR. Evidencia: B (documentos de 2022).
- En IOMA, "el/la psicólogo/a debe realizar la carga de su facturación y, luego, enviarla a su DISTRITO", que la valida. Es un sistema de proforma digital — [IOMA, 2022](https://www.ioma.gba.gob.ar/wp-content/uploads/2022/06/Facturación-Psicólogos-Verificado.pdf); [IOMA, prestadores individuales](https://www.ioma.gba.gob.ar/wp-content/uploads/2022/03/Facturaci%C3%B3n-digital-prestadores-individuales.pdf)
- Inferencia: cada financiador tiene su formato y su portal, y el profesional que trabaja con varios repite la carga. Hay una oportunidad de "un solo lugar para cargar sesiones y exportar al formato de cada obra social", pero es difícil de construir porque cada portal es distinto.
- Puntaje: D4 · T4 · P3 · H4 · F2 · A4 → **Σ 21**

**[S6] Facturación CFDI 4.0 de honorarios médicos y dentales hecha de forma que el paciente pierde la deducción.** País: MX. Evidencia: A/B.
- Marzo de 2026: Expansión recuerda que dentistas, médicos y psicólogos particulares están obligados a dar factura. Solo tengo el titular — [Expansión](https://expansion.mx/finanzas-personales/2026/03/31/dentistas-medicos-psicologos-obligacion-factura-cfdi)
- Febrero de 2026, titular: "No podrás deducir tus gastos médicos si cometes este error" — [Expansión](https://expansion.mx/finanzas-personales/2026/02/05/no-podras-deducir-tus-gastos-medicos-si-cometes-este-error)
- Para que el paciente pueda deducir, el CFDI se emite **a nombre de quien paga**, con uso D01 y una forma de pago distinta del efectivo — [Praxium](https://praxiumconsultores.com/blog/factura-de-gastos-medicos-requisitos-para-que-deduzca)
- Soluciones actuales: el portal del SAT, los PAC y software médico como Medesk. **Por qué fallan:** inferencia. El médico particular factura a mano, con errores, y el paciente pide correcciones. Podría servir un autofacturador del lado del paciente, que capture sus datos fiscales al pagar.
- Puntaje: D3 · T5 · P3 · H2 · F4 · A4 → **Σ 21**

**[S7] Separar el cobro entre aseguradora y copago del paciente en consultorios.** País: MX. Evidencia: B.
- Un proveedor recomienda emitir CFDI por separado para la aseguradora y para el copago. Un error en el reparto del cobro "puede generar notas de crédito innecesarias, retrasos en pagos y conflictos con las aseguradoras". Atribuyo la cita al blog de Medesk sin haber podido confirmar el artículo exacto — [Medesk](https://www.medesk.net/es/blog/software-de-facturacion-medica/); [Medesk](https://www.medesk.net/es/blog/como-facilitar-flujo-de-facturacion-medica/)
- Puntaje: D3 · T3 · P3 · H3 · F3 · A3 → **Σ 18**

**[S8] Control de los topes del monotributo para profesionales con ingresos variables.** País: AR. Evidencia: A (fuente oficial) y B.
- ARCA lanzó el "Monitor de Facturación" para que los monotributistas sigan sus ingresos frente a los límites de su categoría. El propio Estado reconoce el problema y ya ofrece una solución gratis — [Argentina.gob.ar](https://www.argentina.gob.ar/noticias/monitor-de-facturacion)
- Titular: "Estrés financiero en profesionales de la salud mental" — [TributoSimple](https://tributosimple.com/estres-financiero-en-profesionales-de-la-salud-mental/)
- Puntaje: D2 · T5 · P2 · H1 · F5 · A4 → **Σ 19**. Hueco bajo por la herramienta oficial.

**[S9] Peluquerías y barberías con agenda en libreta y WhatsApp, cambios de último momento y ausencias.** Países: MX, ES, CO y CL. Evidencia: A/B.
- En México muchos negocios todavía organizan las citas con libreta y WhatsApp, y los cambios de última hora y las ausencias generan pérdidas cada semana — [Medesk](https://www.medesk.net/es/blog/mejor-software-para-peluquerias-mexico/)
- Booksy estima que en España las ausencias cuestan a los negocios de imagen personal miles de euros al año (dato de proveedor) — [Booksy](https://biz.booksy.com/es-es/blog/plantillas-gratuitas-de-confirmacion-y-recordatorio-de-citas)
- Treatwell advierte que algunos clientes bloquean los mensajes de WhatsApp o SMS, así que el recordatorio no siempre llega — [Treatwell](https://www.treatwell.es/partners/recursos/blog/como-reducir-citas-perdidas-en-peluqueria-5-consejos-para-evitar-los-huecos-libres/)
- Titular en Emprendedores (España): "Citas fantasma y burocracia: cómo la IA salva la rentabilidad del sector beauty" — [Emprendedores](https://emprendedores.es/firmas/citas-fantasma-y-burocracia-como-la-ia-salva-la-rentabilidad-del-sector-beauty/)
- En Colombia, una tesis universitaria propone "BarberConnect", con citas de barbería por WhatsApp e IA — [Uniremington](https://repositorio.uniremington.edu.co/bitstreams/391b1190-444a-40c7-8258-b1354cef29fb/download)
- Software actual: AgendaPro tiene **4,8/5 con 158 opiniones** en Capterra España, precio desde **US$19** y no tiene plan gratuito permanente — [Capterra ES](https://www.capterra.es/software/218709/agendapro); [Capterra ES, AgendaPro vs. Reservo](https://www.capterra.es/compare/218709/1018313/agendapro/vs/reservo). También están Booksy, Fresha, Treatwell y Zenoti.
- **Por qué fallan:** no encontré quejas concretas sobre AgendaPro (gap). La categoría está saturada, así que el hueco sería por precio para el barbero independiente o por la seña obligatoria (inferencia).
- Puntaje: D4 · T5 · P2 · H2 · F5 · A4 → **Σ 22**

**[S10] Comisiones de los marketplaces de reservas para salones y búsqueda de reserva directa.** País: MX. Evidencia: A, solo titular.
- Mayo de 2026, titular: "Peluquerías en México eliminan comisiones con reserva directa" — [El Contribuyente](https://www.elcontribuyente.mx/2026/05/peluquerias-en-mexico-eliminan-comisiones-con-reserva-directa/)
- Una queja en Chile (mayo de 2026) por mala atención en una hora de peluquería muestra que los conflictos por la reserva llegan a sitios de reclamos — [Reclamos.cl](https://www.reclamos.cl/reclamo/2026/may/mala-atenci-n-hora-de-peluqueria)
- Puntaje: D3 · T4 · P3 · H2 · F5 · A4 → **Σ 21**

**[S11] Veterinarias pequeñas sin recordatorios automáticos de vacunas y desparasitación.** Países: LATAM (CO, CL, AR, MX). Evidencia: B.
- Un usuario de Volki en Capterra valora las historias clínicas, pero como punto en contra dice que **no envía recordatorios por sí solo** — [Capterra, Volki](https://www.capterra.com/p/240877/Volki/)
- Se venden "software veterinario" como plantilla en Hotmart (Vet-System Pro, con un semáforo de vacunas, y Medical Vet). Es señal de un segmento bajo que se arregla con soluciones caseras — [Hotmart, Vet-System Pro](https://hotmart.com/es/marketplace/productos/vet-system-pro-v1-0/V105793599S); [Hotmart, Medical Vet](https://hotmart.com/es/marketplace/productos/software-veterinario-medical-vet/N52949865T)
- Existen ClicVet (agenda con recordatorio por WhatsApp), Veti.app, Recorvet (Colombia) y AgendaPro Vet — [ComparaSoftware, ClicVet](https://www.comparasoftware.com/clicvet); [ComparaSoftware, Recorvet](https://www.comparasoftware.com/recorvet); [AgendaPro](https://agendapro.com/es/veterinario/software-para-clinica-veterinaria)
- Puntaje: D3 · T3 · P3 · H3 · F5 · A4 → **Σ 21**

**[S12] Gimnasios y estudios con cobro recurrente de cuotas, morosidad y factura en cada cobro.** Países: AR, MX y ES. Evidencia: B.
- Un proveedor argentino describe un flujo de morosidad escalonado: email con link de pago el día +3, nuevo cobro automático el día +7 y bloqueo de acceso el día +10. También compara el débito con tarjeta tokenizada en Mercado Pago, que "depende de que el socio tenga MP y saldo o tarjeta vinculada", con el débito por CBU, que tiene "comisión más baja, menos rechazos" pero un alta "más burocrática". Cada cobro debería generar una factura con CAE — [Yo-Facturo](https://yo-facturo.com/blog/sistema-gestion-gimnasio-fitness/); [Yo-Facturo](https://yo-facturo.com/blog/sistema-facturacion-gimnasio-suscripciones/)
- Mercado Pago Suscripciones avisa al cliente de los pagos pendientes en Argentina. En México reintenta los cobros rechazados — [MP AR](https://www.mercadopago.com.ar/herramientas-para-vender/suscripciones); [MP MX](https://www.mercadopago.com.mx/blog/como-gestionar-pagos-recurrentes)
- En España se usa la domiciliación SEPA (GoCardless publica una guía para gimnasios y clubes) — [GoCardless](https://gocardless.com/es/guias/consejos/gimnasios-y-clubes-deportivos-domiciliacion-bancaria)
- Puntaje: D4 · T4 · P4 · H3 · F4 · A4 → **Σ 23**

**[S13] Disputas por cuotas cobradas tras la baja o reclamos de impagos que no coinciden con el banco.** País: ES. Evidencia: A (reclamaciones públicas).
- Un socio recibió una carta por cuotas impagas "que no se corresponden con los meses supuestamente impagados". Hay otras reclamaciones públicas por el autocobro — [OCU](https://www.ocu.org/reclamar/lista-reclamaciones-publicas/problema-con-abono-pagos/3e3d1393d3aa2155e5); [OCU](https://www.ocu.org/reclamar/lista-reclamaciones-publicas/problema-con-el-autocobro-del-/3804a409d0826fefae)
- Inferencia: el gimnasio pequeño necesita trazabilidad de altas, bajas y cobros que sirva como prueba ante reclamos.
- Puntaje: D3 · T3 · P3 · H2 · F4 · A3 → **Σ 18**

### Inferences
- El segmento de **prestadores de salud argentinos que facturan a obras sociales** combina un dolor muy alto (atrasos, autorizaciones, aranceles congelados) con poco software específico para el profesional individual. Su debilidad es que la disposición a pagar está golpeada por esos mismos atrasos. Un producto barato que les ayude a **cobrar más rápido y a reclamar mejor** (seguimiento de la deuda por obra social, alertas de vencimiento de autorizaciones, plantillas de reclamo, proyección de caja) se justifica solo si les hace recuperar dinero.
- Los recordatorios y la agenda (S1, S9 y S10) son un mercado probado con disposición a pagar (AgendaPro desde US$19 al mes), pero saturado. Entrar solo tiene sentido con una cuña muy concreta: seña obligatoria con Mercado Pago, precio para el profesional individual o un oficio que nadie atiende.
- En México, el CFDI de salud (S6 y S7) es un problema de cumplimiento que empuja a adoptar software, pero compite con muchos PAC y facturadores.

### Gaps
- No encontré quejas concretas sobre AgendaPro, Doctoralia ni Medesk: Capterra no se pudo descargar y el extracto solo mostraba opiniones positivas.
- No hay cifras independientes y revisadas por pares del ausentismo en Latinoamérica. Las cifras del 30% y del 14% vienen de contenido comercial.
- **Candidatos sin evidencia verificada (C), puntajes tentativos:**
  - (C1) Psicólogos (ES, AR) que escriben notas de sesión e historia clínica a mano. Un asistente que estructure las notas tiene que manejar datos sensibles. D3 T4 P3 H3 F4 A4.
  - (C2) Kinesiólogos y fisioterapeutas que mandan planes de ejercicios con video por WhatsApp sin seguimiento de adherencia. D2 T4 P2 H3 F5 A4.
  - (C3) Profesionales que comparten consultorio (alquiler por módulo u hora) y deben liquidar alquileres y reservas de box entre ellos. D3 T3 P3 H4 F5 A4.
  - (C4) Estudios de pilates y yoga con cupos por clase, listas de espera y recuperación de clases. Es una categoría probablemente saturada. D3 T4 P3 H2 F5 A4.

---

## 2. Retail y e-commerce (almacenes, ferreterías, ropa, vendedores de Mercado Libre, Tiendanube e Instagram)

### Takeaway
En Argentina, el problema operativo más característico es **actualizar precios de forma masiva a partir de listas de proveedores heterogéneas** (Excel, PDF, códigos distintos). Hoy se resuelve con importadores de ERP y planillas. Para quien vende en Mercado Libre, los dolores de 2025 y 2026 son **comisiones superiores al 20% que cambian según la provincia, reclamos y devoluciones fraudulentas que retienen fondos y castigan la reputación, y la sobreventa entre canales**. Las emprendedoras que venden por Instagram y WhatsApp sufren el caos de pedidos y cobros. Es un mercado masivo, pero con poca disposición a pagar.

### Cited Findings

**[R1] Actualización masiva de precios a partir de listas de proveedores (Excel o PDF) con inflación.** Países: AR, y también UY y CL. Quién: ferreterías, corralones, autopartes, librerías y almacenes mayoristas. Evidencia: B.
- Fidel, un sistema para ferreterías, ofrece importar la lista del proveedor y actualizar los precios por código de proveedor. Dice tener más de **230 ferreterías** usuarias (dato del propio proveedor) — [Fidel](https://mintlify.wiki/francoogilli/fidel-next/solutions/ferreterias)
- El ERP DUX documenta la actualización de varias listas de precios cargando código y porcentaje o monto. Es un proceso manual con planilla — [DUX](https://intercom.help/duxsoftware/es/articles/8490423-actualizar-varias-listas-de-precio)
- Coderhouse publica un tutorial para calcular la inflación acumulada con la serie del IPC del INDEC y "actualizar por inflación... un precio" en Excel. Muestra que muchos comercios lo hacen a mano — [Coderhouse](https://www.coderhouse.com/coderlibrary/como-calcular-la-inflacion-acumulada-en-excel-o-google-sheets-indec)
- Tiendanube recomienda "actualizar tus listas con frecuencia" e incluir fechas de vigencia — [Tiendanube](https://www.tiendanube.com/blog/como-hacer-una-lista-de-precios-con-plantilla/)
- **Por qué fallan las soluciones actuales (inferencia):** los importadores de ERP exigen que la lista ya venga normalizada (mismo código, mismo formato). Cada proveedor manda un formato distinto, a veces en PDF, y emparejar los productos es trabajo manual. Esto es muy automatizable con IA.
- Puntaje: D5 · T4 · P4 · H4 · F4 · A4 → **Σ 25**

**[R2] Sobreventa ("la última unidad") y sincronización de stock entre Mercado Libre, la tienda propia y el local.** Países: AR, MX y CL. Evidencia: A/B.
- Si entran dos pedidos al mismo tiempo, el comercio tiene que cancelar uno, y cancelar en Mercado Libre por falta de stock afecta la reputación. Además, las notificaciones de Mercado Libre pueden llegar repetidas o desordenadas — [iProUP](https://www.iproup.com/economia-digital/73328-la-ia-y-el-problema-de-la-ultima-unidad-en-mercado-libre)
- La app oficial de Tiendanube para Mercado Libre sincroniza **en un solo sentido**: "si modificas el stock o precio desde Tiendanube, se verá reflejado en Mercado Libre y no al revés" — [Ayuda Tiendanube](https://ayuda.tiendanube.com/es_ES/canales-de-ventas/como-vincular-mi-cuenta-de-mercado-libre-con-mi-tienda); [EcomNube](https://ayuda.tiendanube.com/es_ES/123518-aplicaciones-de-canales-de-venta/como-integrar-ecomnube-a-mi-tienda)
- UpSeller sugiere un stock de seguridad, pero en otra guía advierte que no conviene a la mayoría de los vendedores de Mercado Libre porque afecta el SLA — [UpSeller](https://www.upseller.com/es/doc-article/1259); [UpSeller](https://www.upseller.com/es/blog/article/215)
- Ya existen integradores como Grow2on, VentiApp, UpSeller y Nubimetrics, así que el hueco es bajo.
- Puntaje: D4 · T4 · P4 · H2 · F3 · A4 → **Σ 21**

**[R3] Comisiones de Mercado Libre por encima del 20% y cambios de reglas, sin una calculadora clara de rentabilidad real por publicación.** Países: AR y MX. Evidencia: A.
- Julio y agosto de 2025: Ámbito informa que "en algunos casos superan el 20% del valor del producto". La polémica creció con el cambio de cargos según la provincia del vendedor — [Ámbito](https://www.ambito.com/crecen-las-fuertes-criticas-mercado-libre-sus-comisiones-se-quedan-el-20-o-mas-n6170779); [Diario Jornada](https://diariojornada.com.ar/399075/economia/hay_bronca_por_las_comisiones_que_cobra_mercado_libre)
- México, marzo de 2025: una petición en Change.org pide que intervenga Profeco. Denuncia comisiones altas, "cambios de política sin aviso", retención de fondos y falta de apelación, y dice afectar a "miles de vendedores formales, emprendedores y pymes" — [Change.org](https://www.change.org/p/detengan-los-abusos-de-ml-mexico-hacia-vendedores-queremos-que-profeco-intervenga)
- Inferencia: falta una calculadora o monitor que cruce comisión, envío, costo de cuotas e impuestos (en Argentina, también retenciones) con el costo de reposición y avise qué publicaciones pierden plata.
- Puntaje: D4 · T5 · P3 · H3 · F4 · A5 → **Σ 24**

**[R4] Reclamos, reputación y retención de fondos en Mercado Libre; los vendedores chicos no pueden defenderse.** Países: MX, AR, UY y CL. Evidencia: A (quejas directas).
- En México, los reclamos no deben superar el 1,5% del total de ventas para mantener la reputación (agosto y septiembre de 2025) — [Nubimetrics](https://academia.nubimetrics.com/reclamos-mercado-libre)
- Un vendedor se queja de que el sistema de calificaciones "perjudica al vendedor honesto con pocas ventas": con pocas operaciones, un solo reclamo rompe el umbral — [TuQuejaSuma](https://tuquejasuma.com/mercado-libre/reclamos/el-sistema-de-calificaciones-de-ml-perjudica-al-vendedor-honesto-con-pocas-vtas)
- Un vendedor uruguayo dice que Mercado Libre no respondió en tres meses a reclamos presentados ante Defensa del Consumidor — [TuQuejaSuma](https://tuquejasuma.com/mercado-libre/reclamos/mercado-libre-no-protege-a-los-vendedores-3054561)
- Chile, agosto de 2025: reclamo titulado "mercadolibre estafa" — [Reclamos.cl](https://www.reclamos.cl/mercadolibre/reclamo/2025/aug/mercadolibre-estafa)
- Puntaje: D4 · T4 · P3 · H3 · F3 · A5 → **Σ 22**

**[R5] Devoluciones fraudulentas ("estafa de la devolución") sin pruebas para disputar.** Países: AR, MX y LATAM. Evidencia: A/B.
- iProUP describe la "estafa de la devolución" en Mercado Libre. Según la empresa, solo el 2% de las ventas implica una devolución, y la nota recoge que los vendedores no pueden negociar las condiciones. La fecha de la nota no es clara — [iProUP](https://www.iproup.com/economia-digital/42331-mercado-libre-como-es-la-estafa-de-la-devolucion)
- La petición mexicana denuncia la "retención de fondos por devoluciones no comprobadas" — [Change.org](https://www.change.org/p/detengan-los-abusos-de-ml-mexico-hacia-vendedores-queremos-que-profeco-intervenga)
- Inferencia: falta una herramienta simple que registre foto o video del embalaje con el número de serie y la etiqueta en el despacho, y que al recibir la devolución arme el expediente de evidencia para la disputa. No encontré un producto específico (gap).
- Puntaje: D4 · T4 · P3 · H4 · F4 · A5 → **Σ 24**

**[R6] Ventas por DM de Instagram y por WhatsApp sin registro de pedidos, stock ni cobros.** Países: MX, AR, CO y PE. Quién: emprendedoras de ropa, accesorios, cosmética y comida casera. Evidencia: B.
- "Los pedidos se pierden entre memes, stickers y audios de 4 minutos". El ciclo típico es DM, cierre por WhatsApp y anotación en un cuaderno o planilla; "el caos crece más rápido que las ventas" — [Spom Solutions](https://app.spomsolutions.com/blog/vender-instagram-gestionar-stock)
- Mercado Pago México titula "Cobrar por Instagram es un caos": "sin un flujo definido, cada pedido se convierte en una negociación distinta con métodos de pago distintos" — [Mercado Pago MX](https://www.mercadopago.com.mx/blog/cobrar-instagram-ordenar-pagos-redes-sociales)
- Tiendanube advierte que la información de productos, clientes y pedidos queda repartida entre herramientas — [Tiendanube](https://www.tiendanube.com/blog/el-problema-de-vender-solo-por-redes-sociales/)
- Una práctica recomendada es pedir el WhatsApp dentro del DM para hacer seguimiento después de la ventana de 24 horas de Instagram. No pude confirmar cuál de las dos fuentes lo dice — [eesel](https://www.eesel.ai/es/blog/seguimiento-pedidos-dm-instagram); [Predis](https://predis.ai/es/resources/manage-orders-with-instagram-dms/)
- **Por qué fallan las soluciones actuales:** Tiendanube y Shopify empujan a montar una tienda completa, y las bandejas omnicanal (Wati, eDesk) están pensadas para equipos. Falta algo intermedio: un "cuaderno de pedidos" mínimo (inferencia).
- Puntaje: D3 · T5 · P2 · H3 · F5 · A5 → **Σ 23**

**[R7] Conciliación de cobros por transferencia, QR o link con cada pedido.** Países: MX, AR y CO. Evidencia: B.
- Mismo extracto de Mercado Pago: cada pedido se cobra por un medio distinto, y conciliar se vuelve difícil — [Mercado Pago MX](https://www.mercadopago.com.mx/blog/cobrar-instagram-ordenar-pagos-redes-sociales)
- Inferencia: verificar a mano los comprobantes de transferencia (capturas de pantalla) contra el home banking es una tarea diaria en comercios y emprendimientos. Un servicio que lea el comprobante, lo cruce con el extracto o con la API de Mercado Pago y marque el pedido como pagado tendría demanda. La evidencia directa es débil (gap).
- Puntaje: D4 · T5 · P3 · H3 · F3 · A4 → **Σ 22**

**[R8] Fijar precios según el medio de pago (contado, débito, cuotas sin interés) y la dependencia de la financiación.** País: AR. Evidencia: A (informes de CAME).
- 2025: las ventas minoristas pyme crecieron 2,5% en el año, con caídas sostenidas en el segundo semestre — [DolarHoy/CAME](https://dolarhoy.com/economia/ventas-pymes-caen-en-diciembre-pero-cierran-2025-con-crecimiento-2026112115440); [La Capital MdP](https://www.lacapitalmdp.com/las-ventas-pymes-cerraron-2025-en-alza-y-miran-2026-con-cautela/)
- CAME señala una "alta dependencia de promociones y planes de pago" (agosto), cuotas cortas y promociones bancarias (septiembre), el impacto del fin del programa Cuota Simple (informe de junio) y, en Navidad, financiación en 6 cuotas sin interés con bonificaciones por pago al contado. Ubico cada dato en una nota de forma aproximada — [Cronista, agosto](https://www.cronista.com/economia-politica/ventas-minoristas-no-logran-repuntar-ni-con-promociones-agresivas-los-numeros-de-agosto); [Bloomberg Línea, septiembre](https://www.bloomberglinea.com/latinoamerica/argentina/ventas-minoristas-cayeron-en-septiembre-mientras-hogares-priorizan-lo-indispensable-dice-came/); [Ámbito, junio](https://www.ambito.com/las-ventas-minoristas-pyme-descendieron-29-interanual-mayo-n6154243); [Cronista, Navidad](https://www.cronista.com/economia-politica/las-ventas-en-navidad-crecieron-13-interanual-sorprende-el-ticket-promedio-y-el-rubro-que-mas-subio-en-2025)
- Inferencia: el comerciante tiene que calcular recargos y descuentos por medio de pago (costo financiero de las cuotas, comisión del posnet o de Mercado Pago, plazo de acreditación) y actualizar los carteles. Es una herramienta simple, pero la disposición a pagar es baja.
- Puntaje: D3 · T5 · P2 · H3 · F5 · A4 → **Σ 22**

**[R9] Consultas de precio y stock por WhatsApp o Instagram que el comercio físico responde a mano.** País: AR. Evidencia: A.
- Noviembre de 2025: CAME observa "alto tráfico de consultas digitales que se cerraron en tiendas físicas con descuentos por pago al contado" — [La Nación/CAME](https://www.lanacion.com.ar/economia/consumo-en-rojo-las-ventas-minoristas-pyme-cayeron-41-interanual-en-noviembre-y-91-frente-a-octubre-nid08122025/)
- La encuesta de CAME no releva ventas en plataformas digitales porque se dirige a comercios con local físico. Es un punto ciego en los datos — [Infobae](https://www.infobae.com/economia/2025/10/19/por-cuarto-ano-consecutivo-cayeron-las-ventas-de-las-pymes-por-el-dia-de-la-madre/)
- Puntaje: D3 · T5 · P2 · H2 · F4 · A4 → **Σ 20**

**[R10] Integraciones frágiles o caras entre el facturador o ERP local y la tienda online.** País: CL. Evidencia: B.
- La app Bsale para Shopify tiene 3,0 de puntaje con 6 reseñas. Una dice que el plan gratuito es "imposible de activar": hay que pedir el token al soporte y luego "piden contrato y mensualidad desde el primer día". Los planes pagos arrancan en US$20 al mes y el soporte lo da un tercero (Lobo Creaciones) — [Shopify App Store](https://apps.shopify.com/bsale/reviews)
- Las opiniones de empleados de Bsale en Indeed promedian 1,5 de 5, con reseñas de soporte de 2024 (es una señal indirecta) — [Indeed](https://cl.indeed.com/cmp/Bsale)
- Puntaje: D3 · T3 · P3 · H3 · F3 · A3 → **Σ 18**

**Contexto en México (INEGI):** según la ENAFIN 2024, el 14,9% de las empresas reportó problemas con servicios financieros — [INEGI ENAFIN 2024](https://www.inegi.org.mx/contenidos/saladeprensa/boletines/2025/enafin/ENAFIN_24_RR.pdf); [Milenio](https://www.milenio.com/negocios/reporta-14-por-ciento-empresas-problemas-servicios-financieros-mexico). En la ENVE 2024, la inseguridad y la extorsión son los problemas principales, y el 37,6% menciona la falta de apoyo del gobierno — [INEGI ENVE 2024](https://www.inegi.org.mx/contenidos/saladeprensa/boletines/2024/ENVE/ENVE24.pdf). Ninguno de estos problemas se resuelve con software dentro del alcance de este trabajo.

### Inferences
- Las mejores cuñas en retail son las que **ahorran horas o recuperan dinero de forma medible**: R1 (repricing desde listas con IA) y R5 (evidencia contra devoluciones fraudulentas). Las dos son técnicamente viables para una sola persona y tienen compradores fáciles de identificar (vendedores de Mercado Libre, ferreterías).
- Todo lo que depende de Mercado Libre (R2 a R5) tiene **riesgo de plataforma**: cambios de API o de reglas, o que Mercado Libre lance la función por su cuenta. Conviene empaquetarlo como herramienta barata y de retorno rápido, no como apuesta a largo plazo.
- La micro-emprendedora de Instagram (R6) es el segmento más fácil de alcanzar, pero con poca disposición a pagar. Funciona mejor un modelo freemium o una cuota de pocos dólares al mes.

### Gaps
- No encontré relevamientos de CAME sobre comisiones de posnet o billeteras. Tampoco datos de ENAPROCE más recientes que 2018: la búsqueda devolvió otras encuestas del INEGI.
- No obtuve quejas de usuarios de Tango, Contabilium, Xubio, Alegra ni Siigo porque no llegué a buscarlas.
- **Candidatos sin evidencia verificada (C), puntajes tentativos:**
  - (C5) "Libreta del fiado" o cuenta corriente de clientes en almacenes y despensas (AR, MX, CO). D3 T5 P2 H3 F5 A4.
  - (C6) Reimprimir etiquetas y carteles de precios después de cada aumento (AR). D3 T4 P2 H3 F5 A4.
  - (C7) Conciliación de liquidaciones de Mercado Pago y Mercado Libre con retenciones y percepciones de Ingresos Brutos para el contador (AR). D4 T4 P4 H3 F3 A4.
  - (C8) Pedidos a proveedores y preventistas en almacenes: reposición sugerida por WhatsApp (AR, MX). D3 T5 P2 H3 F4 A3.
  - (C9) Catálogo de WhatsApp Business que se actualiza solo desde la planilla de precios (LATAM). D3 T5 P2 H3 F4 A5.

---

## 3. Gastronomía y hospitalidad (restaurantes, dark kitchens, cabañas y alquiler temporario, hoteles chicos, turismo)

### Takeaway
Las **comisiones de las apps de delivery** (que llegan al 25–35% sumando descuentos y publicidad) son el dolor número uno y empujan a armar canales propios por WhatsApp, pero esa categoría (menú digital y pedidos por WhatsApp) ya está muy poblada. Un hueco menos atendido es **entender el margen real**: conciliar las liquidaciones de PedidosYa o Rappi y medir cuánto cuesta realmente cada promoción. En alojamiento chico (cabañas), los problemas son la **doble reserva** entre plataformas y la **reserva directa con seña** en un contexto de desconfianza por las estafas.

### Cited Findings

**[F1] Comisiones del 25–35% de las apps de delivery y dependencia de ellas para conseguir clientes.** Países: AR, PE, MX, CO y CR. Evidencia: A/B.
- En Rosario, las comisiones de PedidosYa llegaban al **35% semanal** sumando "descuentos, obligaciones publicitarias, impuestos y demás". Rappi sostuvo que "en ningún caso" superan el 25% — [Letra P](https://www.letrap.com.ar/economia/rosario-pedidosya-se-queda-el-35-la-recaudacion-y-desata-una-guerra-los-gastronomicos-n5423159)
- Julio de 2026, titular: "Más pedidos y cargos de hasta 35%: la presión del delivery sobre comercios y repartidores" — [iProfesional](https://www.iprofesional.com/index.php/negocios/454816-mas-pedidos-y-cargos-de-hasta-35-por-cento-la-presion-del-delivery-sobre-comercios-y-repartidores)
- En Perú, las comisiones van del 20% al 30% (2022) y del 25% al 35% (guía sin fecha) — [Peru Retail](https://www.peru-retail.com/el-70-de-cevicherias-contratan-repartidores-propios-por-altas-comisiones-en-apps-de-delivery/); [kom.pe](https://kom.pe/tienda-virtual-restaurante-dark-kitchen-lima/)
- Titular en Costa Rica: "La rebelión del delivery" — [El Financiero CR](https://www.elfinancierocr.com/negocios/la-rebelion-del-delivery-los-restaurantes-de-costa/OSEH7STGYRH5VJQTNRWBHKDDDE/story/)
- Mercado Pago recomienda usar las apps para captar clientes y después "redirigir a la clientela hacia canales propios (redes sociales, WhatsApp, pedidos directos)" — [Mercado Pago MX](https://www.mercadopago.com.mx/blog/comparativa-apps-delivery-food-trucks)
- Puntaje: D5 · T5 · P3 · H2 · F4 · A4 → **Σ 23**. Hueco bajo porque los menús digitales con pedidos por WhatsApp ya abundan.

**[F2] Pedidos de clientes habituales por teléfono o WhatsApp tomados a mano.** País: AR. Evidencia: B.
- En Rosario, la mayoría de las compras entra por PedidosYa, "aunque existe una clientela fija que sigue pidiendo por teléfono o WhatsApp" — [La Capital](https://www.lacapital.com.ar/negocios/delivery-la-lupa-pros-y-contras-trabajar-las-aplicaciones-n10179402.html)
- Puntaje: D3 · T4 · P3 · H2 · F4 · A4 → **Σ 20**

**[F3] No se sabe el margen real por canal: liquidaciones opacas y promociones de las apps que comen el margen.** Países: AR, PE y MX. Evidencia: A/B.
- Titular: "Apps de delivery: las promociones ponen en alerta a los comerciantes" — [La Capital](https://www.lacapital.com.ar/la-ciudad/apps-delivery-las-promociones-ponen-alerta-los-comerciantes-n10160252.html)
- El 35% de Letra P se compone de comisión, descuentos y publicidad obligatoria, lo que exige desarmar cada liquidación para entenderla — [Letra P](https://www.letrap.com.ar/economia/rosario-pedidosya-se-queda-el-35-la-recaudacion-y-desata-una-guerra-los-gastronomicos-n5423159)
- Inferencia: no encontré una herramienta latinoamericana que importe las liquidaciones de PedidosYa, Rappi y DiDi y calcule el margen por plato y por canal, incluido el costo de cada promoción. Para hacerlo alcanza con leer CSV o PDF y armar un panel.
- Puntaje: D4 · T4 · P3 · H4 · F4 · A4 → **Σ 23**

**[F4] Facturación problemática en México para restaurantes (CFDI) y soporte de los sistemas gastronómicos fuera de horario.** Evidencia: B.
- Una reseña de Fudo en Software Advice dice que el soporte no está disponible en las horas fuertes de la noche, que "la facturación en México es un problema constante" y que el usuario está buscando otro sistema — [Software Advice](https://www.softwareadvice.co.uk/software/500642/FUDO)
- Fudo tiene 4,7 de 5 en Capterra España, pero con solo 3 opiniones; la asistencia al cliente es lo peor calificado (3,5) — [Capterra ES](https://www.capterra.es/software/1023879/fudo)
- Inferencia: un portal de autofacturación (CFDI) para restaurantes chicos, que se integre con cualquier punto de venta, es una cuña posible. Los puntos de venta genéricos están excluidos por saturación.
- Puntaje: D3 · T4 · P3 · H3 · F3 · A3 → **Σ 19**

**[F5] Doble reserva en cabañas y alquileres temporarios publicados en varias plataformas.** Países: AR y ES. Evidencia: B.
- La doble reserva ocurre cuando dos huéspedes reservan las mismas fechas "utilizando naturalmente dos plataformas diferentes". iCal es gratis, pero "el único dato sincronizado es el relativo al calendario", y para más plataformas recomiendan un channel manager — [Holidu](https://www.holidu.es/magazine/evitar-reservas-doble-alquiler-vacacional)
- Puntaje: D4 · T3 · P3 · H3 · F3 · A4 → **Σ 20**

**[F6] Reserva directa con seña en un contexto de estafas: el huésped desconfía de transferir y el anfitrión gestiona la seña por WhatsApp.** País: AR. Evidencia: A/B.
- iProfesional advierte por estafas en los alquileres de verano: "casas inexistentes, propietarios falsos, perfiles clonados y pedidos de transferencias por fuera de las plataformas". También dice que Airbnb prohíbe sacar la reserva de la plataforma o pasarla a WhatsApp antes de concretarla — [iProfesional](https://www.iprofesional.com/finanzas/468357-alquileres-de-verano-como-evitar-estafas-que-garantias-ofrecen-airbnb-y-booking)
- Esquema habitual: seña del valor de dos noches el mismo día, saldo en efectivo o transferencia al ingresar, y seña no reembolsable que queda a favor para otra estadía — [Roomix](https://www.roomix.ai/blog/alquilar-temporada-mar-de-las-pampas)
- Inferencia: falta una "página de reserva directa confiable" para complejos de 2 a 10 cabañas, con disponibilidad, cobro de la seña por Mercado Pago, políticas claras, comprobante y señales de verificación. Los channel managers internacionales son caros o complejos para este tamaño (no verificado: gap).
- Puntaje: D4 · T4 · P3 · H4 · F5 · A4 → **Σ 24**

**[F7] Gestión de repartidores propios para evitar las apps: asignación, cobro contra entrega y rendición.** País: PE. Evidencia: B (2022).
- "El 70% de cevicherías contratan repartidores propios por altas comisiones en apps de delivery" (2022) — [Peru Retail](https://www.peru-retail.com/el-70-de-cevicherias-contratan-repartidores-propios-por-altas-comisiones-en-apps-de-delivery/)
- Puntaje: D3 · T3 · P3 · H3 · F4 · A3 → **Σ 19**

### Inferences
- Para un fundador solo, en gastronomía tienen más sentido las cuñas analíticas (F3: margen real por canal) que la operación (punto de venta, pedidos), que está saturada.
- En alojamiento, F6 apunta a un segmento grande y estacional (cabañas en zonas turísticas de Argentina y Chile), fácil de alcanzar por grupos de Facebook y asociaciones de turismo locales, y con dolor concentrado en la temporada.

### Gaps
- No pude buscar: turnos del personal, registro de jornada en hostelería en España, agencias de turismo, reservas y ausencias en restaurantes españoles, ni costeo de recetas con inflación.
- **Candidatos sin evidencia verificada (C), puntajes tentativos:**
  - (C10) Costeo de recetas (escandallo) que se actualiza con los precios de los proveedores (AR). D4 T4 P3 H3 F4 A4.
  - (C11) Turnos y planillas horarias del personal gastronómico, con cambios por WhatsApp (ES, AR). D4 T4 P3 H2 F4 A3.
  - (C12) Registro de jornada digital obligatorio en España para bares y restaurantes. La norma estaba anunciada; no verifiqué su estado a diciembre de 2026. D4 T5 P3 H2 F4 A4.
  - (C13) Agencias de turismo receptivo: cotizaciones, vouchers y cobro en cuotas o en dólares (AR, MX, PE). D3 T3 P3 H3 F4 A3.
  - (C14) Ausencias en reservas de restaurantes sin garantía con tarjeta (ES, MX). D3 T4 P3 H2 F5 A4.

---

## 4. Oficios, construcción y logística (talleres mecánicos, plomeros, electricistas, constructores, corralones, fletes)

### Takeaway
La evidencia confirma un patrón de **papel y WhatsApp**: presupuestos en libreta, órdenes de trabajo que se pierden y facturas que se pasan a limpio de noche. Falta un estándar de **presupuesto profesional escrito** con alcance, cargo de visita y forma de pago. En España, además, el consumidor reclama por cobros de desplazamiento y presupuesto sin aviso previo. No obtuve evidencia sobre corralones, constructoras ni logística porque se acabaron las búsquedas.

### Cited Findings

**[O1] Talleres mecánicos chicos con presupuestos en libreta, órdenes de trabajo perdidas y facturación hecha a mano.** Países: ES, CO y MX. Evidencia: B.
- Un artículo de 2026 resume los problemas típicos: "presupuestos en una libreta, órdenes de trabajo que se pierden, facturas que pasas a limpio por la noche" — [Hackceleration](https://hackceleration.com/es/labs/mejor/programa-gestion-talleres-mecanicos)
- Según Vroomly, las versiones gratuitas "suelen tener límites... carecen de soporte y no ofrecen integraciones". Los precios van de 0 € a más de 100 € al mes (España) — [Vroomly](https://www.vroomly.com/es/professionals/fonctionnalites/programa-taller-mecanico)
- Colombia, 2024: una tesis de la UIS implementa el seguimiento en tiempo real de órdenes en un taller de Tunja — [UIS](https://noesis.uis.edu.co/bitstreams/b7c70e85-0421-4596-a0dc-6bd2dd136fc8/download)
- Hay opciones en LATAM como Tallerio y Balance Garage, y una app mexicana (MiTallerOnline) — [ComparaSoftware](https://www.comparasoftware.com/tallerio); [ComparaSoftware](https://www.comparasoftware.com/balance-garage); [App Store MX](https://apps.apple.com/mx/app/mitalleronline/id6758214224)
- Puntaje: D4 · T4 · P3 · H3 · F4 · A3 → **Σ 21**

**[O2] Aprobación de trabajos adicionales y estado del vehículo comunicados por WhatsApp sin registro.** Países: LATAM y ES. Evidencia: B (débil).
- El módulo de Odoo "ES Órdenes Taller" incluye un "flujo de aprobación del cliente" y el historial por matrícula. Que exista indica que hace falta — [Odoo Apps](https://apps.odoo.com/apps/modules/18.0/es_taller_ordenes)
- Inferencia: la cuña sería un link de WhatsApp en el que el cliente ve fotos o video del problema, aprueba el presupuesto con un toque y queda constancia, que además protege al taller en las disputas. No encontré quejas directas de clientes (gap).
- Puntaje: D3 · T4 · P3 · H4 · F5 · A3 → **Σ 22**

**[O3] Oficios (plomeros, gasistas, electricistas) sin presupuesto escrito ni condiciones claras.** País: AR. Evidencia: B.
- Las guías recomiendan cotizar por escrito con materiales, plazo, forma de pago y garantía. Plomeros, electricistas y gasistas cobran "casi siempre con un cargo de visita o diagnóstico que después se descuenta". Además, "muchas malas experiencias vienen de la falta de claridad sobre qué incluye el precio" — [Servidos.ar](https://servidos.ar/blog/como-armar-presupuesto-profesional-oficios-argentina); [Servidos.ar, guía de plomero](https://servidos.ar/guias-oficios/plomero)
- Servidos.ar ya ofrece un "estimador de presupuesto con IA", así que hay un competidor incipiente — [Servidos.ar](https://servidos.ar/estimador-presupuesto-ia)
- Puntaje: D3 · T5 · P2 · H3 · F5 · A3 → **Σ 21**

**[O4] Cobro del presupuesto y del desplazamiento, y disputas por cobros "desorbitados" en reparaciones urgentes.** País: ES. Evidencia: A/B.
- La ley "admite expresamente la posibilidad de cobrar la realización de presupuestos, siempre y cuando finalmente no sean aceptados", y el cliente tiene que estar avisado antes — [Consumer.es](https://www.consumer.es/?p=240290)
- El desplazamiento solo se puede cobrar una vez, aunque hagan falta varias visitas — [Ayuntamiento de Madrid](https://www.madrid.es/UnidadesDescentralizadas/Consumo/Publicaciones/TemasInter%C3%A9s/Servicios/Reformas%20y%20reparaciones%20en%20el%20hogar.pdf)
- La OCU publica guías y reclamaciones sobre reparaciones urgentes y cobros abusivos — [OCU](https://www.ocu.org/consumo-familia/derechos-consumidor/informe/reparaciones-urgentes-derechos); [OCU](https://www.ocu.org/vivienda-y-energia/comprar-vender-alquilar/consejos/reparaciones-urgentes-pida-presupuesto-previo)
- Inferencia: el profesional honesto necesita documentar el aviso previo y la aceptación del cliente (firma o "OK" por WhatsApp). Sería un presupuesto firmado y conforme a la normativa de consumo.
- Puntaje: D3 · T4 · P2 · H3 · F5 · A3 → **Σ 20**

### Inferences
- En oficios, el producto más viable es un **"presupuesto en 60 segundos por WhatsApp"**: plantilla por oficio, PDF con marca, cargo de visita, seña con Mercado Pago o Bizum, aceptación del cliente y recordatorio de cobro. Es fácil de construir, pero la disposición a pagar es baja y los clientes están dispersos. Se los podría alcanzar a través de corralones y casas de sanitarios, que son puntos de contacto naturales (inferencia sin verificar).
- Los talleres mecánicos tienen más disposición a pagar que los oficios sueltos: facturan más y tienen local.

### Gaps
- Faltan búsquedas sobre corralones (presupuestos de obra por WhatsApp con precios que cambian), constructoras (certificados de obra, ajuste por índice de la Cámara Argentina de la Construcción), fletes y reparto (rutas, rendición de cobranza de los preventistas) y cobranza de trabajos impagos de oficios ("No encontré nada específico sobre cobrar a clientes que no pagan", según el resumen del buscador).
- **Candidatos sin evidencia verificada (C), puntajes tentativos:**
  - (C15) Corralón o casa de materiales: pasar la lista de materiales que manda el albañil por WhatsApp (foto o audio) a un presupuesto con precios vigentes (AR, MX). D4 T4 P4 H4 F4 A4.
  - (C16) Constructoras pequeñas: certificados de avance y ajuste por índice CAC o ICC (AR). D4 T3 P4 H3 F4 A3.
  - (C17) Distribuidoras y fleteros: hojas de ruta, comprobantes de entrega con foto y rendición de cobranzas (AR, MX, CO). D4 T4 P3 H3 F3 A3.
  - (C18) Técnicos de aire acondicionado y calderas: recordatorios de mantenimiento recurrente a su cartera de clientes (ES, AR). D2 T4 P3 H3 F5 A3.
  - (C19) Oficios: cobranza amable de trabajos impagos (recordatorios y link de pago) (AR, ES). D4 T4 P2 H3 F5 A3.

---

## 5. Servicios profesionales (estudios contables, administración de consorcios y fincas, inmobiliarias, seguros, escribanías y estudios jurídicos)

### Takeaway
Los **estudios contables** concentran varios problemas con muy buena disposición a pagar y fácil acceso: clientes que mandan la documentación tarde, vencimientos que difieren por cliente, consultas repetitivas por WhatsApp y facturación hecha en nombre de decenas de monotributistas. En Argentina, los **administradores de consorcios** enfrentan una morosidad del 17% al 35% según la fuente. Las **inmobiliarias y propietarios** tienen que aplicar un índice de ajuste distinto en cada contrato desde la derogación de la ley de alquileres. Sobre seguros, escribanías y estudios jurídicos no obtuve evidencia.

### Cited Findings

**[P1] Contadores que persiguen la documentación de sus clientes (extractos, facturas, comprobantes) y trabajan contra reloj.** Países: MX, AR y RD. Evidencia: B (con apoyo académico).
- "Cuando un cliente tarda en enviar estados bancarios o facturas, el contador termina trabajando contra reloj". Las fechas límite simultáneas hacen que sea fácil pasar por alto un compromiso fiscal — [Siempre al Día MX](https://siemprealdia.co/mexico/contabilidad/contabilidad-de-multiples-clientes-sin-estres/)
- México, 2025, estudio académico: la falta de comprobantes fiscales y de pago es lo que más entorpece la conciliación — [UAEH](https://repository.uaeh.edu.mx/revistas/index.php/investigium/article/download/15867/13310/112609)
- En Argentina existen herramientas que importan comprobantes desde ARCA a partir del CUIT del cliente — [Blog del Contador](https://blogdelcontador.com.ar/que-es-un-sistema-de-planificacion-para-estudios-contables-y-por-que-es-clave-hoy-en-dia)
- **Por qué fallan las soluciones actuales (inferencia):** importar comprobantes de ARCA o del SAT no resuelve los extractos bancarios, los tickets, los gastos ni los papeles de terceros. Falta un "portal de recolección" con recordatorios automáticos por WhatsApp y una lista de pendientes por cliente.
- Puntaje: D5 · T4 · P4 · H3 · F4 · A5 → **Σ 25**

**[P2] Calendario de vencimientos de muchos clientes, cada uno con fechas distintas, llevado en planillas.** Países: RD, MX y AR. Evidencia: B.
- Una guía de 2026 para despachos contables recomienda un calendario tributario centralizado "en lugar de planillas actualizadas a mano", porque cada cliente tiene vencimientos distintos — [Siempre al Día RD](https://siemprealdia.co/republica-dominicana/contabilidad/gestionar-clientes-en-despachos-contables/)
- Existen "sistemas de planificación para estudios contables" (proveedores argentinos) — [Blog del Contador](https://blogdelcontador.com.ar/un-sistema-creado-para-estudios-contables)
- Puntaje: D4 · T4 · P4 · H2 · F4 · A5 → **Σ 23**

**[P3] Consultas repetitivas de los clientes por WhatsApp ("¿cuánto pago este mes?", "¿me mandás el VEP?").** Países: AR y LATAM. Evidencia: B.
- Cliengo publica una guía específica de WhatsApp para contadores, con recordatorios y envío de documentos para reducir las consultas repetitivas — [Cliengo](https://guiawabusiness.cliengo.com/whatsapp-para-contadores)
- Puntaje: D4 · T4 · P3 · H3 · F4 · A5 → **Σ 23**

**[P4] El contador emite facturas en nombre de decenas de clientes monotributistas.** País: AR. Evidencia: B.
- Existe software de "facturación multi-cliente para contadores" — [Yo-Facturo](https://yo-facturo.com/blog/sistema-facturacion-contadores-multi-cliente/)
- Puntaje: D4 · T4 · P4 · H2 · F4 · A5 → **Σ 23**

**[P5] Morosidad en expensas (Argentina) y en cuotas de administración (Colombia).** Evidencia: A.
- Ámbito, septiembre de 2025: la morosidad promedia el 17%, y la deuda por expensas prescribe a los dos años — [Ámbito](https://www.ambito.com/real-estate/batalla-las-expensas-la-morosidad-castiga-los-consorcios-un-promedio-del-17-n6185130)
- Ámbito, junio de 2025: "uno de cada cuatro propietarios no paga expensas" — [Ámbito](https://www.ambito.com/real-estate/uno-cada-cuatro-propietarios-no-paga-expensas-como-enfrentan-los-consorcios-la-morosidad-n6154597)
- Perfil habla de un promedio del 35%, con hasta 40% en algunos consorcios (fecha no verificada) — [Perfil](https://www.perfil.com/noticias/opinion/embargos-a-morosos-en-el-pago-de-expensas.phtml)
- iProfesional cita un 50% en la Ciudad de Buenos Aires, pero las fechas que mostró el buscador son inconsistentes y la nota podría ser vieja — [iProfesional](https://www.iprofesional.com/negocios/322719-consorcios-en-rojo-50-de-los-duenos-o-inquilinos-debe-expensas)
- Colombia: la morosidad en conjuntos residenciales también afecta a los estratos altos — [Portafolio](https://www.portafolio.co/economia/morosos-en-conjuntos-residenciales-tambien-es-problema-en-estrato-alto-533378)
- Software existente: Unitify, EdificioPlus (que se vende en Mercado Libre) y otros — [Unitify](https://unitify.com/argentina); [Mercado Libre, EdificioPlus](https://www.mercadolibre.com.ar/edificioplus/up/MLAU3935689194)
- Puntaje: D5 · T4 · P4 · H2 · F4 · A4 → **Σ 23**

**[P6] Desconfianza de los propietarios en la liquidación de expensas y reclamos al administrador.** País: AR. Evidencia: B (débil).
- Titulares: "Por qué pagar las expensas se volvió casi imposible" y "Expensas: la tecnología como aliada para controlar los gastos" — [Forbes Argentina](https://www.forbesargentina.com/today/por-pagar-expensas-volvio-casi-imposible-n5905); [iProUP](https://www.iproup.com/innovacion/27474-expensas-la-tecnologia-como-aliada-para-controlar-los-gastos)
- Puntaje: D3 · T4 · P3 · H3 · F4 · A4 → **Σ 21**

**[P7] Ajuste de alquileres por índices distintos en cada contrato (ICL, IPC u otros) tras la derogación de la ley de alquileres.** Países: AR, y también ES. Evidencia: A/B.
- Los contratos se actualizan según el régimen pactado en cada uno, y la prensa publica cada mes "el aumento confirmado" por tipo de contrato — [Cronista](https://www.cronista.com/economia-politica/murio-la-ley-de-alquileres-el-aumento-confirmado-que-tendran-estos-contratos-en-abril); [Cronista](https://www.cronista.com/economia-politica/sin-ley-de-alquileres-confirman-el-aumento-que-deberan-pagar-los-inquilinos-en-febrero)
- El software para inmobiliarias promete "Cada contrato con su régimen de ajuste (IPC, ICL, semestral, anual). El sistema te avisa qué alquileres hay que actualizar este mes" — [Yo-Facturo](https://yo-facturo.com/blog/sistema-gestion-inmobiliaria-alquileres/); [Develop Argentina, 2026](https://www.developargentina.com/blog/software-inmobiliaria-argentina-2026)
- Mercado Libre ofrece una calculadora de IPC e ICL para el público — [Mercado Libre](https://www.mercadolibre.com.ar/blog/re-calculadora-alquiler-ipc-icl)
- En 2024, por las subas extremas, había quienes preferían el índice de la ley derogada — [Diario de Cuyo](https://www.diariodecuyo.com.ar/economia/Por-las-subas-extremas-para-alquilar-prefieren-el-indice-de-la-ley-derogada-20240419-0079.html)
- En España, un nuevo índice reemplaza al IPC como referencia para la actualización anual de los alquileres — [Idealista](https://www.idealista.com/news/etiquetas/actualizacion-ipc); [Cronista España](https://www.cronista.com/espana/economia-finanzas/se-despide-la-ley-de-alquileres-cuanto-es-lo-maximo-que-los-propietarios-le-podran-aumentar-a-sus-inquilinos)
- Las fuentes se contradicen sobre si la Ley 27.551 sigue vigente. Hay que verificar el marco legal antes de construir algo.
- Puntaje: D4 · T4 · P3 · H3 · F5 · A4 → **Σ 23**

### Inferences
- **El contador es el mejor canal de entrada a las pymes:** cada estudio atiende de 30 a 200 clientes. Un producto para contadores (P1 y P3 primero) tiene alta disposición a pagar, compradores fáciles de alcanzar (colegios profesionales, grupos y newsletters como Blog del Contador) y además sirve para llegar después a sus clientes pyme.
- En consorcios (P5), el software existe y está maduro en Argentina. La cuña sería una **cobranza automática más amable**: recordatorios escalonados, link de pago con Mercado Pago o transferencia, plan de pagos y alerta antes de que la deuda prescriba a los dos años, vendida como complemento para administradores que ya usan otro sistema.
- P7 sirve como producto chico (cálculo, aviso al inquilino y cobro) para **propietarios particulares** que alquilan entre 1 y 5 unidades sin inmobiliaria, un segmento que el software para inmobiliarias no atiende (inferencia).

### Gaps
- No obtuve evidencia sobre productores de seguros (renovaciones, cobranza de cuotas, siniestros por WhatsApp), escribanías (recolección de documentación para escrituras), estudios jurídicos (seguimiento de expedientes en portales judiciales como PJN, MEV o LexNET), leads de inmobiliarias desde portales (Zonaprop, Idealista) ni administradores de fincas en España (juntas, actas, comunicación con vecinos).
- No pude verificar quejas de usuarios de Tango, Xubio o Contabilium entre los contadores.
- **Candidatos sin evidencia verificada (C), puntajes tentativos:**
  - (C20) Productores de seguros: alertas de renovación, cobranza de cuotas y alta de siniestros con fotos por WhatsApp (AR, MX, CO). D4 T4 P4 H3 F4 A4.
  - (C21) Estudios jurídicos chicos: aviso diario de novedades en expedientes de portales judiciales (AR: PJN, MEV; ES: LexNET). D4 T4 P4 H3 F3 A4.
  - (C22) Escribanías y gestorías: checklist y portal de documentos por trámite (AR, ES). D3 T3 P4 H3 F4 A3.
  - (C23) Inmobiliarias chicas: responder en minutos los leads de portales y deduplicarlos (AR, MX, ES). D3 T4 P3 H2 F4 A4.
  - (C24) Administradores de fincas en España: convocatorias, actas y votaciones de comunidades de propietarios. D3 T4 P4 H2 F4 A4.

---

## 6. Educación y comunidad (institutos de idiomas, academias, colegios privados chicos, clubes deportivos, ONG)

### Takeaway
La única evidencia que obtuve es que en Argentina la **morosidad de los clubes de barrio crece porque no tienen cobro digital** (cuota promedio de $23.000, según el titular). El resto de la vertical (institutos de idiomas, academias, colegios, ONG) quedó sin investigar porque se acabaron las búsquedas.

### Cited Findings

**[E1] Clubes de barrio y clubes deportivos que cobran la cuota social en efectivo o a mano, con morosidad creciente.** País: AR. Evidencia: A (solo titular).
- Titular: "Clubes de barrio: la cuota promedia $23.000 y la morosidad crece sin cobros digitales" — [Mercado](https://mercado.com.ar/noticias/clubes-de-barrio-la-cuota-promedia-23-000-y-la-morosidad-crece-sin-cobros-digitales)
- Soluciones disponibles: Mercado Pago Suscripciones (débito recurrente), y en España la domiciliación SEPA para clubes — [MP AR](https://www.mercadopago.com.ar/herramientas-para-vender/suscripciones); [GoCardless](https://gocardless.com/es/guias/consejos/gimnasios-y-clubes-deportivos-domiciliacion-bancaria)
- **Por qué fallan (inferencia):** Mercado Pago Suscripciones no gestiona padrones de socios, grupos familiares, actividades con aranceles distintos, becas ni carnets de acceso.
- Puntaje: D4 · T4 · P2 · H3 · F5 · A3 → **Σ 21**

### Inferences
- La cobranza recurrente con morosidad se repite casi igual en gimnasios (S12), clubes (E1), consorcios (P5) e institutos y colegios (sin verificar). Un **motor de cobranza recurrente con padrón, recordatorios por WhatsApp, link o débito con Mercado Pago y factura automática** podría venderse en varias verticales con ajustes de plantilla.

### Gaps
- Sin evidencia esta sesión. **Candidatos (C), puntajes tentativos:**
  - (C25) Institutos de idiomas y academias de apoyo escolar: matrícula, cuotas, asistencia, recuperación de clases y aviso a los padres (AR, MX, CO, ES). D4 T4 P3 H3 F5 A4.
  - (C26) Colegios privados chicos: cuotas, becas y comunicación con las familias que hoy pasa por grupos de WhatsApp (AR, MX, CO). D4 T3 P4 H3 F4 A3.
  - (C27) ONG: donantes recurrentes, recibos de donación deducibles y rendición a los financiadores (AR, MX, ES). D3 T3 P2 H3 F4 A3.
  - (C28) Profesores particulares (música, apoyo escolar): agenda, cobro por paquete de clases y recordatorios. D3 T4 P2 H2 F5 A4.
  - (C29) Escuelas de fútbol infantil y clubes amateur: inscripciones, aptos físicos con vencimiento y cuotas. D3 T4 P2 H3 F5 A3.

---

## 7. Transversal: problemas que se repiten entre verticales, software usado hoy, quejas y disposición a pagar

### Takeaway
Seis patrones se repiten en todas las verticales:
1. **Cobranza recurrente y morosidad**: gimnasios, clubes, consorcios, alquileres y obras sociales.
2. **WhatsApp como sistema operativo sin estructura**: consultorios, peluquerías, contadores, tiendas de Instagram y oficios.
3. **Facturación electrónica local** que cambia: CFDI 4.0 en México, CAE de ARCA en Argentina, Verifactu en España (aplazado a 2027 y quizás a octubre de 2028).
4. **Repricing por inflación**: listas de proveedores, alquileres, aranceles y plus.
5. **Comisiones de plataformas** que empujan hacia el canal propio: Mercado Libre por encima del 20%, delivery del 25 al 35%, marketplaces de belleza.
6. **Ausencias a turnos y reservas.**

Las señales de disposición a pagar son concretas pero escasas: AgendaPro desde US$19 al mes con 158 reseñas, Bsale desde US$20 al mes, Vroomly hasta más de 100 € al mes, más de 230 ferreterías en Fidel y plantillas veterinarias vendidas en Hotmart.

### Cited Findings

**[T1] Verifactu en España: incertidumbre y adaptación de autónomos y pymes que facturan en Excel o Word.** Evidencia: A.
- Diciembre de 2025: el Gobierno aplazó Verifactu. La obligación pasa al 1 de enero de 2027 para empresas que tributan por el Impuesto de Sociedades y al 1 de julio de 2027 para el resto — [Infoautónomos](https://www.infoautonomos.com/blog/hacienda-retrasa-entrada-vigor-verifactu/); [eldiario.es](https://www.eldiario.es/economia/hacienda-retrasa-ano-entrada-vigor-verifactu-nuevos-sistema-facturacion-pymes-autonomos_1_12813478.html); [Xataka](https://www.xataka.com/legislacion-y-derechos/verifactu-estaba-al-caer-gobierno-acaba-aplazarlo)
- Octubre de 2026: se informa un nuevo aplazamiento **hasta octubre de 2028**, para que coincida con la factura electrónica obligatoria entre empresas. Solo lo vi en dos fuentes, así que hay que confirmarlo en el BOE — [Emprendedores](https://emprendedores.es/gestion/aplazamiento-verifactu-2028/); [Infoautónomos](https://www.infoautonomos.com/blog/retraso-verifactu/)
- La moratoria no afecta a los fabricantes de software de facturación, cuya obligación de adaptarse rige desde julio de 2025 — [Holded](https://www.holded.com/es/blog/hacienda-retrasa-entrada-vigor-verifactu)
- Puntaje: D3 · T5 · P3 · H1 · F3 · A4 → **Σ 19**. Hueco mínimo: Holded, Quipu y muchos otros ya cubren esto, y el aplazamiento resta urgencia.

**[T2] Emitir la factura automáticamente por cada cobro (Mercado Pago, suscripción o transferencia).** País: AR, y en parte MX. Evidencia: B.
- "Cada cobro exitoso genera la factura electrónica con CAE y se la envía al socio por email automáticamente" (promesa de un proveedor) — [Yo-Facturo](https://yo-facturo.com/blog/sistema-facturacion-gimnasio-suscripciones/)
- Puntaje: D3 · T5 · P3 · H2 · F4 · A4 → **Σ 21**

**[T3] Sobrecarga de WhatsApp en todas las verticales: el mismo canal sirve para turnos, pedidos, cobros y consultas.** Evidencia: B.
- Abundan las guías de proveedores de WhatsApp por vertical: consultorios, clínicas, contadores y turnos — [Cliengo, consultorios](https://guiawabusiness.cliengo.com/whatsapp-consultorios); [Cliengo, clínicas](https://guiawabusiness.cliengo.com/whatsapp-para-clinicas); [Cliengo, contadores](https://guiawabusiness.cliengo.com/whatsapp-para-contadores); [Wati CO](https://www.wati.io/geo-colombia-es/una-plataforma-de-whatsapp-para-reducir-ausencias-y-organizar)
- Puntaje: D4 · T5 · P3 · H1 · F3 · A4 → **Σ 20**. Como categoría genérica (bandeja o chatbot de WhatsApp) está saturada; solo vale como parte de un flujo vertical.

**Software usado hoy y quejas encontradas:**
- **AgendaPro**: 4,8/5 con 158 opiniones y precio desde US$19; no tiene plan gratuito permanente. No hallé quejas específicas — [Capterra ES](https://www.capterra.es/software/218709/agendapro)
- **Fudo**: soporte nocturno ausente y facturación en México problemática, según una reseña — [Software Advice](https://www.softwareadvice.co.uk/software/500642/FUDO)
- **Bsale**: integración con Shopify difícil de activar y cobro desde el primer día; opiniones de empleados de 1,5 de 5 — [Shopify App Store](https://apps.shopify.com/bsale/reviews); [Indeed](https://cl.indeed.com/cmp/Bsale)
- **Volki** (veterinarias): no envía recordatorios solo — [Capterra](https://www.capterra.com/p/240877/Volki/)
- **Tiendanube con Mercado Libre**: sincronización en un solo sentido — [Ayuda Tiendanube](https://ayuda.tiendanube.com/es_ES/canales-de-ventas/como-vincular-mi-cuenta-de-mercado-libre-con-mi-tienda)
- **Software para talleres**: las versiones gratuitas son limitadas y no tienen soporte ni integraciones — [Vroomly](https://www.vroomly.com/es/professionals/fonctionnalites/programa-taller-mecanico)

### Inferences
- El patrón ganador para un fundador solo no es "un ERP más" sino **un flujo vertical estrecho** que combine tres piezas locales que los productos en inglés no traen: (a) WhatsApp como interfaz, (b) Mercado Pago o transferencia como medio de cobro, y (c) la factura local (CAE de ARCA, CFDI) como cierre.
- La inflación en Argentina, aunque menor que en 2023 y 2024 (no lo verifiqué en esta sesión), sigue generando tareas de **repricing y reajuste** cada mes en comercios, alquileres y aranceles de salud. Cualquier automatización de "recalcular, avisar y cobrar el nuevo monto" se aplica en varias verticales.
- Los precios de referencia observados (US$19–20 al mes para software de agenda o integración y hasta más de 100 € al mes para talleres en España) sugieren un **techo de US$10–40 al mes** para microempresas en LATAM y algo más en España. Es una inferencia a partir de pocos datos.

### Gaps
- Faltan: los precios de la API de WhatsApp Business tras el cambio de Meta a cobro por mensaje (anunciado para 2025, sin verificar), la factura electrónica de la DIAN en Colombia (documento equivalente POS), la boleta electrónica del SII en Chile, los comprobantes de la SUNAT en Perú, las quejas de usuarios de Alegra, Siigo, Tango, Contabilium, Xubio y Holded, y las encuestas de CEPYME y Confecámaras. Los temas de Reddit y de grupos de Facebook no aparecieron en las búsquedas.
- Una cifra que circuló en la cobertura del aplazamiento de Verifactu ("solo un 8% de pymes y autónomos había iniciado la implantación" a mediados de noviembre de 2025) no pude atribuirla a una fuente concreta. No usarla sin verificar.
- **Candidatos transversales sin evidencia (C), puntajes tentativos:**
  - (C30) Leer y conciliar automáticamente los comprobantes de transferencia (capturas) contra el extracto bancario o Mercado Pago (AR, MX, CO). D4 T5 P3 H3 F3 A4.
  - (C31) Gestión de cheques electrónicos (e-cheq) y cheques diferidos recibidos y emitidos (AR). D3 T4 P3 H3 F4 A4.
  - (C32) Documento equivalente POS electrónico de la DIAN para tenderos y comercios chicos (CO). D4 T5 P3 H2 F3 A3.
  - (C33) Costo y complejidad de la API oficial de WhatsApp para mandar recordatorios desde una pyme (LATAM). D3 T5 P3 H2 F3 A4.

---

## 8. Síntesis: ranking y top 10 problemas

### Takeaway
Con la evidencia disponible, los mejores candidatos para una sola persona con IA y poco capital son las herramientas verticales que **recuperan dinero o ahorran horas de forma medible**, con compradores fáciles de identificar en grupos o colegios, y que combinan WhatsApp, Mercado Pago y la factura local. Los primeros puestos están en Argentina, que es el país con más evidencia en esta sesión.

### Cited Findings
- Los puntajes siguientes se basan en la evidencia citada en las secciones 1 a 7. Las fuentes están en cada ficha.

**Tabla de problemas con evidencia (niveles A o B), ordenada por Σ.** Los puntajes son juicio del investigador:

| ID | Problema | País | D | T | P | H | F | A | Σ |
|---|---|---|---|---|---|---|---|---|---|
| R1 | Repricing masivo desde listas de proveedores | AR | 5 | 4 | 4 | 4 | 4 | 4 | 25 |
| P1 | Recolección de documentación de clientes de estudios contables | MX/AR/RD | 5 | 4 | 4 | 3 | 4 | 5 | 25 |
| R3 | Rentabilidad real por publicación en Mercado Libre | AR/MX | 4 | 5 | 3 | 3 | 4 | 5 | 24 |
| R5 | Evidencia contra devoluciones fraudulentas en Mercado Libre | AR/MX | 4 | 4 | 3 | 4 | 4 | 5 | 24 |
| F6 | Reserva directa confiable con seña para cabañas | AR | 4 | 4 | 3 | 4 | 5 | 4 | 24 |
| S1 | Ausentismo en consultorios | AR/MX/CO/ES | 4 | 5 | 3 | 2 | 5 | 4 | 23 |
| S2 | Seguimiento de cobros atrasados de obras sociales | AR | 5 | 4 | 3 | 4 | 3 | 4 | 23 |
| S12 | Cobro recurrente y morosidad en gimnasios y estudios | AR/MX/ES | 4 | 4 | 4 | 3 | 4 | 4 | 23 |
| R6 | Pedidos por Instagram y WhatsApp sin registro | MX/AR/CO/PE | 3 | 5 | 2 | 3 | 5 | 5 | 23 |
| F1 | Canal propio frente a comisiones de delivery | AR/PE/MX | 5 | 5 | 3 | 2 | 4 | 4 | 23 |
| F3 | Margen real y conciliación de liquidaciones de apps de delivery | AR/PE/MX | 4 | 4 | 3 | 4 | 4 | 4 | 23 |
| P2 | Calendario de vencimientos multi-cliente | RD/MX/AR | 4 | 4 | 4 | 2 | 4 | 5 | 23 |
| P3 | Consultas repetitivas de clientes a contadores por WhatsApp | AR | 4 | 4 | 3 | 3 | 4 | 5 | 23 |
| P4 | Facturación multi-cliente para contadores | AR | 4 | 4 | 4 | 2 | 4 | 5 | 23 |
| P5 | Morosidad en expensas y cuotas de administración | AR/CO | 5 | 4 | 4 | 2 | 4 | 4 | 23 |
| P7 | Ajuste de alquileres por índice en cada contrato | AR/ES | 4 | 4 | 3 | 3 | 5 | 4 | 23 |
| S3 | Vencimientos de autorizaciones de terapias | AR | 5 | 3 | 3 | 4 | 3 | 4 | 22 |
| S9 | Agenda en libreta y ausencias en peluquerías | MX/ES | 4 | 5 | 2 | 2 | 5 | 4 | 22 |
| R4 | Reputación, reclamos y retención de fondos en Mercado Libre | MX/AR/UY | 4 | 4 | 3 | 3 | 3 | 5 | 22 |
| R7 | Conciliación de transferencias y QR con cada pedido | MX/AR | 4 | 5 | 3 | 3 | 3 | 4 | 22 |
| R8 | Precio según medio de pago y cuotas | AR | 3 | 5 | 2 | 3 | 5 | 4 | 22 |
| O2 | Aprobación de trabajos por WhatsApp en talleres | LATAM/ES | 3 | 4 | 3 | 4 | 5 | 3 | 22 |
| S4 | Cobro de plus o copago | AR | 3 | 4 | 2 | 3 | 5 | 4 | 21 |
| S5 | Carga en el portal de cada obra social | AR | 4 | 4 | 3 | 4 | 2 | 4 | 21 |
| S6 | CFDI de salud que hace perder la deducción al paciente | MX | 3 | 5 | 3 | 2 | 4 | 4 | 21 |
| S10 | Reserva directa sin comisión para salones | MX | 3 | 4 | 3 | 2 | 5 | 4 | 21 |
| S11 | Recordatorios de vacunas en veterinarias | LATAM | 3 | 3 | 3 | 3 | 5 | 4 | 21 |
| R2 | Sobreventa multicanal | AR/MX/CL | 4 | 4 | 4 | 2 | 3 | 4 | 21 |
| O1 | Órdenes de trabajo en papel en talleres | ES/CO/MX | 4 | 4 | 3 | 3 | 4 | 3 | 21 |
| O3 | Presupuestos escritos para oficios | AR | 3 | 5 | 2 | 3 | 5 | 3 | 21 |
| P6 | Transparencia de la liquidación de expensas | AR | 3 | 4 | 3 | 3 | 4 | 4 | 21 |
| E1 | Cuota social de clubes de barrio | AR | 4 | 4 | 2 | 3 | 5 | 3 | 21 |
| T2 | Factura automática por cada cobro | AR | 3 | 5 | 3 | 2 | 4 | 4 | 21 |
| F2 | Pedidos de clientela fija por WhatsApp o teléfono | AR | 3 | 4 | 3 | 2 | 4 | 4 | 20 |
| F5 | Doble reserva entre plataformas | AR/ES | 4 | 3 | 3 | 3 | 3 | 4 | 20 |
| O4 | Cobro de presupuesto y desplazamiento conforme a la ley | ES | 3 | 4 | 2 | 3 | 5 | 3 | 20 |
| R9 | Consultas de precio y stock por WhatsApp en comercio físico | AR | 3 | 5 | 2 | 2 | 4 | 4 | 20 |
| T3 | WhatsApp genérico | todos | 4 | 5 | 3 | 1 | 3 | 4 | 20 |
| S8 | Topes del monotributo | AR | 2 | 5 | 2 | 1 | 5 | 4 | 19 |
| F4 | Autofacturación CFDI en restaurantes | MX | 3 | 4 | 3 | 3 | 3 | 3 | 19 |
| F7 | Gestión de repartidores propios | PE | 3 | 3 | 3 | 3 | 4 | 3 | 19 |
| T1 | Verifactu | ES | 3 | 5 | 3 | 1 | 3 | 4 | 19 |
| S7 | Separar CFDI entre aseguradora y copago | MX | 3 | 3 | 3 | 3 | 3 | 3 | 18 |
| S13 | Disputas por bajas y cobros en gimnasios | ES | 3 | 3 | 3 | 2 | 4 | 3 | 18 |
| R10 | Conector entre ERP local y tienda online | CL | 3 | 3 | 3 | 3 | 3 | 3 | 18 |

En total hay **45 problemas con evidencia (A o B)** y **33 candidatos sin verificar (C1 a C33)**, listados en los Gaps de cada sección: **78 en total**.

### Inferences

**Top 10.** Elegí considerando el puntaje, el encaje con un fundador solo que trabaja con IA, la evidencia disponible y la diversidad de verticales:

1. **[R1] Repricing con IA desde listas de proveedores (ferreterías, corralones, autopartes; AR).** Dolor mensual garantizado por la inflación, los ERP exigen listas ya normalizadas y emparejar formatos heterogéneos de PDF o Excel es justo donde la IA ahorra horas. Además hay señal de que pagan (más de 230 ferreterías en un solo sistema).
2. **[P1 + P3] Portal de recolección de documentación y respuestas automáticas para estudios contables (AR, MX).** Alta disposición a pagar, compradores muy accesibles (colegios, newsletters) y efecto multiplicador: cada contador da acceso a decenas de pymes.
3. **[R5] Expediente de evidencia contra devoluciones fraudulentas en Mercado Libre (AR, MX).** Recupera dinero de forma medible, casi no hay herramientas específicas, el MVP es simple (fotos o video asociados a cada venta) y los vendedores se alcanzan fácil. Riesgo: depender de la plataforma.
4. **[R3] Calculadora y monitor de rentabilidad real por publicación en Mercado Libre (AR, MX).** Comisiones por encima del 20% que cambian por provincia y por reglas nuevas; el vendedor no sabe qué publicaciones pierden plata. Se construye en semanas con la API de Mercado Libre.
5. **[F6 + F5] Reserva directa confiable con seña por Mercado Pago y calendario unificado para complejos de 2 a 10 cabañas (AR).** El dolor es estacional pero fuerte (estafas, seña por WhatsApp, doble reserva), los channel managers no encajan con este tamaño y es fácil de construir.
6. **[S2 + S3] Cuenta corriente con obras sociales y alertas de autorizaciones para prestadores individuales (kinesiología, psicología, discapacidad; AR).** Es el dolor más fuerte y documentado de la investigación (atrasos de 4 a 5 meses, cortes de prestación por autorizaciones) y nadie lo resuelve para el profesional individual. Riesgo: que su disposición a pagar esté golpeada.
7. **[F3] Conciliador de liquidaciones de PedidosYa, Rappi y DiDi con margen real por canal y por promoción (AR, PE, MX).** Las comisiones de hasta el 35% son opacas, y una herramienta analítica evita la saturada categoría de menú digital y punto de venta.
8. **[S12 + E1 + P5] Motor de cobranza recurrente con padrón, recordatorios por WhatsApp, Mercado Pago o débito y factura automática (gimnasios, clubes, consorcios; AR).** Es el patrón que más se repite entre verticales: se construye una vez y se vende en varias con plantillas.
9. **[P7] Ajuste de alquileres por índice, aviso al inquilino y cobro para propietarios particulares con 1 a 5 unidades (AR, ES).** Tarea mensual obligatoria y confusa por la cantidad de índices. El software para inmobiliarias no apunta al propietario particular y es muy fácil de construir.
10. **[O2 + O1] Presupuesto con fotos y aprobación del cliente por WhatsApp para talleres mecánicos (LATAM, ES).** El taller trabaja en libreta, el hueco en LATAM es razonable, el MVP sale en semanas y deja constancia ante disputas. La evidencia es más débil y conviene validar con entrevistas.

### Gaps
- Este ranking se apoya sobre todo en evidencia de Argentina. México, España, Colombia, Chile y Perú están subrepresentados porque las búsquedas se agotaron. Antes de decidir conviene: (1) buscar en Reddit (r/argentina, r/mexico, r/spain, r/emprendedores) y en grupos de Facebook las quejas sobre R1, R5, F6 y S2; (2) leer reseñas completas en Capterra y G2 de Tango, Alegra, Siigo, Bsale, Holded, Contabilium y Xubio; (3) verificar los candidatos C15 (presupuestos de corralón), C20 (productores de seguros), C21 (expedientes judiciales) y C25 (institutos de idiomas), que pueden tener puntajes altos.
- No obtuve precios ni tasas de conversión de herramientas parecidas en LATAM más allá de AgendaPro, Bsale y Vroomly, así que la disposición a pagar está estimada de forma indirecta.
- Para continuar hace falta más presupuesto de búsquedas (variable CLAUDE_CODE_MAX_WEB_SEARCHES_PER_SESSION) y permitir en la red de la sesión los dominios de prensa y reseñas (ambito.com, iprofesional.com, perfil.com, capterra.com, mercado.com.ar, emprendedores.es, elcontribuyente.mx, forbesargentina.com, entre otros), para poder leer las páginas completas.
