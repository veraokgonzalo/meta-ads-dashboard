# HYPE — Cambios en la cuenta y públicos creados

- **Cuenta:** HYPE PRINT LAB · `act_1145206216681663` · ARS · America/Buenos_Aires
- **Período revisado:** 13/11/2026 – 27/11/2026 (datos al 27/11, 12:45)
- **Fuente:** historial de actividad y API de Meta (Graph API v21.0). Horarios en hora de Argentina.
- **Personas que hicieron cambios:** Matías Feldman (Hype), Denisse Domke, Guido Olvrsdz.

---

## 1. Resumen

- Entre el 19/11 y el 25/11 se crearon **18 públicos**. Son 3 públicos base (visitantes web, interacción con IG y un similar 1%) y 15 que Ads Manager generó al armar los similares y los conjuntos de Black Friday.
- La campaña **BF_VENTAS_2026_API** usa los 3 públicos base. Uno tiene un problema: **"Hype - LookALikes - 1%" no tiene país definido** y Meta lo reporta con el tamaño mínimo (1.000). La versión correcta, **"Similar (AR, 1%) - IG_Seguidores_Interaccion_365"**, existe y tiene unas **316.900 personas**, pero no está asignada.
- Los dos conjuntos BF tienen **Público Advantage+ activado**. Por eso los públicos funcionan como *sugerencia* y no como restricción: Meta puede mostrar los anuncios fuera de ellos.
- El público de visitantes web es muy chico (Meta informa ~20 personas), así que hoy casi no aporta al remarketing.
- **Medición:** en noviembre la web tuvo 53 compras reales y Meta atribuyó solo 2 a los anuncios. El costo por compra va de **$3.057** (si todas las ventas vinieran por los anuncios) a **$81.001** (solo las atribuidas). Ver sección 6.

---

## 2. Públicos creados

### 2.1 Cómo se relacionan

```
Píxel 1426797185497533
 └── Hype - Visitors - 30 Days  (todos los visitantes, 30 días)  ~20 personas
      ├── Similar (AR) - Hype - Visitors - 30 Days          (actualizando)
      └── Similar (AR, 1%) - Hype - Visitors - 30 Days      (actualizando)

Perfil de Instagram (todas las interacciones, 365 días)
 └── Hype - IGFollowers  (antes "IG_Seguidores_Interaccion_365")  24.500 – 28.900 personas
      ├── Hype - LookALikes - 1%  (antes "Similar (1%) - …")    SIN PAÍS · 1.000 (placeholder)  ← usado en BF
      ├── Similar (AR, 1%) - IG_Seguidores_Interaccion_365     AR 1% · 316.900               ← no usado
      ├── Similar (AR) - IG_Seguidores_Interaccion_365         AR · 316.900
      ├── Similar () - IG_Seguidores_Interaccion_365           ERROR: no se pudo crear
      ├── Similar (AR) - Hype - IGFollowers                     (actualizando)
      └── Similar (AR, 1%) - Hype - IGFollowers                 (actualizando)

Generados por el sistema (al configurar conjuntos con objetivo Compra)
 └── Pixel Audience: Purchase Event 30 Days - System Generated  × 6, ~20 personas c/u
```

### 2.2 Los 3 públicos base (los que usa Black Friday)

| Público | ID | Tipo | Regla | Tamaño | Creado | Estado |
|---|---|---|---|---|---|---|
| **Hype - Visitors - 30 Days** | `120252000836330329` | Sitio web (píxel `1426797185497533`) | Todos los visitantes de la web, retención 30 días | ~20 | 19/11 10:58 · Guido Olvrsdz | Normal, listo para usar |
| **Hype - IGFollowers** | `120252099678040329` | Cuenta comercial de Instagram | Todas las personas que interactuaron con el perfil, retención 365 días | 24.500 – 28.900 | 25/11 14:32 · Matías Feldman. Guido lo renombró a las 16:00 | Usable, todavía se está completando |
| **Hype - LookALikes - 1%** | `120252099681480329` | Similar | Origen: Hype - IGFollowers · 1% · **sin país** | 1.000 (valor mínimo) | 25/11 14:33 · Matías Feldman. Guido lo renombró a las 16:00 | Normal, pero ver hallazgo 3.1 |

