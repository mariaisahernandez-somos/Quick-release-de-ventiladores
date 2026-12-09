# F58-HS: quick release de ventiladores (concepto A: cajón con persiana)

Primer concepto en CAD para el brief del 9 de diciembre de 2026. Los STEP se generan con un script paramétrico de CadQuery. La versión por defecto se hizo para el **montaje experimental: 6 ventiladores de 40 mm a lo largo de 430 mm, con boca de túnel de 24 mm**.

![Ensamble](img/01_ensamble.png)

## Cómo funciona

Cada ranura tiene dos partes. Un **bastidor fijo**, que se atornilla una sola vez a la boca del túnel, y un **módulo portaventilador** que el técnico saca y mete a mano.

1. **Bastidor por ranura (`01_bastidor_ranura`).** Es una pieza por ventilador, impresa en 3D sin pegarla a las vecinas. Incluye el **pleno de transición**, que pasa del cuadrado de 42 × 42 mm a la boca de 70 × 24 mm. Cada ranura es un compartimiento separado hasta las aletas, así que un hueco no comunica con los vecinos por el lado de entrada. Se fija con dos pestañas M3, una bajo la lámina y otra sobre la tapa de las aletas. El frente mide 60 mm de ancho con un paso de 71.7 mm, lo que deja **≈ 11 mm libres entre módulos para meter los dedos con guante**.
2. **Persiana antirretorno (`02_marco_persiana` y 3 × `03_lama_persiana`).** Son tres lamas livianas articuladas arriba. El aire del ventilador las abre. Cuando el ventilador se detiene o el módulo sale, la gravedad y la contrapresión las cierran contra el marco. Esto cumple el requisito "sin recirculación" sin piezas que el técnico tenga que manipular.
3. **Módulo portaventilador (`04_portaventilador` y `10_modulo_repuesto_ensamble`).**
   - **Traba de clic en voladizo.** El técnico la suelta con el pulgar en el pulsador estriado de arriba y tira de la manija de abajo con los dedos. Con una mano y con guante se hace en un gesto de pinza. El diente se ve por la ventana superior del bastidor, lo que da la **indicación visual de que quedó trabado**.
   - **Poka-yoke doble.** El riel izquierdo va arriba y el derecho abajo. Además, el saliente del conector está abajo a la derecha. Al revés o invertido, el módulo **no entra**.
   - **Conector blind-mate.** El macho va en el saliente del módulo y el receptáculo flotante en el bastidor, con ±0.5 mm de juego. Está pensado para **Molex Micro-Fit BMI o Mini-Fit BMI** de 4 vías (PWM, tacómetro, V+ y GND). No hay cables sueltos.
   - **Sello axial.** Un empaque EPDM o de espuma de 2 mm (`05_empaque_EPDM`) en la cara trasera se comprime 1 mm contra el hombro del bastidor. El sello es de cara y no deslizante, así que no frena la extracción.
   - **Rejilla de dedos** integrada, con aberturas de ≤ 6 mm. El ventilador se fija con **4 pasadores de goma antivibración** tipo push-pin. No lleva piezas sueltas.
   - Lleva grabados "40 AIRE>" en la cara superior.
4. **Regleta de identificación (`06_regleta_identificacion`).** Tiene los números 1–6 en relieve y un orificio de 3 mm por ranura para LED o light-pipe, que coinciden con la alarma del controlador.

![Ranura con el módulo afuera](img/02_ranura_explosionada.png)
![Corte por el centro de la ranura](img/05_corte.png)

| Módulo, vista frontal | Módulo, vista trasera |
| --- | --- |
| ![](img/04_modulo_frente.png) | ![](img/03_modulo_trasera.png) |

## Procedimiento de cambio (objetivo ≤ 2 min)

1. Identificar el LED o número de ranura que indica la alarma.
2. Pulgar en el pulsador y dedos en la manija. Apretar y tirar. El conector se desacopla solo y la persiana se cierra.
3. Meter el módulo de repuesto. Solo entra en la orientación correcta. Empujar hasta el **clic** y verificar que el diente se ve en la ventana.

## Archivos

`step/F58HS_QR_40mm_x6/`

