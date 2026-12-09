# Quejas sobre software existente y usuarios desatendidos (subidas de precio, cierres, productos degradados) — 2024-2026

> **Cómo se hizo y qué límites tiene.** Las notas se hicieron el 9-dic-2026 con unas 38 búsquedas web. La búsqueda se cortó al agotarse el límite de 200 búsquedas compartido por todos los agentes de la sesión. WebFetch no pudo abrir los rastreadores de cierres (appbreakup.com, pixlrun.com, shutdownwatch.com) ni saaspare.org: el DNS de la sesión los bloquea. Por eso todas las citas vienen de los resúmenes de búsqueda y no de leer cada página entera. Las citas literales se dejan en su idioma original.
> **Resultado:** hay **45 problemas con evidencia y URL** (P1-P45). En los apartados "Gaps" hay **otros 22 candidatos (C1-C22) sin verificar**, para comprobarlos en otra ronda. No llegué a los 60 verificados que se pedían.
> **Escala de puntuación (1-5, son inferencias mías):** D = Dolor · T = Tamaño · P = Disposición a pagar · H = Hueco en el mercado (5 = no hay buena solución) · F = Facilidad para construir (5 = un MVP en semanas con una persona + IA) · A = Acceso a clientes. El total es sobre 30.
> **Marcas:** [ANTIGUO] = evidencia anterior a 2025. [DÉBIL] = una sola fuente, fuente interesada (competidor) o solo un listado.

---

## 1. ¿Qué herramientas populares (pymes, freelancers, creadores, consumidores) acumulan más quejas recurrentes en reseñas de 1-2 estrellas, y de qué se quejan exactamente?

### Takeaway
Las quejas que más se repiten en reseñas no tratan de funciones que falten. Tratan de **facturación que sube sin aviso o sin dar más valor**: modelos por "perfil activo", módulos de pago aparte, comisiones de marketplace, permanencias con penalización y subidas justo después de renovar un plan anual. Detrás va casi siempre un **soporte lento o inexistente** (Klaviyo, HoneyBook, Mindbody, Fresha, Holded, Lemon Squeezy). Quien sufre es el negocio pequeño o el usuario "ligero", que paga por funciones que no usa.

### Cited Findings