### 2.3 Todos los públicos creados en el período

| # | Fecha y hora | Quién | Público | ID | Tipo | Origen / regla | Tamaño | Estado actual |
|---|---|---|---|---|---|---|---|---|
| 1 | 19/11 10:58 | Guido Olvrsdz | Hype - Visitors - 30 Days | `120252000836330329` | Web | Píxel, todos los visitantes, 30 d | ~20 | Normal |
| 2 | 25/11 14:32 | Matías Feldman | IG_Seguidores_Interaccion_365 → **Hype - IGFollowers** | `120252099678040329` | IG | Interacción con el perfil, 365 d | 24.500–28.900 | Completándose |
| 3 | 25/11 14:33 | Matías Feldman | Similar (1%) - IG_Seguidores… → **Hype - LookALikes - 1%** | `120252099681480329` | Similar | #2 · 1% · sin país | 1.000 | Normal |
| 4 | 25/11 14:33 | Matías Feldman | Similar (AR, 1%) - IG_Seguidores_Interaccion_365 | `120252099681720329` | Similar | #2 · AR · 1% | 316.900 | Normal |
| 5 | 25/11 14:33 | Matías Feldman | Similar (AR) - IG_Seguidores_Interaccion_365 | `120252099681750329` | Similar | #2 · AR | 316.900 | Normal |
| 6 | 25/11 14:33 | Matías Feldman | Similar () - IG_Seguidores_Interaccion_365 | `120252099681550329` | Similar | #2 · sin país ni % | — | **Error 433: no se pudo crear** |
| 7 | 25/11 19:18 | Matías Feldman | Similar (AR, 1%) - Hype - IGFollowers | `120252102775350329` | Similar | #2 · AR · 1% | — | Actualizando |
| 8 | 25/11 19:18 | Matías Feldman | Similar (AR) - Hype - IGFollowers | `120252102775930329` | Similar | #2 · AR | — | Actualizando |
| 9 | 25/11 19:18 | Matías Feldman | Similar (AR, 1%) - Hype - Visitors - 30 Days | `120252102775370329` | Similar | #1 · AR · 1% | — | Actualizando |
| 10 | 25/11 19:18 | Matías Feldman | Similar (AR) - Hype - Visitors - 30 Days | `120252102776100329` | Similar | #1 · AR | — | Actualizando |
| 11–16 | 25/11 19:19–19:20 | Matías Feldman (sistema) | Pixel Audience: Purchase Event 30 Days - System Generated (×6) | `…2780990329`, `…2807060329`, `…2809900329`, `…2838680329`, `…2841600329`, `…2841850329` | Web | Compradores del píxel, 30 d | ~20 c/u | Normal |

Notas:
- Los públicos #4 a #10 se generaron automáticamente: #4–#6 desde el formulario de similares y #7–#10 al guardar los conjuntos BF. Los públicos #7–#10 siguen en estado "Actualizando" y todavía no informan tamaño.
- Los 6 "Pixel Audience … System Generated" los crea Meta al configurar conjuntos que optimizan a Compra. **No están aplicados** como inclusión ni exclusión en ningún conjunto.
- El listado general de públicos de la API muestra solo #1, #2 y #3. El resto existe y responde al consultarlo por su ID.

### 2.4 Dónde se usa cada público

| Conjunto | Estado | Presupuesto | Optimización | Públicos incluidos | Excluidos | Ubicación | Advantage+ |
|---|---|---|---|---|---|---|---|
| BF_Ventas_IG+Web+Similar | Activo | $27.000/día | Compra (píxel) | #1, #2, #3 | Ninguno | Argentina | **Activado** |
| BF_Extension_1al2-12 | Pausado | $3.000/día | Compra (píxel) | #1, #2, #3 | Ninguno | Argentina | **Activado** |
| MENSAJES_MINORISTA_ADSET | Activo | $6.000/día | Conversaciones | Ninguno | Ninguno | CABA (40 km) + provincia de Buenos Aires | Activado |