| Archivo | Contenido |
| --- | --- |
| `00_ensamble_completo.step` | Ensamble con colores: 6 ranuras, 5 módulos instalados (la ranura 3 sin módulo, para ver la persiana cerrada), regleta y referencia del disipador |
| `01_bastidor_ranura.step` | Bastidor de una ranura (imprimir 6) |
| `02_marco_persiana.step` / `03_lama_persiana.step` | Persiana: 1 marco y 3 lamas por ranura |
| `04_portaventilador.step` | Cuerpo del módulo |
| `05_empaque_EPDM.step` | Empaque trasero (troquelado) |
| `06_regleta_identificacion.step` | Regleta de 430 mm (imprimir en 2 mitades si la cama es < 430 mm) |
| `10_modulo_repuesto_ensamble.step` | SKU de repuesto: portaventilador, ventilador, empaque, pasadores y conector |

El ventilador, el conector y el disipador son **referencias simplificadas** para verificar el encaje, no modelos de fabricante.

## Regenerar o cambiar de tamaño

```bash
pip install cadquery
```

```bash
python3 cad/generar_quick_release.py
```

```bash
python3 cad/generar_quick_release.py 60 5
```

El primer argumento es el lado del ventilador y el segundo el número de ranuras. Con 60 mm el módulo no cabe en un paso de 71.7 mm, así que hay que bajar a 5 ranuras (86 mm de paso) o menos. El script verifica que no haya interferencias entre bastidor, módulo, ventilador, persiana y conector, y lo reporta en consola. En la versión de 40 mm el resultado es 0 mm³ en todos los pares.

## Lista de materiales y costo estimado por ranura (piloto)

Los costos son **órdenes de magnitud para un piloto** y deben cotizarse.

| Pieza | Material sugerido | Proceso | Costo aprox. (USD) |
| --- | --- | --- | --- |
| Bastidor | ASA o PC-ABS (UV y 60 °C continuos) | Impresión 3D / inyección en serie | 4–6 (impreso) |
| Portaventilador con traba | PA12 o PC-ABS (la traba necesita ≈ 2.5 % de deformación) | Impresión 3D (SLS ideal) / inyección | 3–5 |
| Marco y lamas de persiana | Marco en ASA; lamas en película de PC de 0.5–0.8 mm | Impresión / troquel | 0.5–1 |
| Empaque | Espuma EPDM adhesiva de 2 mm | Troquel | 0.2 |
| Pasadores antivibración ×4 | Silicona | Comercial | 0.4 |
| Conector blind-mate (par) | Molex Micro-Fit o Mini-Fit BMI | Comercial | 3–6 |
| Ventilador 40×40×20 PWM | Por definir (Mateo) | Comercial | 6–15 |
| **Total por ranura** | | | **≈ 17–34** |

## Supuestos y puntos abiertos

- **Eje del ventilador alineado con el centro del túnel (Z = 12 mm).** El bastidor sobresale ≈ 23 mm por debajo de la lámina y ≈ 20 mm por encima de la tapa, porque el módulo de 40 mm es más alto que la boca de 24 mm. Hay que confirmar ese espacio contra el gabinete de poste y la posición de los SFP y las fibras.
- **Inserción frontal en el sentido del aire.** El frente de los módulos queda del lado de los SFP. Hay que validar que las fibras salen por debajo o a los lados de la fila de ventiladores y no por delante.
- **Persiana:** agrega pérdida de presión. Hay que medirla al 40 % de velocidad, porque las lamas deben abrir del todo con poco caudal. Si no abren, se cambian por lamas más livianas o una compuerta tipo mariposa.
- **Las paredes entre ranuras en la salida (1.2 mm)** tapan una fracción pequeña de los canales de 6 mm. Hay que verificar el caudal frente a los ventiladores atornillados (prueba de aceptación del brief).
- **Espesores supuestos:** lámina de 3 mm y tapa de 2 mm. Se ajustan en `PLATE_T` y `LID_T`.
- **Exterior (gabinete del reporte térmico Rev A, 4 × 92 mm IP68):** este mismo patrón se escala con `F=92`, pero habría que revisar el sellado IP66 y el capuchón contra lluvia.