#### P1 · Klaviyo: cobrar por "perfiles activos" disparó la factura de email de tiendas pequeñas
- **Descripción:** Klaviyo pasó a facturar por todos los perfiles activos, no solo por los contactos a los que se envía. Con eso, la factura de tiendas Shopify con listas grandes y poco activas se multiplicó.
- **Quién lo sufre:** tiendas Shopify/DTC pequeñas y medianas con listas acumuladas durante años.
- **Evidencia:**
  - Desde el 18-feb-2025 Klaviyo aplica "profile compliance" a las cuentas legacy. Según Shopifreaks, la subida inicial tuvo un tope del 25% "para dar tiempo a limpiar listas". — [Shopifreaks](https://www.shopifreaks.com/klaviyo-price-hike-january-2025-klaviyo-just-got-more-expensive-for-many-small-businesses/)
  - Los planes suben de nivel solos cuando se pasa el límite de perfiles activos. — [TargetBay](https://targetbay.com/blog/klaviyo-pricing-increase/)
  - Una reseña de la app en la Shopify App Store (la app tiene unas 2.572 reseñas) cuenta que la factura pasó de **$100 a $860/mes**. — [Shopify App Store](https://apps.shopify.com/reviews/1654229)
  - Hilo "Anyone else getting screwed by Klaviyo's pricing?": un comerciante paga por más de 50K perfiles cuando solo unos 15K están activos. — [Shopify Community](https://community.shopify.com/t/anyone-else-getting-screwed-by-klaviyos-pricing/561275)
  - El precio es la queja nº1: aparece en el 39% de 300 reseñas analizadas [DÉBIL: el análisis lo hizo Omnisend, competidor]. — [Omnisend](https://www.omnisend.com/blog/klaviyo-reviews-research)
  - Klaviyo contesta en las reseñas que "no cambia su modelo de siempre". — [Shopify App Store](https://apps.shopify.com/reviews/1660646)
- **Soluciones actuales y por qué fallan:** Omnisend, Dotdigital, Brevo y Mailchimp se anuncian como alternativas ([Dotdigital](https://dotdigital.com/blog/whats-happening-with-klaviyo-pricing)). Pero migrar flujos y segmentos cuesta mucho, y casi todas cobran también por contacto. Mailchimp, además, ha recortado sus planes (ver P8).
- **Puntuación:** D4 · T4 · P4 · H2 · F2 · A4 → **20**
- **Idioma:** EN (también tiendas Shopify de España/LatAm)

#### P2 · Klaviyo: perfiles bot o inactivos inflan el tramo de facturación y nadie los limpia de forma automática
- **Descripción:** perfiles creados por bots o spam a través de la integración con Shopify, y perfiles dormidos, empujan la cuenta al siguiente tramo de precio.
- **Quién lo sufre:** los mismos comerciantes de P1, sobre todo los que tienen formularios de alta abiertos.
- **Evidencia:**
  - Hay reseñas que culpan de la subida a perfiles creados por bots desde la integración con Shopify. — [Shopify App Store](https://apps.shopify.com/reviews/2400594)
  - Otra reseña cuenta que tuvo que bajar de 30k a 15k perfiles después de una subida de 8x. — [Shopify App Store](https://apps.shopify.com/reviews/1668865)
  - Klaviyo responde que quiere que el cliente conserve "los perfiles que generan ingresos". Es decir, la limpieza le toca al comerciante. — [Shopify App Store](https://apps.shopify.com/reviews/1654229)
- **Soluciones actuales y por qué fallan:** limpieza manual de segmentos dentro de Klaviyo. Los verificadores de email genéricos (inferencia, no verificado aquí) no automatizan la supresión según el umbral de facturación ni bloquean bots en el alta.
- **Puntuación:** D4 · T3 · P4 · H3 · F4 · A4 → **22**
- **Idioma:** EN

#### P3 · HoneyBook: el CRM "todo en uno" de los freelancers creativos subió hasta un 89% y no hay plan ligero
- **Descripción:** fotógrafos, organizadores de bodas y diseñadores pagan por un paquete cada vez más grande que no usan entero.
- **Quién lo sufre:** freelancers y microestudios creativos en EE. UU.
- **Evidencia:**
  - El plan Starter sube un **89% ($19 → $36/mes)**, Essentials ~51% y Premium ~63% [no pude confirmar la fecha exacta; parece de 2024-2025]. — [Fstoppers](https://fstoppers.com/business/honeybooks-price-hike-coming-heres-what-need-know-and-how-save-690584)
  - Reseñas en Trustpilot: "There are alot of great features that have been added, but I dont use them or need them. I wish there was a lower price option for people like me". También: "The price increase happened about 2 days after I paid my ANNUAL fee last year", con negativa a devolver el dinero. — [Trustpilot HoneyBook](https://www.trustpilot.com/review/honeybook.com?page=6)
  - Hilo en la comunidad oficial: "disappointed by recent price hikes — a tough blow for small businesses". Un usuario dice que se pasará a algo más barato porque "I can't justify that continuous huge price jumps". — [HoneyBook Community](https://community.honeybook.com/business-talk-46/disappointed-by-recent-price-hikes-a-tough-blow-for-small-businesses-4320)
  - El CEO lo presenta como una inversión que "powers our next chapter of growth". — [HoneyBook blog](https://www.honeybook.com/blog/the-evolution-of-honeybook)
- **Soluciones actuales y por qué fallan:** existen Dubsado, Bonsai y 17hats (conocimiento previo, no verificado aquí). En inglés el mercado está lleno. En español no encontré un equivalente claro (ver Gaps).
- **Puntuación:** D3 · T3 · P3 · H2 (EN) / 4 (ES) · F4 · A3 → **18 EN / 20 ES**
- **Idioma:** EN (el hueco está en ES)

#### P4 · Mindbody: módulos extra, subidas tras el periodo inicial, permanencia con penalización y soporte lento
- **Descripción:** el software para estudios de yoga, pilates y fitness se encarece con módulos y comisiones. Salir de él es caro.
- **Quién lo sufre:** estudios boutique de fitness y bienestar, gimnasios pequeños.
- **Evidencia:**
  - Reseñas en Capterra: "costs increased over time with the add-ons" y "got really expensive… card processing fees the biggest expense". El resumen de Capterra destaca esperas largas al teléfono y seguimientos lentos. — [Capterra Mindbody](https://www.capterra.com/p/40229/MINDBODY/reviews/?page=17)
  - Quejas ante el BBB en 2026 por una "significant price increase after six months" y por una penalización de salida que no se explicaba con claridad [DÉBIL: fuente con un solo punto de vista]. — [Vibefam](https://vibefam.com/mindbody-reviews-reddit-2026/)
  - Un competidor dice que los add-ons y las subidas empujan a clientes a irse [DÉBIL: marketing de WellnessLiving]. — [WellnessLiving](https://www.wellnessliving.com/blog/mindbody-pricing-driving-clients-change-software)
- **Soluciones actuales y por qué fallan:** hay muchos competidores (WellnessLiving, Punchpass, Vibefam). Fallan en lo mismo: tarifas por módulos y procesamiento de pagos propio.
- **Puntuación:** D4 · T3 · P4 · H2 · F3 · A3 → **19**
- **Idioma:** EN / ES

#### P5 · Fresha: de "gratis" a suscripción, más un 20% de comisión por clientes del marketplace, incluso si el salón ya los conocía
- **Descripción:** salones y barberías pagan comisión por clientes que en realidad consiguieron ellos mismos.
- **Quién lo sufre:** peluquerías, barberías, centros de estética y spas pequeños.
- **Evidencia:**
  - Fresha pasa a una suscripción mensual "that bundles core features and customer support". — [Fresha](https://www.fresha.com/pricing-update)
  - Según terceros: Independent a $19,95/mes y Team a $14,95 por profesional reservable. — [GlossGenius](https://glossgenius.com/blog/fresha-pricing)
  - Un salón cuenta que le cobraron el 20% de la cita de una clienta que había captado él, porque la clienta buscó su nombre en el marketplace. Fresha dice que el fee "applies only to the first appointment of new clients we bring to you via the Fresha marketplace". — [Pabau, reseñas de Fresha](https://pabau.com/blog/fresha-reviews/); [Fresha pricing](https://fresha.com/pricing)
  - El precio es el tema más comentado en las reseñas [DÉBIL: el análisis es de Pabau, competidor]. — [Pabau](https://pabau.com/blog/fresha-reviews/)
- **Soluciones actuales y por qué fallan:** Salonist, Pabau, Zenoti y GlossGenius compiten con él, pero sus precios por profesional suben con el tamaño del negocio.
- **Puntuación:** D4 · T4 · P3 · H2 · F3 · A4 → **20**
- **Idioma:** EN / ES

#### P6 · Holded (España): el precio sube después de la promoción y obliga a comprar módulos y "gemas" extra, con soporte criticado
- **Quién lo sufre:** autónomos y pymes españolas.
- **Evidencia:**
  - "Al final necesitas comprar paquetes extras y gemas por lo que el precio acaba subiendo bastante del inicial." — [Capterra ES](https://www.capterra.es/software/153384/holded)
  - El precio base sube a los tres meses y los módulos se pagan aparte. — [Finom](https://finom.co/es-es/blog/holded-precios/)
  - "varios usuarios se han quejado del servicio de atención al cliente y soporte técnico". — [Jibble](https://www.jibble.io/es/resenas/holded)
  - Contrapeso: nota de 4,6/5 en Capterra y 4,2/5 con unas 2.400 opiniones según la página oficial de Holded. — [Holded opiniones](https://www.holded.com/es/opiniones)
- **Soluciones actuales y por qué fallan:** el mercado español de facturación y ERP está muy lleno (ver P41). Lo que más duele es el coste de los módulos cuando el negocio crece.
- **Puntuación:** D3 · T3 · P3 · H2 · F3 · A3 → **17**
- **Idioma:** ES

#### P7 · Lemon Squeezy después de la compra de Stripe: tickets sin respuesta, pagos retenidos y revisiones de cuenta
- **Descripción:** los vendedores indie de software y productos digitales que eligieron Lemon Squeezy como merchant of record (MoR) se quejan del soporte y de los pagos desde la adquisición.
- **Quién lo sufre:** indie hackers y creadores que venden plantillas, ebooks o SaaS pequeños, muchos fuera de EE. UU.
- **Evidencia:**
  - Stripe compró Lemon Squeezy en julio de 2024. — [TechCrunch](https://techcrunch.com/2024/07/26/stripe-acquires-payment-processing-startup-lemon-squeezy/?rand=23331)
  - Reseñas en Trustpilot: un ticket ignorado durante 3 meses (Stripe confirmó que el fallo era de Lemon Squeezy al no enviar los fondos). Otro vendedor esperó 2 semanas sin respuesta a preguntas urgentes. — [Trustpilot Lemon Squeezy](https://fi.trustpilot.com/review/lemonsqueezy.com)
  - Los pagos salen el 14 y el 28 de cada mes, con 13 días de retención. Las transferencias internacionales pagan un 1%, y PayPal internacional un 3% hasta $30 [DÉBIL: blog de Payhip, competidor]. — [Payhip](https://payhip.com/blog/lemon-squeezy-alternatives/)
- **Soluciones actuales y por qué fallan:** ver P37: la ruta de migración de Stripe no cubre todas las funciones.
- **Puntuación:** D4 · T3 · P4 · H3 · F3 · A4 → **21**
- **Idioma:** EN / ES (los creadores hispanos usan MoR porque Stripe no está en su país; ver P42)

### Inferences
- El patrón que más se repite es **"pago por algo que no uso o que no controlo"**: perfiles bot (P2), funciones nuevas que no necesito (P3), add-ons (P4, P6) o comisiones por clientes propios (P5). Esto da pie a dos tipos de producto: (a) **herramientas de ahorro** que se enganchan al incumbente (limpieza de perfiles, auditoría de comisiones) y (b) **versiones "lite" con precio fijo** para el usuario ligero.
- Las herramientas de ahorro (tipo P2) tienen ventaja para un fundador solo: se venden con el ROI ("te ahorro $X/mes"), se distribuyen por marketplaces como la Shopify App Store y no obligan a reemplazar al incumbente.
- En los verticales de servicios (salones, estudios), lo que se repite es el lock-in contractual y las comisiones, no la falta de funciones. Un producto que prometa "sin permanencia, sin comisión de marketplace, precio fijo" tiene un mensaje claro, aunque compita en un mercado lleno.

### Gaps
- No pude abrir las páginas de reseñas (G2, Capterra, Trustpilot, App Store, Google Play, Chrome Web Store) para contar reseñas de 1-2 estrellas ni sacar puntuaciones medias. Las cifras que aparecen (2.572 reseñas de Klaviyo, 2.400 de Holded) salen de títulos o resúmenes de búsqueda.
- No llegué a buscar quejas en las tiendas de apps de consumo (Google Play / App Store) ni en las reseñas de plugins de WordPress y extensiones de Chrome, por falta de presupuesto de búsqueda.
- HoneyBook: no pude confirmar el año exacto de la subida del 89% ni si el servicio solo está disponible en EE. UU. y Canadá (lo creo por conocimiento previo, sin verificar). Ese dato es clave para confirmar el hueco en español.

---

## 2. ¿Qué subidas de precio o cambios de plan de 2024-2026 enfadaron tanto a los usuarios que ahora buscan alternativas?

### Takeaway
2025-2026 fue la época del **"impuesto IA"**. Microsoft 365, Google Workspace, Slack y Adobe metieron IA a la fuerza y subieron precios. A la vez, los planes gratuitos de herramientas usadas por micro-usuarios **se recortaron** (Mailchimp, Postman, Teachable, Evernote), y los modelos de cobro **pasaron a ser por consumo** (Descript con media minutes, WhatsApp por mensaje, Klaviyo por perfil). Casi todos estos casos tienen alternativas maduras en inglés. Los huecos reales están en segmentos concretos: micro-remitentes de email, LatAm con WhatsApp y equipos pequeños.

### Cited Findings

#### Contexto general
- 79% de los responsables de TI encontraron una subida de precio al renovar en los últimos 12 meses, sobre todo por meter IA en el paquete (índice Zylo, citado por terceros) [DÉBIL: blogs con cifras que se contradicen]. — [ReadSignal](https://www.readsignal.io/article/saas-ai-bundling-tax-34-percent-enterprise-cost-shock-2026); [Spyglass](https://www.spyglassci.com/blog/saas-pricing-changes-july-2026)
- Salesforce, Microsoft, Google y Atlassian volvieron a subir precios en 2025. — [SaaStr](https://www.saastr.com/salesforce-microsoft-google-and-atlassian-all-raise-prices-again-in-2025-hooray/)
- Las alternativas open source y self-hosted se posicionan como opción "sin impuesto IA" para 2026. — [Droptica](https://www.droptica.com/blog/great-saas-escape-why-2026-year-take-back-your-software/)

#### P8 · Mailchimp recortó el plan gratis (250 contactos / 500 envíos al mes)
- **Quién lo sufre:** clubes, asociaciones, ONG pequeñas, newsletters personales y microtiendas.
- **Evidencia:**
  - El plan gratis pasó de 500 contactos y 1.000 envíos a 250 contactos y 500 envíos. Las fuentes no coinciden en la fecha exacta (sept-2025 o enero). — [Brevo](https://www.brevo.com/blog/mailchimp-price-increase/); [Beehiiv](https://www.beehiiv.com/blog/navigating-mailchimp-s-new-free-limits-essential-updates-for-newsletter-owners)
  - Según terceros, los planes legacy (cuentas anteriores a mayo de 2019) suben un 11-13% a partir del 13-abr-2026. No apareció el aviso original de Mailchimp [DÉBIL]. — [Benchmark Email](https://www.benchmarkemail.com/blog/mailchimp-pricing/)
- **Soluciones actuales y por qué fallan:** Brevo, MailerLite, Sender, Moosend y EmailOctopus. Casi todo lo que se publica sobre ellas es marketing de los propios proveedores. El hueco está menos en el precio y más en la sencillez y el idioma para organizaciones no técnicas.
- **Puntuación:** D3 · T4 · P2 · H2 · F4 · A3 → **18**
- **Idioma:** EN / ES

#### P9 · Mailchimp quitó las automatizaciones del plan gratis (1-jun-2025)
- **Quién lo sufre:** microtiendas que solo querían un email de bienvenida o de carrito abandonado.
- **Evidencia:** "From 1st June 2025, only users on Mailchimp's paid plan will be able to use their email automation feature." — [EmailOctopus](https://emailoctopus.com/blog/mailchimp-update-no-more-automated-email-on-free-plan)
- **Soluciones actuales y por qué fallan:** las mismas que en P8 [la fuente es competidora].
- **Puntuación:** D3 · T4 · P2 · H2 · F4 · A3 → **18**
- **Idioma:** EN / ES

#### P10 · QuickBooks Online sube Essentials, Plus y Advanced para las renovaciones desde el 1-ago-2026
- **Quién lo sufre:** pymes de EE. UU. y sus contables.
- **Evidencia:**
  - Anuncio oficial de Intuit: cambian los precios de Essentials, Plus y Advanced para las renovaciones desde el 1-ago-2026. — [QuickBooks Blog](https://quickbooks.intuit.com/r/product-update/quickbooks-price-changes/)
  - Las estimaciones de terceros van del 13% al 70% según el plan y se contradicen entre sí. — [Beancount.io](https://beancount.io/blog/2026/08/17/quickbooks-online-price-hike-2026-migrate-before-renewal-guide)
- **Soluciones actuales y por qué fallan:** Xero, Zoho Books y Wave (conocimiento previo). La contabilidad es un terreno difícil para un fundador solo: integraciones bancarias, impuestos y la confianza del contable.
- **Puntuación:** D4 · T5 · P4 · H1 · F1 · A2 → **17**
- **Idioma:** EN

#### P11 · QuickBooks Desktop: subidas año tras año que los pequeños despachos contables ya no pueden pagar
- **Evidencia:**
  - Un despacho de dos personas: "this pricing is no longer affordable for us so we will be looking for an alternative". Otro: las subidas "make it hard for small accounting business like mine to continue". — [QuickBooks Community](https://quickbooks.intuit.com/community/other-questions-36/2026-massive-price-increase-110464)
  - En Canadá, el Desktop Accountant Bundle tiene su propia subida desde el 1-oct-2026. — [Intuit CA](https://quickbooks.intuit.com/ca/resources/accountants/quickbooks-desktop-accountant-bundle-price-change-faq/)
- **Puntuación:** D4 · T3 · P4 · H2 · F1 · A3 → **17**
- **Idioma:** EN

#### P12 · Microsoft 365 Personal/Family: +$3 al mes por Copilot, y el plan "Classic" sin IA está escondido
- **Evidencia:**
  - Personal pasa de $7 a $10/mes y Family de $10 a $13 (enero 2025). — [TechSpot](https://techspot.com/news/106397-microsoft-365-personal-family-plans-now-include-ai.html)
  - El plan Classic sin IA solo se ofrece "por tiempo limitado". Titular de The Register: "pay up or opt out (if you can find the button)". — [The Register](https://www.theregister.com/2025/02/07/microsoft_365_price_rises/)
  - PCWorld lo llama "a forced integration of AI". — [PCWorld](https://www.pcworld.com/article/2581179/microsoft-follows-google-with-price-bump-forced-ai-365-bundles.html)
- **Puntuación:** D2 · T5 · P2 · H1 · F1 · A2 → **13**
- **Idioma:** EN / ES

#### P13 · Google Workspace: +$2 por usuario con Gemini incluido a la fuerza; para quitar la IA hay que hablar con soporte
- **Evidencia:**
  - Business Standard pasa de $12 a $14 por usuario y mes. Las empresas "very small" quedaron exentas "at this time". — [9to5Google](https://9to5google.com/2025/01/15/google-workspace-price-increase-2025/)
  - En cuentas de empresa, quitar las funciones de IA exige contactar con soporte, y no está claro que eso evite la subida. — [Search Engine Journal](https://www.searchenginejournal.com/googles-ai-workspace-update-sparks-confusion-around-pricing/537687/)
  - PCWorld: "a mandatory price increase is not [great]". — [PCWorld](https://www.pcworld.com/article/2578255/google-couldnt-sell-ai-for-workspace-so-it-upped-the-price-and-bundled.html)
- **Puntuación:** D3 · T4 · P3 · H1 · F1 · A2 → **14**
- **Idioma:** EN / ES

#### P14 · Slack (y otros SaaS de equipo): meter IA en el plan base duplicó o triplicó la factura con 60 días de aviso
- **Evidencia:** según un análisis, meter Slack AI en el plan base obligó a los clientes que no querían IA a subvencionar a los que sí, con avisos de 60 días de subidas que "doubled or tripled their bill" [DÉBIL: fuente de calidad incierta]. — [ReadSignal](https://www.readsignal.io/article/saas-ai-bundling-tax-34-percent-enterprise-cost-shock-2026)
- **Puntuación:** D3 · T4 · P3 · H1 · F2 · A2 → **15**
- **Idioma:** EN

#### P15 · Adobe Creative Cloud Pro: +$10-20 al mes y penalización del 50% por cancelar
- **Evidencia:**
  - El plan All Apps pasa a llamarse Creative Cloud Pro: $69,99/mes con contrato anual o $104,99 sin él. El nuevo Standard cuesta $54,99. El cambio se aplicaba por defecto si no se hacía nada antes del 17-jun-2025. — [The Register](https://www.theregister.com/2025/05/20/adobe_price_hikes/); [AppleInsider](https://appleinsider.com/articles/25/05/20/adobe-hikes-creative-cloud-prices-with-a-rebrand-no-one-asked-for)
  - La penalización por cancelar es del 50% de lo que queda del contrato, a partir del día 15. — [Adobe HelpX](https://helpx.adobe.com/sa_en/creative-cloud/policy-pricing/changes-to-individual-plan.html)
  - Hay hilos en el foro de Adobe como "outrageous price increase of 50%". — [Adobe Community](https://community.adobe.com/t5/account-payment-plan-discussions/outrageous-price-increase-of-50/td-p/15615976)
  - La FTC demandó a Adobe por poner trabas a la cancelación [lo cuenta un agregador secundario]. — [80.lv](https://80.lv/articles/adobe-faces-backlash-over-creative-cloud-price-hike-ai-push)
- **Soluciones actuales y por qué fallan:** Affinity, GIMP, Photopea, DaVinci (conocimiento previo). Una suite creativa no es algo que pueda construir una persona sola.
- **Puntuación:** D4 · T5 · P3 · H1 · F1 · A3 → **17**
- **Idioma:** EN / ES

#### P16 · CapCut: términos de servicio de jun-2025 con licencia "perpetua" sobre el contenido y una subida de precio de hasta el 177%
- **Quién lo sufre:** creadores de vídeo corto y community managers que editan contenido de clientes.
- **Evidencia:**
  - Según una lectura, los términos dan a ByteDance derechos perpetuos e irrevocables sobre lo que se sube, incluidos borradores. CapCut dice que esa cláusula "has not changed". — [DigitalCameraWorld](https://www.digitalcameraworld.com/tech/social-media/capcuts-new-terms-of-service-are-angering-the-internet-and-so-confusing-that-video-editors-are-asking-chatgpt-to-decipher-them); [TechRadar](https://www.techradar.com/pro/popular-video-editing-app-capcut-wants-to-use-any-content-you-produce-for-free-forever-heres-what-you-should-know)
  - El plan anual pasa de US$77,99 a US$179,99 (hasta +177%). Los suscriptores que no aceptaran el nuevo precio perdían Pro [las cifras varían según la fuente]. — [PiunikaWeb](https://piunikaweb.com/2026/01/27/capcut-pro-price-increase-100-dollars-outage/); [Sonary](https://sonary.com/content/capcut-increases-price-in-latest-update)
- **Soluciones actuales y por qué fallan:** VEED, Podcastle y Pictory. Son competidores que se promocionan a sí mismos. Un editor de vídeo es difícil de construir.
- **Puntuación:** D3 · T5 · P3 · H1 · F1 · A3 → **16**
- **Idioma:** EN / ES

#### P17 · Descript: paso a "media minutes" y créditos de IA (sept-2025) que no se acumulan de un mes a otro
- **Quién lo sufre:** podcasters y equipos pequeños de vídeo.
- **Evidencia:**
  - Los "media minutes" sustituyen a las horas de transcripción, y los minutos no usados no pasan al mes siguiente. — [Descript changelog](https://feedback.descript.com/changelog/release-roundupseptember-24th-2025)
  - El propio centro de ayuda de Descript reconoce las quejas ("no one likes a price change") y avisa de que los planes legacy pueden subir. — [Descript Help](https://help.descript.com/hc/en-us/articles/40471885821325-Questions-and-concerns-we-ve-heard-from-the-customer-community)
  - Usuarios que pagaban $30/mes cuentan saltos a "hundreds" cuando el equipo superaba el pool de minutos [DÉBIL: blog de Sonix, competidor]. — [Sonix](https://sonix.ai/resources/descript-pricing/)
- **Puntuación:** D3 · T3 · P3 · H2 · F2 · A3 → **16**
- **Idioma:** EN

#### P18 · Teachable y Kajabi: se acabó el plan gratis y suben las comisiones de las plataformas de cursos
- **Evidencia:**
  - Teachable cambió sus planes en junio de 2025 (el Basic que pasa a Builder lista un fee del 5%). — [Teachable Support](https://support.teachable.com/en/articles/11682410-new-teachable-plans-in-june-2025)
  - Teachable quitó el plan gratis con el que empezaban muchos creadores, y Kajabi subió sus tarifas [DÉBIL: blogs de competidores]. — [WisdmLabs](https://wisdmlabs.com/blog/kajabi-fees-rising-teachable-not-free-what-exiting-business-owners-found-out/); [FreshLearn](https://freshlearn.com/blog/teachable-community-upset-over-pricing-changes-2025/)
- **Soluciones actuales y por qué fallan:** Thinkific, Podia, Ruzuku y Heights. Es un mercado lleno. En LatAm domina Hotmart (conocimiento previo).
- **Puntuación:** D3 · T3 · P3 · H1 · F3 · A3 → **16**
- **Idioma:** EN / ES

#### P19 · Postman: desde el 1-mar-2026 el plan gratis es de 1 solo usuario
- **Quién lo sufre:** equipos de desarrollo pequeños, startups y clases.
- **Evidencia:** antes se podía invitar hasta 3 colaboradores gratis. Ahora, "the moment a second developer needs access… someone has to pull out a credit card". El precio del plan Team aparece como $14 o $19 por usuario según la fuente. — [DEV Community](https://dev.to/makbar89/postman-now-limits-its-free-tier-to-1-user-heres-what-i-switched-to-3om4); [DEV Community](https://dev.to/devtoolpicks/best-postman-alternatives-for-indie-hackers-in-2026-after-the-pricing-change-4dh6)
- **Soluciones actuales y por qué fallan:** Bruno, Hoppscotch, Insomnia y Apidog ya cubren este hueco. Hueco bajo.
- **Puntuación:** D3 · T3 · P2 · H1 · F3 · A4 → **16**
- **Idioma:** EN

#### P20 · Evernote con Bending Spoons: plan gratis de 50 notas y 1 libreta, y otra reestructuración de planes en 2026
- **Evidencia:**
  - Desde el 4-dic-2023 el plan gratis está limitado a 50 notas y 1 libreta [ANTIGUO]. — [TechCrunch](https://techcrunch.com/2023/11/29/its-official-evernote-will-restrict-free-users-to-50-notes)
  - En 2026, un usuario cuenta que los planes pasan a dos niveles, "Starter" y "Advanced", y que los precios "floored me" [DÉBIL: post de foro]. — [TidBITS Talk](https://talk.tidbits.com/t/evernote-2026-price-tiers-floored-me/33792)
- **Soluciones actuales y por qué fallan:** Obsidian, Notion, Joplin y Apple Notes cubren el hueco.
- **Puntuación:** D2 · T3 · P2 · H1 · F3 · A3 → **14**
- **Idioma:** EN / ES

#### P21 · WhatsApp Business Platform: cobro por mensaje desde el 1-jul-2025, y los mensajes de servicio se cobran por mensaje desde el 1-oct-2026
- **Quién lo sufre:** pymes de LatAm y España que atienden y venden por WhatsApp a través de proveedores (BSP).
- **Evidencia:**
  - Meta pasó del cobro por conversación al cobro por mensaje el 1-jul-2025. La tarifa tiene la región "Rest of Latin America" y 47 mercados (a oct-2026). — [Meta for Developers](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing)
  - Revendedores publican precios de marketing para el "resto de LatAm" de unos US$0,074-0,085 por mensaje y de utilidad de unos US$0,011-0,013. Las cifras de distintas fechas no coinciden. — [SleekFlow](https://help.sleekflow.io/en_US/whatsapp/pricing); [edna](https://edna.io/?p=16752)
  - Los mensajes de servicio vuelven a cobrarse por mensaje desde el 1-oct-2026. — [Wati](https://support.wati.io/en/articles/11561662-message-based-pricing-all-you-need-to-know)
- **Soluciones actuales y por qué fallan:** hay muchos BSP (Wati, SleekFlow, Twilio). Añaden su margen y cuesta prever el coste. No encontré herramientas centradas en **controlar y reducir** el coste por mensaje para micro-pymes.
- **Puntuación:** D4 · T5 · P3 · H2 · F3 · A4 → **21**
- **Idioma:** ES (sobre todo)

### Inferences
- Lo que tienen en común P12-P15 es que **cobran por IA que el usuario no pidió**. La demanda de versiones "sin IA" o "classic" es real (Microsoft tuvo que ofrecer Classic). Aun así, competir contra suites como Microsoft, Google o Adobe no es viable para una persona sola. Como mucho caben guías o herramientas de ahorro.
- Las oportunidades realistas están en los **segmentos que el incumbente abandona al subir precios**: micro-remitentes de email (P8-P9), equipos de 2-3 personas (P19) y pymes de WhatsApp en LatAm (P21). En todos, el valor es "precio fijo y predecible" más sencillez.
- Cuando el cobro pasa a ser por consumo (Descript, WhatsApp, Klaviyo), aparece la **ansiedad de no poder prever la factura**. Un panel de control de costes o un optimizador de consumo es un producto pequeño, fácil de construir y con un ROI fácil de explicar.
- Canva dio marcha atrás en su subida del plan Teams tras la reacción de los usuarios. Fue en 2024 [ANTIGUO] y es un ejemplo de que la presión de los usuarios a veces funciona, así que el hueco puede cerrarse solo. — [Fstoppers](https://fstoppers.com/business/honeybooks-price-hike-coming-heres-what-need-know-and-how-save-690584)

### Gaps
- **C1. Kit (ConvertKit)**: aparece de pasada que subió precios en sept-2025, en un resumen sobre alternativas a Mailchimp. Sin verificar.
- **C2. Mailchimp**: un resumen menciona un posible cambio de dueño ("Bending Spoons says it will invest in the product"). No pude confirmarlo y no debe tomarse como un hecho.
- **C3-C10. No pude buscar** (se agotó el presupuesto) las subidas o cambios de **Notion** (IA incluida en el plan Business en 2025), **Calendly**, **Hootsuite/Buffer/Later**, **Etsy** (comisiones), **Zapier/Make** (tareas y créditos), **Linktree**, **Patreon** (comisión de Apple en iOS) y **Trello** (límite de 10 colaboradores en espacios gratuitos, 2024). Todos son candidatos razonables según conocimiento previo, sin evidencia en estas notas.
- La cifra de "14 SaaS que subieron un 15-67% en el primer semestre de 2026" aparece en un resumen sin nombres. No la uso.

---

## 3. ¿Qué productos se cerraron, se abandonaron o empeoraron en 2024-2026 y dejaron a sus usuarios sin un buen reemplazo?

### Takeaway
Los cierres de 2025-2026 con más usuarios afectados son **Microsoft Publisher** (fin en oct-2026), **Skype** (may-2025), **Pocket** (jul-2025), **Arc** (fin el 22-dic-2026), **Glitch** (jul-2025), **Project Online** (sept-2026) y la **absorción de Lemon Squeezy** en Stripe. Google sigue retirando piezas (Assistant, API web de Fitbit, Google Earth Pro de escritorio). Casi todos tienen alternativas, pero dejan **huecos estrechos y concretos** que ningún reemplazo cubre del todo: abrir archivos .pub antiguos, maquetación sencilla para no diseñadores, números VoIP portables, hosting "remixable" para enseñar, y tienda + afiliados + descargas para vendedores indie.

### Cited Findings

#### P22 · Microsoft Publisher: fin de vida en octubre de 2026, y Word/PowerPoint no lo sustituyen para boletines y folletos
- **Quién lo sufre:** parroquias, colegios, asociaciones, ayuntamientos pequeños, pymes y usuarios mayores que llevan años haciendo boletines, folletos y tarjetas.
- **Evidencia:**
  - Los suscriptores de Microsoft 365 pierden el acceso el 1-oct-2026. El soporte de la versión perpetua termina el 13-oct-2026 (hay versiones de la página con fechas distintas). — [Microsoft Support](https://support.microsoft.com/en-us/publisher)
  - Hilo de usuarios: "Is WORD going to be the only option to create newsletters after Publisher expires in October?" — [Microsoft Q&A](https://learn.microsoft.com/en-us/answers/questions/5660715/is-word-going-to-be-the-only-option-to-create-newl)
  - Microsoft recomienda Word, PowerPoint y Microsoft Create. Los usuarios proponen Affinity Publisher, Scribus y LibreOffice Draw, aunque de Draw dicen que su precisión de edición "can be limited". — [Computerworld](https://computerworld.com/article/4224008/microsoft-is-pulling-the-plug-on-publisher-what-now.html); [Microsoft Q&A](https://learn.microsoft.com/en-us/answers/a/12709570)
  - Muchos usuarios dicen que los reemplazos "fall short of Publisher's layout features" (resumen de los hilos de Q&A). — [Microsoft Q&A](https://learn.microsoft.com/en-us/answers/questions/5276971/announcement-microsoft-publisher-to-be-discontinue)
- **Soluciones actuales y por qué fallan:** Word y PowerPoint no son herramientas de maquetación. Affinity y Scribus son demasiado complejas para este público. Canva (conocimiento previo) cubre flyers, pero no da control de impresión ni abre los .pub.
- **Puntuación:** D4 · T4 · P2 · H2 · F3 · A3 → **18**
- **Idioma:** EN / ES

#### P23 · Archivos .pub heredados: después del fin de vida no hay forma sencilla de abrirlos, convertirlos o seguir editándolos
- **Descripción:** años de plantillas y boletines en formato .pub se quedan bloqueados.
- **Evidencia:**
  - Microsoft solo recomienda "guardar como PDF" para conservar los archivos, y la versión perpetua sigue funcionando pero sin soporte. — [Microsoft Q&A](https://learn.microsoft.com/en-us/answers/questions/5855781/how-can-i-continue-to-use-microsoft-publisher-afte); [Microsoft Q&A](https://learn.microsoft.com/en-us/answers/questions/5276971/announcement-microsoft-publisher-to-be-discontinue)
  - Hilos como "how can I continue to use Microsoft Publisher after…" y "Publisher being discontinued" muestran que hay búsquedas activas. — [Microsoft Q&A](https://learn.microsoft.com/en-us/answers/questions/5923718/publisher-being-discontinued)
- **Soluciones actuales y por qué fallan:** un PDF no se puede editar. LibreOffice Draw importa .pub pero con poca precisión. No encontré un conversor web pensado para .pub → formato editable (DOCX, IDML, SVG o una plantilla web).
- **Puntuación:** D4 · T3 · P3 · H4 · F4 · A4 → **22**
- **Idioma:** EN / ES

#### P24 · Microsoft Project Online se retira el 30-sept-2026
- **Quién lo sufre:** PMOs de pymes y de organismos públicos que usan Project Online.
- **Evidencia:** aparece en un listado mensual de cierres de 2026 [DÉBIL: solo el listado, no pude abrir la página]. — [Pixlrun (vía resumen de búsqueda)](https://pixlrun.com/apps-shutting-down-2026/)
- **Puntuación:** D3 · T2 · P4 · H2 · F2 · A2 → **15**
- **Idioma:** EN

#### P25 · Pocket (Mozilla) cerró el 8-jul-2025; los datos se borraron después del 8-oct-2025
- **Evidencia:** cierre anunciado en mayo de 2025. Hoy ya no se puede exportar. Alternativas: Instapaper, Raindrop.io, Readwise Reader, Matter y Wallabag. — [TechCrunch](https://techcrunch.com/2025/05/27/read-it-later-app-pocket-is-shutting-down-here-are-the-best-alternatives); [TechRadar](https://www.techradar.com/computing/websites-apps/pocket-shuts-down-today-heres-how-to-get-your-data-before-the-app-closes-plus-the-3-best-alternatives)
- **Soluciones actuales y por qué fallan:** el mercado está cubierto. Hueco muy bajo.
- **Puntuación:** D3 · T3 · P2 · H1 · F4 · A3 → **16**
- **Idioma:** EN / ES

#### P26 · Fakespot (Mozilla) se cerró junto con Pocket: los compradores se quedan sin detector de reseñas falsas
- **Evidencia:** "Firefox maker Mozilla discontinues Pocket and Fakespot to focus on browser" [DÉBIL: solo el título del hilo]. — [MacRumors Forums](https://forums.macrumors.com/threads/firefox-maker-mozilla-discontinues-pocket-and-fakespot-to-focus-on-browser.2457534)
- **Soluciones actuales y por qué fallan:** no lo verifiqué. Depende de extraer datos de marketplaces, que es frágil. Monetizarlo es difícil, porque el consumidor no paga.
- **Puntuación:** D2 · T4 · P1 · H3 · F3 · A3 → **16**
- **Idioma:** EN / ES

#### P27 · Skype cerró el 5-may-2025: no hay un sustituto simple para llamar con saldo a fijos y móviles de otros países
- **Quién lo sufre:** emigrantes (incluida la diáspora hispana) que llaman a familiares con fijo, y personas mayores.
- **Evidencia:**
  - Desde el 5-may-2025 se acabaron los SMS, el desvío de llamadas, el buzón de voz y el regalo de crédito. El Dial Pad sigue solo para usuarios de pago, a través de la web y de Teams. — [Microsoft Support](https://support.microsoft.com/skype/02b71b48-8433-449f-bb3e-290bf57ead06)
  - Las alternativas que se citan son Google Voice, Viber (con saldo, pero ya no da números para recibir llamadas), Teams y Zoom Phone (de pago). — [FOX 9](https://www.fox9.com/news/skype-shutdown-2025-call-alternatives); [Which?](https://www.which.co.uk/news/article/skype-shutting-down-whats-next-and-what-are-the-best-alternatives-aBlr84T6q4OG)
- **Soluciones actuales y por qué fallan:** Google Voice está pensado para EE. UU. (conocimiento previo). Hay servicios con saldo (Viber, Yadaphone), pero ninguno tiene la marca ni la confianza que tenía Skype.
- **Puntuación:** D3 · T3 · P3 · H2 · F3 · A3 → **17**
- **Idioma:** ES / EN

#### P28 · Números de Skype y VoIP: portarlos es complicado y fallan con los SMS de verificación (2FA)
- **Evidencia:**
  - Un número de Skype no se puede portar a una eSIM internacional. Muchos servicios VoIP "have problems receiving two-factor verification texts". El identificador de llamada se apaga el 15-feb-2026 y los números vinculados se borran. — [AP vía ClickOrlando](https://www.clickorlando.com/business/2025/05/06/one-tech-tip-life-after-skype-here-are-some-alternatives-to-consider/); [Microsoft Support](https://support.microsoft.com/skype/02b71b48-8433-449f-bb3e-290bf57ead06)
- **Soluciones actuales y por qué fallan:** servicios para "aparcar" números (NumberBarn, ParkMyPhone). Los bancos bloquean a propósito los números VoIP para recibir 2FA. **Precaución:** es un terreno cerca de lo regulado y del fraude, así que conviene excluirlo.
- **Puntuación:** D4 · T2 · P3 · H3 · F2 · A2 → **16** (excluir: regulación de telecomunicaciones y riesgo de fraude)
- **Idioma:** EN / ES

#### P29 · Arc Browser cierra el 22-dic-2026; los usuarios rechazan Dia, su sucesor con IA
- **Evidencia:**
  - The Browser Company dejó de desarrollar Arc en mayo de 2025, fijó el cierre para el 22-dic-2026 y redirige a Dia. Atlassian compró la empresa por $610M en sept-2025. — [TechCrunch](https://techcrunch.com/2026/10/22/arc-browser-sunsets-december-22-as-the-browser-company-doubles-down-on-dia/); [9to5Mac](https://9to5mac.com/2026/10/22/arc-browser-gets-a-sunset-date-and-users-have-two-months-to-move-on/)
  - Un usuario en Reddit: Dia es "a huge slap in the face to Arc users". Otros lo describen como "Chrome with ChatGPT layered on top". Hay migraciones a Zen y Vivaldi. Arc no se liberará como open source. — [DEV Community](https://dev.to/sidtalesara/arc-browser-is-dead-and-dia-isnt-the-answer-a-deeply-frustrated-honest-review-21e8); [PCWorld](https://www.pcworld.com/article/2795432/the-beloved-arc-browser-is-in-stasis-cast-aside-for-an-ai-future.html)
  - También se cerró el navegador ChatGPT Atlas (9-ago-2026, según un rastreador) [DÉBIL]. — [Afterlife.ai](https://www.afterlife.ai/ai-app-shutdowns)
- **Soluciones actuales y por qué fallan:** Zen y Vivaldi cubren la mayor parte. Construir un navegador está fuera del alcance de una persona sola.
- **Puntuación:** D3 · T2 · P1 · H2 · F1 · A3 → **12**
- **Idioma:** EN

#### P30 · Glitch dejó de alojar proyectos el 8-jul-2025: se perdió el hosting "remixable" y amigable para aprender y enseñar
- **Quién lo sufre:** docentes, estudiantes, programadores principiantes y creadores de pequeños bots y apps web.
- **Evidencia:**
  - El cierre se anunció el 22-may-2025, el hosting terminó el 8-jul-2025 y se podía exportar hasta finales de 2025. Glitch remitió a Fly.io, Deno, GitHub Pages y Netlify. — [Glitch Blog](https://blog.glitch.com/post/changes-are-coming-to-glitch/); [The Register](https://www.theregister.com/2025/05/23/glitch_app_hosting_gone)
  - El MIT Media Lab abrió un proyecto llamado "After Glitch", señal de que la comunidad educativa necesita un sustituto. — [MIT Media Lab](https://www.media.mit.edu/projects/after-glitch/overview/)
  - Un proveedor advierte de que Val Town anuncia su cierre y Deno Deploy muestra un aviso de "sunset" [DÉBIL: blog de Puter, interesado; sin verificar]. — [Puter](https://developer.puter.com/blog/glitch-alternatives/)
- **Soluciones actuales y por qué fallan:** las alternativas están repartidas entre hosting profesional (Fly.io, Netlify) y editores (Replit, CodePen, que son conocimiento previo). Ninguna reúne a la vez remezcla social, gratis para clase y backend sencillo.
- **Puntuación:** D3 · T2 · P2 · H3 · F3 · A3 → **16**
- **Idioma:** EN / ES

#### P31 · Google cerró las webs gratuitas de los perfiles de empresa [ANTIGUO: mar-jun 2024]: los micronegocios se quedaron sin web
- **Evidencia:**
  - Las webs dejaron de funcionar el 1-mar-2024 y redirigieron al perfil hasta el 10-jun-2024. Google alegó poca interacción. — [Search Engine Journal](https://www.searchenginejournal.com/websites-created-with-google-business-profiles-to-shut-down-in-march/506393/)
  - "many of these businesses have a limited budget and/or insufficient tech knowledge", lo que podía dejarlos sin web. — [Whitespark](https://whitespark.ca/blog/perfect-google-business-profile-website-alternative/)
- **Soluciones actuales y por qué fallan:** WordPress, Wix y constructores con IA. Son demasiado para quien solo quiere una ficha bonita con botón de WhatsApp y horarios, generada sola desde la ficha de Google.
- **Puntuación:** D3 · T4 · P2 · H2 · F5 · A3 → **19**
- **Idioma:** ES / EN

#### P32 · Google Earth Pro de escritorio deja de poder descargarse después del 25-jun-2027
- **Quién lo sufre:** profesores, agentes inmobiliarios, topógrafos aficionados, ONG y medios que usan funciones de escritorio (medir, importar KML/GPS, imágenes históricas).
- **Evidencia:** Google lo anunció en julio de 2026. — [Engadget](https://www.engadget.com/2319181/google-products-services-discontinued-2026/)
- **Soluciones actuales y por qué fallan:** Google Earth web (conocimiento previo) no tiene todas las funciones. Replicarlo depende de licencias de imágenes satelitales.
- **Puntuación:** D3 · T2 · P2 · H3 · F2 · A2 → **14**
- **Idioma:** EN / ES

#### P33 · Google retiró la API web de Fitbit; las métricas pasan a Google Health y las integraciones de terceros se rompen
- **Evidencia:** "Google gradually discontinued support for Fitbit web APIs, so owners of Fitbit devices must now use Google Health" (2026). — [Engadget](https://www.engadget.com/2319181/google-products-services-discontinued-2026/)
- **Soluciones actuales y por qué fallan:** no lo verifiqué. Las apps que sincronizaban datos de Fitbit (entrenadores, investigadores, hojas de cálculo de salud personal) tienen que rehacer sus integraciones.
- **Puntuación:** D3 · T2 · P2 · H3 · F3 · A3 → **16**
- **Idioma:** EN

#### P34 · Google Assistant se retira en móviles en favor de Gemini
- **Evidencia:** "Google Assistant has been phased out in favor of Gemini on mobile devices" (2026). — [Engadget](https://www.engadget.com/2319181/google-products-services-discontinued-2026/)
- **Puntuación:** D2 · T5 · P1 · H1 · F1 · A1 → **11** (no es una oportunidad para un fundador solo)
- **Idioma:** EN / ES

#### P35 · remove.bg (de Canva) cerró el 1-dic-2026: los desarrolladores y tiendas que usaban su API tienen que migrar
- **Evidencia:** aparece en un rastreador de cierres como "closed December 1, 2026" [DÉBIL: solo el listado; confirmar en el aviso oficial]. — [Resumen de rastreadores: Pixlrun](https://pixlrun.com/apps-shutting-down-2026/); [Shutdownwatch](https://shutdownwatch.com/)
- **Soluciones actuales y por qué fallan:** hay muchas alternativas para quitar fondos (conocimiento previo). Lo que puede faltar es una **API compatible con los mismos endpoints**, para cambiar de proveedor sin reescribir código.
- **Puntuación:** D3 · T2 · P3 · H3 · F5 · A3 → **19**
- **Idioma:** EN

#### P36 · Cierres de constructores y apps de IA (OpenAI Agent Builder el 30-nov-2026, Google Opal el 17-nov-2026, app Sora el 26-abr-2026) dejan flujos de trabajo atrapados
- **Evidencia:** aparecen en rastreadores de cierres de 2026 [DÉBIL: no pude abrir las páginas]. — [Afterlife.ai](https://www.afterlife.ai/ai-app-shutdowns); [Shutdownwatch](https://shutdownwatch.com/)
- **Soluciones actuales y por qué fallan:** no hay formatos de exportación estándar. La portabilidad de flujos es un problema real, pero el comprador no está claro.
- **Puntuación:** D3 · T2 · P2 · H2 · F2 · A2 → **13**
- **Idioma:** EN

#### P37 · Stripe absorbe Lemon Squeezy en "Stripe Managed Payments" (feb-2026) sin afiliados, sin entrega de descargas y sin tienda
- **Quién lo sufre:** vendedores indie de productos digitales y licencias de software, sobre todo los que no pueden usar Stripe directamente (ver P42).
- **Evidencia:** la ruta de migración que Stripe presentó en febrero de 2026 "does not cover every feature. Affiliate tools, digital download delivery, and the storefront builder are not part of Stripe Managed Payments" [fuente: blog de Fungies, competidor]. — [Fungies](https://fungies.io/lemon-squeezy-stripe-acquisition-saas-founders-2026/); [Payhip](https://payhip.com/blog/lemon-squeezy-alternatives/)
- **Soluciones actuales y por qué fallan:** Paddle, Gumroad, Payhip y Polar (conocimiento previo, salvo Payhip). Cada una cubre una parte. No encontré una capa que añada tienda + entrega + licencias + afiliados **encima** de cualquier MoR.
- **Puntuación:** D4 · T3 · P4 · H3 · F4 · A4 → **22**
- **Idioma:** EN / ES

#### P38 · Atlassian Data Center (Jira, JSM, Confluence): sin ventas a clientes nuevos desde el 30-mar-2026, sin renovaciones desde el 30-mar-2028 y fin de vida en 2029
- **Quién lo sufre:** organizaciones que por normativa o por cultura necesitan software alojado en sus propios servidores.
- **Evidencia:** calendario oficial de fin de vida y migración. Atlassian asegura que el 99% de sus más de 300.000 clientes ya usa Cloud (dato de la propia empresa). Bitbucket queda fuera gracias a una licencia "Hybrid". — [Atlassian EOL](https://www.atlassian.com/licensing/data-center-end-of-life); [Atlassian Ascend](https://www.atlassian.com/blog/announcements/atlassian-ascend); [Atlassian Community](https://community.atlassian.com/forums/discussion/3210687/reminder-upcoming-changes-to-data-center-products)
- **Soluciones actuales y por qué fallan:** no encontré coberturas del enfado de los clientes (está en Gaps). Las alternativas self-hosted (OpenProject, YouTrack, Redmine, que son conocimiento previo) exigen migrar datos y flujos.
- **Puntuación:** D4 · T2 · P5 · H2 · F2 · A2 → **17**
- **Idioma:** EN

#### P39 · Kindle quitó "Download & Transfer via USB" (26-feb-2025): ya no se pueden hacer copias locales de los libros comprados
- **Evidencia:** la opción desapareció el 26-feb-2025. Se interpreta como una medida contra la piratería. "Severe blow" para quien quería copias de seguridad. — [TechRadar](https://techradar.com/tablets/ereaders/amazon-just-killed-a-useful-kindle-usb-feature-leaving-me-stuck-with-less-flexibility-for-ebook-downloads-and-backups); [The eBook Reader](https://blog.the-ebook-reader.com/2025/02/19/things-to-know-about-amazon-removing-download-and)
- **Puntuación:** D3 · T4 · P2 · H— → **EXCLUIDO** (cualquier solución pasa por quitar el DRM, que es zona gris o ilegal)
- **Idioma:** EN / ES

#### P40 · Samsung Messages se retira el 6-jul-2026
- **Evidencia:** listado de cierres de 2026 [DÉBIL]. — [Pixlrun (vía resumen)](https://pixlrun.com/apps-shutting-down-2026/)
- **Puntuación:** D1 · T3 · P1 · H1 · F2 · A1 → **9** (Google Messages lo sustituye; no hay oportunidad)
- **Idioma:** EN / ES

### Inferences
- El cierre que mejor encaja con un fundador solo es **Publisher** (P22/P23). Tiene una fecha concreta (oct-2026), un público no técnico que busca en Google "abrir archivo .pub sin Publisher", y una pieza técnica que ya existe (LibreOffice importa .pub mediante libmspub, conocimiento previo sin verificar). Un **conversor/visor web de .pub** con SEO multilingüe se puede lanzar en semanas y luego ampliarse a un editor sencillo de boletines.
- **Lemon Squeezy** (P7 + P37) es el caso típico de "comprado y descuidado". La migración oficial deja fuera justo lo que los creadores necesitan (tienda, descargas, afiliados). Una capa independiente del MoR resuelve esa carencia y además protege al creador del próximo cierre.
- En los cierres de consumo (Pocket, Arc, Assistant, Samsung Messages) suele haber reemplazos de sobra o hace falta demasiada ingeniería. Conviene descartarlos.
- Hay un mensaje que se repite: "**no te vuelvas a quedar atrapado**". La exportación, la portabilidad y el formato abierto son argumentos de venta válidos después de tantos cierres (Pocket borró datos, Glitch y Skype tuvieron ventanas de exportación cortas).

### Gaps
- Se agotó el presupuesto de búsqueda y no pude verificar estos cierres y degradaciones conocidos (conocimiento previo, sin URL en estas notas; hay que confirmarlos antes de usarlos):
  - **C11.** Mint (Intuit) cerró a principios de 2024 y movió a sus usuarios a Credit Karma; los usuarios de presupuestos se fueron a YNAB, Monarch o Copilot [ANTIGUO].
  - **C12.** Google Podcasts cerró en 2024 [ANTIGUO].
  - **C13.** Omnivore (lector "para después") cerró a finales de 2024 [ANTIGUO].
  - **C14.** Google Jamboard cerró a finales de 2024; lo usaban docentes [ANTIGUO].
  - **C15.** Las apps Correo y Calendario de Windows se retiraron a finales de 2024 y se obligó a pasar al nuevo Outlook; además, WordPad se eliminó de Windows 11 24H2 [ANTIGUO].
  - **C16.** Los enlaces goo.gl (2025); parece que Google conservó solo los que tenían actividad. Hay que verificarlo.
  - **C17.** Microsoft Lens (escáner) se retira hacia 2025-2026. Hay que verificarlo.
  - **C18.** Chrome Manifest V3 desactivó uBlock Origin en Chrome (2024-2025).
  - **C19.** Disputa WP Engine vs Automattic (2024): ACF se bifurcó como SCF y dejó inseguridad en el ecosistema de plugins de WordPress [ANTIGUO].
  - **C20.** PlanetScale eliminó su plan gratis (2024) y Strava restringió su API a terceros (finales de 2024) [ANTIGUO].
  - **C21.** Squarespace Domains (antiguos clientes de Google Domains): quejas por funciones y DNS [ANTIGUO].
- No encontré coberturas independientes del **enfado de los clientes de Atlassian Data Center**. Las únicas fuentes son de Atlassian.
- Las fechas de remove.bg, Project Online, Samsung Messages y los cierres de IA vienen de rastreadores que no pude abrir. Hay que confirmarlas con los avisos oficiales.

---

## 4. Para cada grupo de quejas, ¿existe ya una alternativa buena y más barata o más sencilla, o el hueco sigue abierto? ¿Están desatendidos específicamente los usuarios hispanohablantes (sin versión en español, sin pagos o impuestos locales)?

### Takeaway
En **inglés** casi todos los grupos ya tienen alternativas (email, notas, read-later, API clients, editores de vídeo, cursos). Los huecos abiertos son **estrechos**: herramientas de ahorro enganchadas al incumbente, conversores para formatos que se quedan sin soporte y capas que complementan una plataforma absorbida. En **español** el hueco es estructural: **Stripe no funciona de forma nativa en Chile, Colombia ni Argentina**, Mercado Pago tiene suscripciones "menos sofisticadas", **Shopify en Chile solo ofrece PayPal Express para suscripciones** según un foro, Webflow no tiene pasarelas sudamericanas, y **Verifactu** genera confusión sobre las fechas. Las pymes hispanas dependen de **WhatsApp**, que ahora cobra por mensaje. Ahí, la combinación "pagos y cumplimiento local + idioma + precio fijo" sigue abierta.

### Cited Findings

#### P41 · Verifactu (España): los autónomos no saben cuándo tienen que cumplir y necesitan facturar de forma conforme y barata
- **Quién lo sufre:** unos 3 millones de autónomos y micropymes en España [la cifra de autónomos es conocimiento previo; no está verificada aquí].
- **Evidencia:**
  - Las fechas se contradicen: varias guías dicen 1-jul-2026, Wolters Kluwer dice 1-jul-2027, y Taxdown (actualizado el 15-nov-2026) cuenta que Hacienda anunció el 5-oct-2026 que quiere aplazarlo a oct-2028, aunque hasta que salga en el BOE la fecha legal sigue siendo 2027. — [Wolters Kluwer](https://www.wolterskluwer.com/es-es/expert-insights/verifactu-autonomos-claves-nuevo-sistema); [Taxdown](https://taxdown.es/informacion-autonomos/programa-facturacion-autonomos)
  - Precios orientativos: Billin desde 8 €/mes, Anfix desde 12 €/mes, Contasol gratis o 155 €/año, Declarando desde 9,90 €/mes. Las opciones gratuitas limitan el número de facturas y usuarios. — [Billin](https://www.billin.net/blog/mejores-programas-verifactu/); [Alegra](https://blog.alegra.com/es/verifactu-gratis/); [Declarando](https://declarando.es/factura-electronica/programas-facturacion-electronica)
  - Se vende con el miedo: "Cumple Verifactu hoy por 4,17 €/mes o arriesga 50.000€ en sanciones". — [Declarando](https://declarando.es/?p=38986)
- **Soluciones actuales y por qué fallan:** hay **mucha oferta genérica**. No encontré quejas de usuarios con fuente independiente. El hueco posible está en **verticales concretos** (oficios, tiendas de WooCommerce/Shopify, profesionales con agenda) donde facturar forma parte de otro flujo.
- **Puntuación:** D4 · T5 · P3 · H2 · F3 · A4 → **21** (requisito técnico de cumplimiento, no una licencia)
- **Idioma:** ES

#### P42 · Stripe no está disponible de forma nativa en Chile, Colombia ni Argentina, así que vender SaaS o productos digitales con cobro recurrente obliga a montar una LLC en EE. UU. o usar intermediarios
- **Quién lo sufre:** fundadores de SaaS, creadores e infoproductores de la mayor parte de Sudamérica.
- **Evidencia:**
  - "Chile no se encuentra en la lista de países en los que está disponible Stripe". Colombia y Argentina tampoco lo tienen de forma directa. Stripe Atlas implica "la burocracia relacionada con la administración y cumplimientos fiscales de tener una empresa en el extranjero". — [Global66](https://global66.com/blog/stripe-colombia/)
  - "Stripe no esta disponible nativamente en Chile en 2026 y en Argentina tiene cobertura muy limitada". — [Guía deSoftware](https://www.guiadesoftware.com/blog/stripe-vs-mercado-pago)
  - Hay usuarios que preguntan por alternativas en foros de Ghost. — [Ghost Forum](https://forum.ghost.org/t/any-other-option-but-stripe/39471)
- **Soluciones actuales y por qué fallan:** Stripe Atlas (empresa en EE. UU.), Payoneer, dLocal y los MoR (Lemon Squeezy, que se ha degradado: P7/P37).
- **Puntuación:** D5 · T4 · P4 · H3 · F2 · A3 → **21**
- **Idioma:** ES

#### P43 · Las suscripciones de Mercado Pago no tienen el dunning, los cambios de plan ni el portal de cliente que un SaaS necesita
- **Evidencia:** Mercado Pago es la opción local en Argentina, México y Brasil, pero "sus suscripciones tienen menos sofisticación; para SaaS serio no es comparable". La misma fuente recomienda Stripe "por el dunning y el manejo de cambios de plan". — [Guía deSoftware](https://www.guiadesoftware.com/blog/stripe-vs-mercado-pago)
- **Soluciones actuales y por qué fallan:** no encontré una capa tipo "Stripe Billing" sobre Mercado Pago o pasarelas locales. Montarla como **orquestación sin custodiar fondos** evita la regulación financiera.
- **Puntuación:** D4 · T4 · P4 · H4 · F3 · A3 → **22**
- **Idioma:** ES

#### P44 · Shopify en Chile: las suscripciones solo funcionan con PayPal Express
- **Evidencia:** "en Chile, solo PayPal Express está disponible oficialmente para suscripciones" [DÉBIL: hilo de foro sin fecha clara]. — [Shopify Community](https://community.shopify.com/t/app-suscripcion-que-sirva-en-chile/286157)
- **Soluciones actuales y por qué fallan:** las apps de suscripción de Shopify dependen de las pasarelas que Shopify admite para guardar tarjetas (límite técnico de la plataforma; conocimiento previo, hay que verificarlo).
- **Puntuación:** D4 · T2 · P4 · H4 · F2 · A4 → **20**
- **Idioma:** ES

#### P45 · Webflow no tiene pasarelas de pago para Sudamérica (Colombia, Perú, Chile, Bolivia, Argentina)
- **Evidencia:** está en la lista pública de peticiones: "Payment Option South America (Colombia, Perú, Chile, Bolivia, Argentina)". — [Webflow Wishlist](https://wishlist.webflow.com/ideas/WEBFLOW-I-1739)
- **Soluciones actuales y por qué fallan:** carritos externos (conocimiento previo) que también dependen de Stripe o PayPal.
- **Puntuación:** D3 · T2 · P3 · H3 · F3 · A3 → **17**
- **Idioma:** ES

#### Grupos donde ya hay alternativas buenas (hueco ≤ 2)
- Read-later (Pocket → Instapaper, Raindrop, Readwise, Matter, Wallabag). — [TechCrunch](https://techcrunch.com/2025/05/27/read-it-later-app-pocket-is-shutting-down-here-are-the-best-alternatives)
- Clientes de API (Postman → Bruno, Hoppscotch, Insomnia). — [DEV Community](https://dev.to/devtoolpicks/best-postman-alternatives-for-indie-hackers-in-2026-after-the-pricing-change-4dh6)
- Navegador (Arc → Zen, Vivaldi). — [PCWorld](https://www.pcworld.com/article/2795432/the-beloved-arc-browser-is-in-stasis-cast-aside-for-an-ai-future.html)
- Email para micro-remitentes (Mailchimp → Brevo, MailerLite, Sender, beehiiv), aunque casi todo lo que se publica lo escriben los propios proveedores. — [Beehiiv](https://www.beehiiv.com/blog/mailchimp-alternatives)

### Inferences

#### Tabla resumen (puntuaciones = inferencia)
| # | Problema | D | T | P | H | F | A | Total | Idioma |
|---|---|---|---|---|---|---|---|---|---|
| P1 | Klaviyo cobra por perfiles activos | 4 | 4 | 4 | 2 | 2 | 4 | 20 | EN |
| P2 | Klaviyo: perfiles bot o inactivos inflan el tramo | 4 | 3 | 4 | 3 | 4 | 4 | 22 | EN |
| P3 | HoneyBook +89%, sin plan ligero | 3 | 3 | 3 | 2/4 | 4 | 3 | 18/20 | EN (hueco ES) |
| P4 | Mindbody: add-ons, permanencia, soporte | 4 | 3 | 4 | 2 | 3 | 3 | 19 | EN/ES |
| P5 | Fresha: suscripción + 20% de comisión | 4 | 4 | 3 | 2 | 3 | 4 | 20 | EN/ES |
| P6 | Holded: módulos y "gemas" extra | 3 | 3 | 3 | 2 | 3 | 3 | 17 | ES |
| P7 | Lemon Squeezy: soporte y pagos | 4 | 3 | 4 | 3 | 3 | 4 | 21 | EN/ES |
| P8 | Mailchimp: plan gratis de 250 contactos | 3 | 4 | 2 | 2 | 4 | 3 | 18 | EN/ES |
| P9 | Mailchimp: sin automatizaciones gratis | 3 | 4 | 2 | 2 | 4 | 3 | 18 | EN/ES |
| P10 | QuickBooks Online: subida ago-2026 | 4 | 5 | 4 | 1 | 1 | 2 | 17 | EN |
| P11 | QuickBooks Desktop: pequeños despachos | 4 | 3 | 4 | 2 | 1 | 3 | 17 | EN |
| P12 | M365 consumo: Copilot forzado | 2 | 5 | 2 | 1 | 1 | 2 | 13 | EN/ES |
| P13 | Workspace: Gemini forzado | 3 | 4 | 3 | 1 | 1 | 2 | 14 | EN/ES |
| P14 | Slack: IA en el plan base | 3 | 4 | 3 | 1 | 2 | 2 | 15 | EN |
| P15 | Adobe CC Pro + 50% por cancelar | 4 | 5 | 3 | 1 | 1 | 3 | 17 | EN/ES |
| P16 | CapCut: términos + precio | 3 | 5 | 3 | 1 | 1 | 3 | 16 | EN/ES |
| P17 | Descript: media minutes | 3 | 3 | 3 | 2 | 2 | 3 | 16 | EN |
| P18 | Teachable/Kajabi | 3 | 3 | 3 | 1 | 3 | 3 | 16 | EN/ES |
| P19 | Postman: 1 usuario gratis | 3 | 3 | 2 | 1 | 3 | 4 | 16 | EN |
| P20 | Evernote: 50 notas | 2 | 3 | 2 | 1 | 3 | 3 | 14 | EN/ES |
| P21 | WhatsApp: cobro por mensaje (LatAm) | 4 | 5 | 3 | 2 | 3 | 4 | 21 | ES |
| P22 | Fin de Publisher: maquetación sencilla | 4 | 4 | 2 | 2 | 3 | 3 | 18 | EN/ES |
| P23 | Archivos .pub heredados | 4 | 3 | 3 | 4 | 4 | 4 | 22 | EN/ES |
| P24 | Project Online se retira | 3 | 2 | 4 | 2 | 2 | 2 | 15 | EN |
| P25 | Cierre de Pocket | 3 | 3 | 2 | 1 | 4 | 3 | 16 | EN/ES |
| P26 | Cierre de Fakespot | 2 | 4 | 1 | 3 | 3 | 3 | 16 | EN/ES |
| P27 | Skype: llamadas con saldo | 3 | 3 | 3 | 2 | 3 | 3 | 17 | ES/EN |
| P28 | Números Skype/VoIP y 2FA (excluir) | 4 | 2 | 3 | 3 | 2 | 2 | 16 | EN/ES |
| P29 | Cierre de Arc | 3 | 2 | 1 | 2 | 1 | 3 | 12 | EN |
| P30 | Cierre de Glitch (educación) | 3 | 2 | 2 | 3 | 3 | 3 | 16 | EN/ES |
| P31 | Webs de perfil de Google [2024] | 3 | 4 | 2 | 2 | 5 | 3 | 19 | ES/EN |
| P32 | Google Earth Pro de escritorio | 3 | 2 | 2 | 3 | 2 | 2 | 14 | EN/ES |
| P33 | API web de Fitbit | 3 | 2 | 2 | 3 | 3 | 3 | 16 | EN |
| P34 | Assistant → Gemini | 2 | 5 | 1 | 1 | 1 | 1 | 11 | EN/ES |
| P35 | API de remove.bg cerrada | 3 | 2 | 3 | 3 | 5 | 3 | 19 | EN |
| P36 | Constructores de IA cerrados | 3 | 2 | 2 | 2 | 2 | 2 | 13 | EN |
| P37 | Lemon Squeezy → SMP sin tienda, descargas ni afiliados | 4 | 3 | 4 | 3 | 4 | 4 | 22 | EN/ES |
| P38 | Fin de vida de Atlassian DC | 4 | 2 | 5 | 2 | 2 | 2 | 17 | EN |
| P39 | Kindle sin USB (EXCLUIDO, DRM) | 3 | 4 | 2 | — | — | — | — | EN/ES |
| P40 | Samsung Messages | 1 | 3 | 1 | 1 | 2 | 1 | 9 | EN/ES |
| P41 | Verifactu para autónomos | 4 | 5 | 3 | 2 | 3 | 4 | 21 | ES |
| P42 | Sin Stripe en CL/CO/AR | 5 | 4 | 4 | 3 | 2 | 3 | 21 | ES |
| P43 | Suscripciones de Mercado Pago básicas | 4 | 4 | 4 | 4 | 3 | 3 | 22 | ES |
| P44 | Shopify Chile: suscripciones solo con PayPal | 4 | 2 | 4 | 4 | 2 | 4 | 20 | ES |
| P45 | Webflow sin pasarelas en Sudamérica | 3 | 2 | 3 | 3 | 3 | 3 | 17 | ES |

#### Lectura general
- **Ventaja del idioma:** los problemas con hueco ≥ 3 y en español (P43, P44, P42, P3 en ES) comparten la misma raíz: **la infraestructura de cobro y facturación pensada para EE. UU. no llega a LatAm**. Un fundador hispanohablante entiende ese dolor y llega mejor a esos clientes (comunidades indie de LatAm, grupos de WhatsApp y Telegram, YouTube en español).
- **Ventaja de construir encima del incumbente:** P2 (Klaviyo), P23 (.pub), P35 (remove.bg) y P37 (Lemon Squeezy) no obligan a sustituir una plataforma entera. Son "parches" con un ROI claro, se distribuyen por marketplaces o por SEO y caben en un MVP de semanas.
- **Qué evitar:** suites con efecto red o mucha ingeniería (Adobe, M365, navegadores, contabilidad completa, editores de vídeo), cualquier cosa con DRM o 2FA (P28, P39) y los mercados de email o read-later ya llenos.
- **Riesgo regulatorio:** en P42-P44, construir como capa de orquestación o software (sin custodiar dinero, usando pasarelas con licencia) evita la regulación de pagos. Verifactu (P41) exige cumplir una norma técnica (sistema de facturación certificado mediante declaración responsable), no pedir una licencia.

### Gaps
- **C22.** No pude comprobar si HoneyBook, Klaviyo, Fresha o Descript tienen versión en español o aceptan pagos locales de LatAm. Por eso el hueco en español de P3, P4 y P5 es una **hipótesis**.
- No encontré datos de **cuántos** usuarios de LatAm abandonan herramientas en inglés por idioma o por pagos (ni encuestas ni cifras).
- No verifiqué el estado de **México** (donde Stripe sí opera, según conocimiento previo) ni las alternativas locales de facturación electrónica de México, Colombia y Chile (CFDI, DIAN, SII). Quedan para otra ronda.
- Las fuentes sobre Mercado Pago y Stripe en LatAm son blogs comparativos de calidad media (Guía deSoftware, Global66). Conviene confirmar en las páginas oficiales qué países cubre Stripe y qué permite la API de suscripciones de Mercado Pago (reintentos, prorrateos).
- **Límite de la investigación:** se agotó el presupuesto de búsquedas compartido (200 por turno) y WebFetch no pudo abrir appbreakup.com, pixlrun.com, shutdownwatch.com ni saaspare.org porque la red de la sesión no lo permite. Para pasar de 45 a más de 60 problemas verificados hacen falta más búsquedas: candidatos C1-C22, reseñas de 1-2 estrellas en App Store, Google Play y Chrome Web Store, y hilos de Reddit y Hacker News.

### Top 10 problemas de esta área (para un fundador hispanohablante solo + IA)
1. **Herramienta para bajar la factura de Klaviyo (P2)**, con detección de perfiles bot en el alta y supresión automática de inactivos antes de cada umbral de facturación. Hay dolor medido en dólares ($100 → $860 al mes), se distribuye por la Shopify App Store, se vende con ROI directo y se monta con la API de Klaviyo.
2. **Capa de suscripciones para LatAm sobre Mercado Pago y pasarelas locales (P43 + P42 + P44)**, con dunning, cambios de plan, portal de cliente y facturas, sin custodiar fondos. Es el hueco estructural más claro para hispanohablantes: Stripe no llega a Chile, Colombia ni Argentina y Mercado Pago "no es comparable" para SaaS.
3. **Conversor y visor web de archivos .pub (P23), que luego crezca a editor sencillo de boletines (P22).** Tiene fecha de cierre concreta (oct-2026), un público no técnico que busca la solución en Google y un MVP pequeño gracias a librerías de importación existentes.
4. **Kit post-Lemon Squeezy (P37 + P7):** tienda, entrega de descargas, claves de licencia y afiliados encima de Stripe Managed Payments, Paddle o cualquier MoR. Cubre lo que la migración oficial dejó fuera. Los compradores son indie hackers, fáciles de encontrar en X e Indie Hackers.
5. **Bandeja y controlador de costes de WhatsApp Business para micro-pymes hispanas (P21).** El cobro por mensaje (jul-2025 y oct-2026) hace imprevisible la factura. Un producto en español con precio fijo y optimización (ventanas de servicio, plantillas de utilidad frente a marketing) habla directamente al dolor.
6. **CRM ligero en español para freelancers creativos (P3 en ES):** propuesta, contrato, factura local (Verifactu o CFDI) y cobro con pasarela local. HoneyBook enfadó con un +89% y no tiene un equivalente hispano conocido (hipótesis por verificar, C22).
7. **Verifactu dentro de un vertical (P41)**, por ejemplo para oficios o tiendas WooCommerce y Shopify en España. La demanda es obligatoria (aunque las fechas bailen hasta 2027-2028) y la oferta genérica abunda. Para no competir en precio hay que diferenciarse por el flujo del vertical.
8. **Reservas y membresías para salones y estudios sin comisión de marketplace ni permanencia (P5 + P4)**, en español. El 20% por clientes propios y las penalizaciones de salida generan rabia documentada. El mercado está lleno, pero el mensaje "precio fijo, sin trampas" es nítido.
9. **API de quitar fondos compatible con remove.bg (P35)**, para cambiar de proveedor sin tocar código. Se construye en días con modelos abiertos. Es una oportunidad táctica y la evidencia es débil: hay que confirmar antes el cierre oficial del 1-dic-2026.
10. **Micro-web automática desde la ficha de Google, con botón de WhatsApp, para micronegocios hispanos (P31).** Google dejó sin web a negocios con "limited budget and/or insufficient tech knowledge". Es muy fácil de construir y se vende de forma local, pero la evidencia es de 2024 y la disposición a pagar es baja, así que convendría venderlo junto con P5 o P21.