---

## 3. Hallazgos sobre los públicos

### 3.1 El similar que usa Black Friday no tiene país
"Hype - LookALikes - 1%" (#3) no tiene país en su configuración y Meta lo reporta con el tamaño mínimo (1.000). El similar AR 1% del mismo origen (#4), creado en el mismo segundo, tiene 316.900 personas. Todo indica que se renombró y asignó el similar equivocado.
**Acción:** reemplazar #3 por #4 (`120252099681720329`) en los dos conjuntos BF y, si se quiere, renombrar #4 como "Hype - LookALikes - 1%".

### 3.2 Advantage+ convierte los públicos en sugerencias
Los dos conjuntos BF tienen Público Advantage+ activado. Los públicos #1–#3 orientan a Meta, pero el anuncio puede mostrarse fuera de ellos. Si la intención del nombre "IG+Web+Similar" era limitar la campaña a esos públicos, hoy no se cumple. Puede explicar parte del costo por mil alto de hoy (~$3.190).
**Decidir:** mantenerlo (más alcance en BF) o desactivarlo para que el remarketing y el similar sean estrictos.

### 3.3 El público de visitantes web casi no aporta
"Hype - Visitors - 30 Days" tiene ~20 personas. Se creó el 19/11, así que acumuló pocos días. Hoy el remarketing depende de los seguidores de IG.
**Revisar:** que el píxel esté registrando PageView en todas las páginas de la web.

### 3.4 Públicos sobrantes
Quedaron un similar con error (#6), duplicados del similar de IG (#5, #7, #8) y 6 públicos "System Generated" iguales.
**Opcional:** eliminar #6 y los duplicados que no se usen para ordenar la biblioteca. Los "System Generated" los vuelve a crear Meta, así que no vale la pena borrarlos.

### 3.5 No se excluye a los compradores
Ningún conjunto BF excluye a quienes ya compraron. En un descuento de Black Friday puede ser deliberado; si no lo es, existen los públicos #11–#16 para excluirlos.

---

## 4. Cronología de los cambios en anuncios

| Fecha y hora | Quién | Cambio |
|---|---|---|
| 19/11 10:53 | Matías Feldman | Eliminó a una persona de la cuenta |
| 20/11 12:40–12:41 | Matías Feldman | Pausó y reactivó la campaña TRAFICO |
| 20/11 15:57–16:00 | Denisse Domke | Pausó REEL_LANZAMIENTO, REEL_PASOAPASO, VIDEO_SOMOSHYPE y la publicación de IG de 2024. Pausó los conjuntos MENSAJES_ADSET y ENE26_TRAFICO_ADSET. Pausó CARRUSEL_NAVIDAD |
| 20/11 15:59 | Denisse Domke | Creó **REEL_NAVIDEÑOS** en MENSAJES_MINORISTA (aprobado 16:04, con entrega desde 16:26) |
| 23/11 10:49–11:25 | Meta | Cuenta en **período de gracia** por pago. Se saldó con 5 cobros por $44.357 |
| 25/11 14:32–16:00 | Matías Feldman / Guido Olvrsdz | Creación de públicos de IG y similares (sección 2) |
| 25/11 18:46–19:17 | Matías Feldman | Subió ~27 imágenes a la biblioteca |
| 25/11 19:18 | Matías Feldman | Creó la campaña **BF_VENTAS_2026_API**: conjunto BF_Ventas_IG+Web+Similar ($27.000/día) con BF_Carrusel_25OFF, y conjunto BF_Extension_1al2-12 ($3.000/día) con BF_Carrusel_Extension. Ambos quedaron pausados |
| 25/11 19:23 | Matías Feldman | Creó **BF_MENSAJES_25OFF** en MENSAJES_MINORISTA (pausado) |
| 25/11 22:56 | Denisse Domke | Pausó REEL_NAVIDEÑOS y la campaña TRAFICO (REEL_CREARCOLECCION) |
| 26/11 (todo el día) | — | **Sin anuncios publicándose** (inversión $0) |
| 27/11 00:00 | Matías Feldman | Activó la campaña BF, BF_Carrusel_25OFF y BF_MENSAJES_25OFF. Subió MENSAJES_MINORISTA de $3.000 a **$6.000/día** |
| 27/11 00:25 | Meta (según el registro) | Cambio de creativo en los dos anuncios BF y nueva revisión. Aprobados 00:27 / 00:31, con entrega desde 00:33 |
| 27/11 09:08 | Meta | Cobro de $44.335 |

---

## 5. Resultados de hoy (27/11 hasta las 12:45)

| Anuncio | Inversión | Resultados | Costos |
|---|---|---|---|
| BF_Carrusel_25OFF | $41.695 | 13.079 impresiones · 261 clics en el enlace · 206 visitas a la web · 4 agregados al carrito · **0 compras** | $160 por clic · $10.424 por carrito · ~$3.190 por mil |
| BF_MENSAJES_25OFF | $2.565 | 5 conversaciones | $513 por conversación |

Referencia previa (20–25/11): REEL_NAVIDEÑOS consiguió conversaciones a $485 y REEL_CREARCOLECCION clics a $34. La cuenta invertía unos $5.000 por día; hoy lleva $44.260.

---

## 6. Medición de compras – noviembre

> Datos del píxel `1426797185497533` (HYPE PRINT LAB WEB) y de los informes de la cuenta, del 1/11 al 27/11 a las 18:00.

### 6.1 El píxel funciona; lo que falla es la atribución

La web sí vende: el píxel recibió compras durante todo el mes, y 5 eventos de compra el 27/11. Lo que no aparece son compras atribuidas a los anuncios.

| Evento | Calidad de coincidencia | Identificador del clic (`fbc`) | Email / teléfono | Deduplicación |
|---|---|---|---|---|
| Visita (PageView) | 6,1 | 82,6% | ~1% | OK |
| Agregar al carrito | 6,1 | 35,3% | — | — |
| Iniciar pago | 6,1 | **0%** | — | OK |
| Compra | 8,0 | **0%** | 100% | OK (event_id en navegador y servidor) |

- El identificador del clic se pierde entre la web y el checkout. Probablemente el pago se procesa en otro dominio, o la integración del servidor no envía `fbc`. Meta todavía puede cruzar por email y teléfono, pero la atribución por clic queda debilitada.
- El 74% de las compras llegan desde el servidor y el resto desde el navegador. Nunca hubo un día con más compras de navegador que de servidor, así que **las compras reales se cuentan con los eventos del servidor**. Los eventos totales incluyen duplicados.
- La atribución no está rota del todo: el 25/11 Meta atribuyó 2 compras a REEL_CREARCOLECCION (TRAFICO) por $59.980.

### 6.2 Historial del mes

| Período | Qué estaba activo | Inversión | Carritos en la web | Compras reales en la web | Compras atribuidas |
|---|---|---|---|---|---|
| 1–6/11 (Cyber) | TRAFICO + MENSAJES_MINORISTA | $31.149 | 108 | 25 | 0 |
| 7–9/11 | Sin anuncios | $0 | 24 | 1 | — |
| 10–19/11 | TRAFICO + MENSAJES_MINORISTA | $49.795 | 68 | 9 | 0 |
| 20–25/11 | TRAFICO + MENSAJES_MINORISTA | $30.283 | 31 | 11 | 2 |
| 26/11 | Sin anuncios | $0 | 11 | 3 | — |
| 27/11 (BF, hasta 18:00) | BF_VENTAS + MENSAJES_MINORISTA | $50.776 | 10 | 4 | 0 |
| **Mes** | | **$162.003** | **252** | **53** (72 eventos con duplicados) | **2** |

Lo que muestra:
1. **Meta atribuyó el 4% de las compras de la web (2 de 53) y el 5% de los carritos (12 de 252).** El problema empieza antes del checkout; el dato faltante en el pago lo empeora, pero no lo explica todo.
2. **Cyber vendió y los anuncios no se llevaron nada.** Entre el 3 y el 5/11 hubo 22 compras reales y más de 75 carritos, con 0 atribuidos.
3. **Con o sin anuncios, la web vende parecido:** ~1 compra por día en los días sin anuncios (7–9 y 26/11), y ~1 por día con anuncios entre el 10 y el 24/11.
4. **Hasta el 27/11 ninguna campaña buscaba compras.** TRAFICO optimizaba a clics y MENSAJES_MINORISTA a conversaciones (122 conversaciones en el mes). Las ventas cerradas por WhatsApp no las ve el píxel.

### 6.3 Costo por compra por período

Hay tres formas de calcularlo, según cuántas compras se le asignen a los anuncios:

- **Costo por compra total:** gasto ÷ todas las compras reales de la web. Es el piso, porque supone que todas las ventas vinieron por los anuncios.
- **Costo según Meta:** gasto ÷ compras atribuidas. Es el techo, porque la medición pierde datos.
- **Estimado sobre la base:** gasto ÷ compras por encima de la base de ~1 compra por día que vendieron los días sin anuncios (4 compras en 4 días). Es una aproximación.

| Período | Inversión | Compras reales | **Costo por compra total** | Compras sobre la base | Costo estimado | Compras atribuidas | Costo según Meta |
|---|---|---|---|---|---|---|---|
| 1–6/11 Cyber | $31.149 | 25 | **$1.246** | 19 | ~$1.640 ¹ | 0 | — |
| 10–19/11 | $49.795 | 9 | **$5.533** | 0 | sin efecto visible | 0 | — |
| 20–25/11 | $30.283 | 11 | **$2.753** | 5 | ~$6.060 | 2 | $15.142 |
| 27/11 BF (hasta 18:00) | $50.776 | 4 | **$12.694** | 3 | ~$16.900 ² | 0 | — |
| **Mes** | **$162.003** | **53** | **$3.057** | — | — | **2** | **$81.001** |

¹ Sobreestima a los anuncios: durante Cyber la promo también vendía sola.
² Día incompleto y con promo BF.

**Contra el ticket:** las 2 compras atribuidas promediaron ~$30.000 (no está confirmado que el resto de los pedidos tenga un ticket similar). A ese ticket:
- Cyber y 20–25/11 son rentables aun con el costo estimado sobre la base.
- 10–19/11 no muestra ventas web por encima de la base.
- Black Friday arranca a ~$12.700–16.900 por compra: por debajo del ticket, pero es el período más caro del mes.
- El gasto del mes se cubre con ~6 ventas generadas por los anuncios, sumando web y WhatsApp.

**Para cerrar con números exactos** hacen falta los pedidos de noviembre de la tienda, separados por origen, más las ventas cerradas por WhatsApp.

---

## 7. Pendientes

1. **Corregir el similar de BF** (3.1): cambiar "Hype - LookALikes - 1%" por "Similar (AR, 1%) - IG_Seguidores_Interaccion_365".
2. **Definir Advantage+** en los conjuntos BF (3.2).
3. **Revisar el presupuesto de BF_Carrusel_25OFF:** a las 18:00 ya había gastado el 170% del diario y Meta corta al 175% (~$47.250). Puede quedarse sin entrega esta noche.
4. **Pedir a Hype los pedidos de noviembre separados por origen**, incluidas las ventas por WhatsApp (6.3).
5. **Agregar UTMs a los anuncios** para que la tienda pueda separar las ventas que llegan desde Meta.
6. **Cambiar el destino del carrusel BF:** hoy todas las tarjetas llevan a `hypeprintlab.com/`. Conviene llevarlas a la colección BF o a cada categoría.
7. **Corregir el envío de `fbc` en el pago y la compra** con quien configuró la integración de la tienda (6.1).
8. **Mañana a la mañana:** si BF_VENTAS sigue sin compras atribuidas, pasar presupuesto a BF_MENSAJES u optimizar el conjunto a "Agregar al carrito".
9. **Activar BF_Extension_1al2-12 el 1/12**, si el nombre indica las fechas previstas.
10. Opcional: limpiar los públicos sobrantes (3.4).
