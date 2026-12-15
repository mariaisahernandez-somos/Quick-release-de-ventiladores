# F58-HS: quick release de los ventiladores

Este README tiene dos conceptos:

- **Concepto C (vigente): quick release en cada ventilador.** Cada ventilador va en un portaventilador, una pieza adicional que se saca y se mete sola. La carcasa queda fija al disipador.
  - Desde el 15 de diciembre está adaptado al disipador superior V1 del Ensamblaje OE, ahora en su versión de 480 mm, con el módulo sujeto por platinas laterales y sin empaques (primera sección).
  - La sección siguiente explica el concepto con el disipador del reporte térmico. El portaventilador, la traba y el conector son los mismos en las dos versiones.
- **Concepto B (anterior): quick release del módulo completo.** Está más abajo, sin cambios.

## Concepto C en el disipador superior V1 (Ensamblaje OE)

**Revisión del 15 de diciembre de 2026.** El concepto C se adaptó al disipador superior V1 del Ensamblaje OE, en cinco pasos:

1. Primero se adaptó el módulo al disipador V1.
2. En la segunda revisión, el módulo pasó a sujetarse con platinas laterales y a tapar toda la cara de entrada del disipador.
3. En la tercera, se quitaron los empaques: la carcasa asienta directo en el disipador y cada portaventilador se ubica en apoyos rígidos, para que nada quede suelto con la vibración (ver «Sin empaques: apoyos rígidos»).
4. En la cuarta, cada ventilador pasó a sujetarse con tornillos M4 × 10 y tuercas, en vez de autorroscantes (ver «Tornillos del ventilador: M4 × 10 con tuerca»).
5. En la quinta, el módulo pasó a la versión nueva del disipador V1, de 480 mm, que llegó con un Ensamblaje OE actualizado (ver «El disipador superior V1»). Los ventiladores se reparten en la boca de 460 mm, y la carcasa y la tarjeta se alargan (483 y 441 mm). Lo demás del módulo no cambia.

- **Lo que no cambia:** la traba, el conector y la forma de cambiar un ventilador (ver «Cómo se cambia un ventilador» en la sección siguiente). El portaventilador es el mismo, con un collar de centrado al frente.
- **Lo que cambia:** la carcasa, la tarjeta, la fijación, la ubicación y los tornillos del ventilador. Además, ya no van los empaques.
- **Disipador del reporte térmico:** la versión de la sección siguiente conserva sus empaques.
- **Coordenadas:** los STEP salen en las coordenadas del Ensamblaje OE. Se insertan en el ensamble con el origen coincidente y quedan en su lugar.

| Ventilador | STEP | Ventiladores | Paso | Carcasa: ancho × fondo × alto |
| --- | --- | --- | --- | --- |
| Sanyo Denki 9WPA0612P4G001, 60 × 60 × 25 mm, IP68 | `step/F58HS_QR_por_ventilador_OE_60mm_9WPA0612P4G001.step` | 5 | 92 mm | 483 × 65.3 × 96.5 mm |
| Delta PFC0612DE-F00, 60 × 60 × 38 mm | `step/F58HS_QR_por_ventilador_OE_60mm_PFC0612DE-F00.step` | 5 | 92 mm | 483 × 78.3 × 96.5 mm |
| Delta QFR0812UHEVN9, 80 × 80 × 38 mm | `step/F58HS_QR_por_ventilador_OE_80mm_QFR0812UHEVN9.step` | 4 | 115 mm | 483 × 78.3 × 108.2 mm |

![Concepto C en el disipador superior V1, visto desde abajo](img/30_OE_ensamble_60mm_9WPA0612P4G001.png)

La infografía muestra las tres versiones en explosión, con todas las piezas propias y comerciales, su nombre y su cantidad por módulo:

![Las 3 versiones en explosión, con todas las piezas](img/34_OE_infografia_3_versiones.png)

### El disipador superior V1

Medidas tomadas del STEP del Ensamblaje OE, en la versión de 480 mm del disipador (la segunda del 15 de diciembre):

- **Aletas horizontales:** 37 aletas de 3 mm a 12.25 mm de paso y 85 mm de alto. Quedan 9.25 mm entre aletas y 8 mm de cada placa extrema a la primera aleta.
  - El aire corre a lo largo del disipador (290 mm) y entra por la cara de abajo.
  - La entrada mide 460 × 85 mm entre las placas extremas, sin rieles intermedios.
- **Base y placas extremas:** base de 10 mm y una placa extrema de 10 mm en cada lado. El ancho total es de 480 mm.
- **Protector del disipador:** lámina de 1.2 mm sobre las puntas de las aletas. Cierra los canales del lado del poste.
- **Espacio para los ventiladores:** bajo la cara de entrada quedan 50 mm hasta el fondo de la caja.
  - Del lado de la base baja la lámina frontal, que ahora es una placa plana de 50 mm de alto.
  - Del otro lado está el poste.
- **Frente a la versión de 435 mm:** el disipador es 45 mm más ancho y su cara de entrada quedó 23.8 mm más abajo en el ensamble. El fondo de la caja subió 16.2 mm, así que bajo el disipador hay 40 mm menos de espacio.

### Qué cambió en el módulo

- **Boca y paso:** el pleno unificado entrega el aire a la boca de 460 × 85 mm (415 × 85 mm con el disipador de 435 mm). El paso es de 92 mm con 5 ventiladores de 60 mm y de 115 mm con 4 de 80 mm.
- **Cara de entrada tapada por completo:** la carcasa va de la lámina frontal (0.5 mm de luz) a 2 mm más allá del protector, del lado del poste. Asienta directo en la cara de entrada del disipador, sin empaque.
  - Antes, la carcasa dejaba 3.8 mm a la lámina frontal y pasaba 1 mm del protector. Corrida contra la lámina, dejaba a la vista una franja del disipador del lado del poste.
  - Ahora, desde abajo no se ve ninguna parte de la cara de entrada.
- **Carcasa de 483 mm:** queda 1.5 mm más ancha que el disipador a cada lado y tapa las pestañas laterales del protector.
- **Bajo la caja:** con el disipador de 480 mm, el módulo sobresale por debajo del fondo de la caja (ver «Puntos abiertos»).
- **Fijación:** dos platinas laterales, una en cada extremo, en vez de los 4 tornillos M4 por debajo (ver «Fijación con platinas laterales»).
- **Ventiladores de 80 mm:** el eje sigue corrido 7.5 mm hacia el poste, para que los portaventiladores le dejen 5.5 mm a la lámina frontal.
  - El difusor lleva ese aire a la boca: abre 26° del lado de la base y cierra 15° del lado del protector. Con los de 60 mm abre 31° por lado, como antes.
- **Portaventilador:** es la misma pieza del concepto C, con un collar de centrado al frente (ver «Sin empaques: apoyos rígidos»).

![Corte por la bahía 2](img/31_OE_corte_60mm_9WPA0612P4G001.png)

### Sin empaques: apoyos rígidos

![Apoyos rígidos del portaventilador y de la carcasa](img/33_OE_apoyos_rigidos_60mm_9WPA0612P4G001.png)

Ya no van el empaque de cada ventilador (`03_empaque_ventilador`) ni el empaque de salida (`04_empaque_salida`). En su lugar, cada pieza queda apoyada en puntos rígidos, sin nada blando que la deje moverse con la vibración. Los números son los de la imagen.

- **Carcasa sobre el disipador (1):** la cara de salida de la carcasa asienta directo en la base, en las placas extremas y en el borde del protector.
  - Se sube hasta que toca y se aprietan los 4 moleteados de las platinas (ver «Fijación con platinas laterales»).
  - Desde 0.3 mm antes de la cara exterior del protector, hacia el poste, la cara tiene un alivio de 0.3 mm. Así la carcasa asienta en el borde del protector, pero no toca el soporte del poste, que no es una referencia del disipador.
- **Diente en el labio (2):** con el frente contra la carcasa, el diente queda 0.2 mm detrás del labio. En el OE los ventiladores soplan hacia arriba, así que el peso del portaventilador y el empuje del ventilador lo apoyan en el labio.
- **Collar en la boca (3):** los primeros 5 mm de la camisa, detrás del frente, tienen 0.1 mm de luz por lado con el alojamiento. En el resto de la camisa la luz sigue siendo de 0.5 mm.
- **Banda junto a la mampara (4):** los últimos 4 mm del alojamiento se angostan a 0.1 mm por lado, con un chaflán de entrada de 0.4 mm.
- **Anclaje del brazo:** en la banda, la ranura del brazo de la traba se angosta a 0.2 mm por lado alrededor del anclaje. Lo guía de lado y cierra el paso del aire por la ranura.
- **Quilla y ventilador:** la quilla sigue en su ranura, con 0.3 mm por lado. El ventilador sigue atornillado al portaventilador con sus 4 tornillos.
- **Luz a la mampara:** el ventilador y la camisa quedan a 0.8 mm de la mampara. Es más que la tolerancia de fondo del ventilador (±0.5 mm, hay que verificarla en el plano), así que nunca la tocan antes de trabar.
- **Sello:** sin empaques, el aire queda contenido por contacto y por luces de 0.1 a 0.3 mm.
  - Lo que se escapa es aire fresco que acaba de pasar por el ventilador, no aire caliente de las aletas.
  - Por una estimación, es del orden de 1 a 2 % del caudal. Hay que medirlo en el prototipo.
- **Medidas:** sin el empaque de salida, la carcasa sube 1 mm y queda pegada al disipador.
  - Los ventiladores suben 1.2 mm, porque la luz de 0.8 mm a la mampara reemplaza al empaque de 2 mm.
  - La carcasa queda 0.2 mm más corta.
- **Si un portaventilador no traba,** en el OE baja por su peso. Así no puede quedar a medio meter sin que se note, pero hay que sostenerlo de la manija hasta oír el clic.

### Fijación con platinas laterales

![Platina lateral: armado y despiece](img/32_OE_platina_lateral_60mm_9WPA0612P4G001.png)

- **Platinas:** dos platinas comerciales de aluminio de 1/8" × 3/4" (3.2 × 19.1 mm), de 106 mm de largo.
  - Van verticales, una en la cara exterior de cada placa extrema del disipador.
  - Están centradas a 23 mm de la raíz de las aletas, entre la base y la pestaña del protector, a 3.7 mm de ella.
- **Platina al disipador:** 2 tornillos avellanados M4 × 10 (DIN 7991, inoxidable) por platina, a 12 y 32 mm sobre la cara de entrada.
  - Entran en roscas M4 de la placa extrema, que hay que agregar al disipador (ver «Puntos abiertos»).
  - Las cabezas quedan a ras de la platina.
- **Módulo a la platina:** 2 tornillos moleteados M4 × 8 (tipo DIN 464, inoxidable) por lado, a 18 y 52 mm bajo la cara de entrada.
  - Pasan por ranuras verticales de la platina y entran en insertos roscados M4 de latón, termofijados en los extremos de la carcasa.
  - Se aprietan a mano.
- **Ranura guía:** cada extremo de la carcasa tiene una ranura abierta arriba y abajo, con 0.25 mm de holgura por lado. La platina entra en ella cuando el módulo sube, así que centra el módulo a lo ancho y lo guía.
- **Ranuras de la platina:** dejan bajar el módulo 4 mm y subir 0.5 mm desde su posición. Con los moleteados flojos, el módulo queda colgado de ellos y no se cae.
- **Hacia afuera:** las cabezas de los moleteados quedan 12.2 mm fuera de cada placa extrema.

**Montar el módulo** (las platinas ya están atornilladas al disipador):

1. Subir el módulo entre las dos platinas, que entran en sus ranuras guía.
2. Poner los 4 moleteados sin apretar. El módulo queda colgado.
3. Empujar el módulo hacia arriba hasta que la carcasa asiente en el disipador y apretar los 4 moleteados a mano.

**Bajar el módulo:** aflojar los 4 moleteados (el módulo baja 4 mm y queda colgado), sostenerlo y sacarlos. Para cambiar un ventilador no hace falta bajarlo: el portaventilador sale solo, como antes.

**Piezas comerciales de la fijación**, para un módulo:

| Pieza | Cantidad |
| --- | --- |
| Platina de aluminio de 1/8" × 3/4" × 106 mm, con 2 avellanados y 2 ranuras (`06_platina_lateral`) | 2 |
| Tornillo avellanado M4 × 10, DIN 7991, inoxidable | 4 |
| Tornillo moleteado M4 × 8, tipo DIN 464, inoxidable | 4 |
| Inserto roscado M4 de latón para termofijar, de 5.6 mm de diámetro y 5.7 mm de largo | 4 |

### Tornillos del ventilador: M4 × 10 con tuerca

En el disipador V1, cada ventilador va al portaventilador con 4 tornillos M4 × 10 y 4 tuercas, en vez de los autorroscantes genéricos.

- **Por qué:** Sanyo Denki desaconseja los autorroscantes en sus ventiladores, porque pueden deformar o partir el marco ([San Ace, tornillos autorroscantes](https://products.sanyodenki.com/info/sanace/en/technical_material/tapping.html)). Además, los agujeros del frente del portaventilador (4.5 mm) son de paso para M4.
- **Tornillo:** M4 × 10 de cabeza redonda (ISO 7045), inoxidable A2. Entra por el frente del portaventilador, de 3 mm. No lleva arandela: con M4 × 10 no alcanza.
- **Tuerca:** M4 DIN 934 (7 mm entre caras y 3.2 mm de alto), inoxidable A2. Va detrás de la pestaña frontal del ventilador, en la esquina abierta del marco.
- **Ranura de la tuerca:** la camisa tiene una ranura en cada esquina, en su pared lateral. La tuerca entra de lado hasta su agujero, y las caras de la ranura no la dejan girar. Dentro del alojamiento, la carcasa tapa las ranuras.
- **Armado (en el taller):**
  1. Meter el ventilador en la camisa por detrás.
  2. Meter las 4 tuercas por sus ranuras.
  3. Atornillar por el frente, a no más de 0.78 N·m: es el máximo que da Sanyo Denki para tornillos M4.
- **Supuesto, para verificar en el plano de cada ventilador:** la pestaña frontal mide 3.5 mm y detrás tiene la esquina abierta. El ventilador de referencia del STEP se dibujó así.
  - Con M4 × 10, la tuerca entra completa si la pestaña mide hasta 3.8 mm. Con 3.5 mm, la rosca sale 0.3 mm de la tuerca.
  - Si la pestaña mide más, hay que pasar a M4 × 12.
  - Si la esquina es cerrada (el agujero atraviesa todo el ventilador), la tuerca no cabe y hay que cambiar la sujeción.
- **Cantidades:** 20 tornillos y 20 tuercas con los de 60 mm, y 16 de cada uno con el de 80 mm.

### Ubicación en el Ensamblaje OE

- **Ejes:** x es la vertical (hacia arriba), y va de la caja hacia el poste en negativo y z a lo ancho.
- **Altura (x):** la carcasa va de x = −37.5 mm (la cara de entrada del disipador, donde asienta) hasta x = −102.8 mm con la 9WPA y −115.8 mm con la PFC y la QFR.
  - Las manijas llegan a −120.8 mm con la 9WPA y a −133.8 mm con la PFC y la QFR.
  - El fondo de la caja está en −87.5 mm.
  - Las platinas van de x = −101.5 a 4.5 mm.
- **Profundidad (y):** la carcasa va de −34.15 a −130.65 mm con los de 60 mm y de −34.15 a −142.35 mm con el de 80 mm.
  - La lámina frontal está en −33.65 mm, la cara exterior del protector en −128.65 mm y el plano del soporte de poste en −148.65 mm.
  - Las platinas van centradas en y = −65.45 mm.
- **Ancho (z):** la carcasa va de 735.4 a 1218.4 mm. Con las platinas, de 733.7 a 1220.1 mm, y con las cabezas de los moleteados, de 724.7 a 1229.1 mm.
- **Bahías:** la 1 queda en el extremo z+ (centro en z = 1160.9 mm con los de 60 mm y 1149.4 mm con el de 80 mm). El número de cada bahía va en la cara de abajo de la carcasa.
- **Referencias simplificadas:** las piezas `ref_` del STEP son copias simplificadas del disipador, el protector y la pared de la lámina frontal. Al insertar el STEP en el ensamble se suprimen.
- **Piezas sueltas:** las de la carpeta de cada STEP están en las coordenadas del modelo, no en las del ensamble.

### Revisión contra el Ensamblaje OE

El módulo se revisó contra las piezas reales del Ensamblaje OE, en su versión con el disipador de 480 mm, con `cad/revisar_en_ensamble.py`. El STEP del ensamble no está en el repositorio.

| Luz mínima entre | 9WPA | PFC | QFR |
| --- | --- | --- | --- |
| Carcasa y lámina frontal | 0.5 mm | 0.5 mm | 0.5 mm |
| Tornillos de la tarjeta y lámina frontal | 4.9 mm | 4.9 mm | 2.4 mm |
| Portaventilador y lámina frontal | 8.0 mm | 8.0 mm | 5.5 mm |
| Carcasa y chapa cuerpo | 1.7 mm | 1.7 mm | 1.7 mm |
| Tornillos de la tarjeta y chapa cuerpo | 6.1 mm | 6.1 mm | 3.6 mm |
| Carcasa y disipador o protector | contacto (asienta) | contacto | contacto |
| Carcasa y soporte de poste, por arriba | 0.3 mm (alivio) | 0.3 mm | 0.3 mm |
| Carcasa y plano del soporte de poste, hacia el poste | 18.0 mm | 18.0 mm | 6.3 mm |
| Platina y pestaña del protector | 3.7 mm | 3.7 mm | 3.7 mm |
| Carcasa y fondo de la caja | 15.3 mm por debajo | 28.3 mm por debajo | 28.3 mm por debajo |
| Manijas y fondo de la caja | 33.3 mm por debajo | 46.3 mm por debajo | 46.3 mm por debajo |

- **Solapes:** solo los 4 tornillos avellanados con el disipador (343 mm³), porque el disipador V1 todavía no tiene esas roscas (ver «Puntos abiertos»).
- **Contactos:** la carcasa asienta en el disipador y en el borde del protector, y las platinas en las placas extremas. Son los apoyos de la fijación.
- **Chapa transceivers:** con el disipador más abajo, queda a más de 10 mm del módulo.
- **Revisión interna:** el generador revisó 202 pares con cada ventilador de 60 mm y 171 con el de 80 mm, sin interferencias.
  - Incluye la pared de la lámina frontal, el barrido de cada portaventilador al sacarlo, la subida del módulo entre las platinas, los tornillos y los insertos.
  - También revisa las tuercas de los ventiladores y la entrada de cada una por su ranura.
  - También revisa que quede material alrededor de las roscas de las placas extremas y de los insertos.

| 9WPA0612P4G001 | PFC0612DE-F00 | QFR0812UHEVN9 |
| --- | --- | --- |
| ![](img/30_OE_ensamble_60mm_9WPA0612P4G001.png) | ![](img/30_OE_ensamble_60mm_PFC0612DE-F00.png) | ![](img/30_OE_ensamble_80mm_QFR0812UHEVN9.png) |
| ![](img/31_OE_corte_60mm_9WPA0612P4G001.png) | ![](img/31_OE_corte_60mm_PFC0612DE-F00.png) | ![](img/31_OE_corte_80mm_QFR0812UHEVN9.png) |
| ![](img/32_OE_platina_lateral_60mm_9WPA0612P4G001.png) | ![](img/32_OE_platina_lateral_60mm_PFC0612DE-F00.png) | ![](img/32_OE_platina_lateral_80mm_QFR0812UHEVN9.png) |
| ![](img/33_OE_apoyos_rigidos_60mm_9WPA0612P4G001.png) | ![](img/33_OE_apoyos_rigidos_60mm_PFC0612DE-F00.png) | ![](img/33_OE_apoyos_rigidos_80mm_QFR0812UHEVN9.png) |

### Insertar el módulo en el Ensamblaje OE

`cad/insertar_en_ensamble.py` junta el STEP del módulo y el del ensamble en un solo STEP:

- El módulo queda en su lugar, sin las referencias simplificadas (`ref_`).
- La raíz tiene dos hijos: el ensamble, tal como estaba, y el módulo.

```bash
python3 cad/insertar_en_ensamble.py cad/step/F58HS_QR_por_ventilador_OE_60mm_9WPA0612P4G001.step Ensamblaje_OE.STEP Ensamblaje_OE_con_QR.step
```

El resultado tiene el diseño completo del equipo, así que **no se sube a este repositorio**, que es público.

### Medidas de cada versión (disipador V1)

| Ventilador | Bahías | Paso | Carcasa: ancho × fondo × alto | Fondo con manijas | Plástico: carcasa / portaventilador |
| --- | --- | --- | --- | --- | --- |
| 9WPA0612P4G001 | 5 | 92 mm | 483 × 65.3 × 96.5 mm | 83.3 mm | 445 / 27 cm³ |
| PFC0612DE-F00 | 5 | 92 mm | 483 × 78.3 × 96.5 mm | 96.3 mm | 526 / 34 cm³ |
| QFR0812UHEVN9 | 4 | 115 mm | 483 × 78.3 × 108.2 mm | 96.3 mm | 537 / 46 cm³ |

Cada platina tiene 6 cm³ de aluminio, unos 16 g.

### Archivos (disipador V1)

| Archivo | Contenido |
| --- | --- |
| `step/F58HS_QR_por_ventilador_OE_60mm_9WPA0612P4G001.step` | Carcasa, tarjeta, platinas con sus tornillos e insertos y 5 portaventiladores con sus ventiladores, más las referencias simplificadas del equipo |
| `step/F58HS_QR_por_ventilador_OE_60mm_PFC0612DE-F00.step` | Lo mismo, con PFC0612DE-F00 |
| `step/F58HS_QR_por_ventilador_OE_80mm_QFR0812UHEVN9.step` | Lo mismo, con 4 QFR0812UHEVN9 |
| `stl/F58HS_QR_por_ventilador_OE_<ventilador>_stl.zip` | Las piezas en STL: 15 distintas, 88 en total con los de 60 mm y 74 con el de 80 mm. Están en las coordenadas del ensamble |
| `insertar_en_ensamble.py` | Junta el STEP del módulo con el del ensamble (ver «Insertar el módulo en el Ensamblaje OE») |
| `img/34_OE_infografia_3_versiones.png` | Las 3 versiones en explosión, con la lista de piezas |

Cada STEP tiene una carpeta con el mismo nombre y sus piezas: `01_carcasa`, `02_portaventilador`, `05_tarjeta_ventiladores_ref`, `06_platina_lateral` y `10_portaventilador_con_ventilador_repuesto`. Sin empaques, ya no están `03_empaque_ventilador` ni `04_empaque_salida`.

### Regenerar (disipador V1)

```bash
python3 cad/generar_qr_por_ventilador.py 9WPA0612P4G001 OE
```

```bash
python3 cad/generar_qr_por_ventilador.py PFC0612DE-F00 OE
```

```bash
python3 cad/generar_qr_por_ventilador.py QFR0812UHEVN9 OE
```

Para los ZIP con las piezas en STL:

```bash
python3 cad/exportar_stl.py cad/step/F58HS_QR_por_ventilador_OE_60mm_9WPA0612P4G001.step
```

Para revisar el módulo contra el ensamble del equipo (cambia la ruta por la del STEP del Ensamblaje OE):

```bash
python3 cad/revisar_en_ensamble.py cad/step/F58HS_QR_por_ventilador_OE_60mm_9WPA0612P4G001.step Ensamblaje_OE.STEP
```

Si cambia el disipador, sus medidas están en `DISIPADORES["OE"]`, al principio de `cad/generar_qr_por_ventilador.py`.

### Puntos abiertos (disipador V1)

- **Roscas en las placas extremas:** el disipador V1 necesita 4 agujeros roscados M4, 2 en la cara exterior de cada placa extrema.
  - Van a 12 y 32 mm sobre la cara de entrada y a 23 mm de la raíz de las aletas.
  - En el ensamble quedan en x = −25.53 y −5.53 mm, con y = −65.45 mm, en las caras z = 1216.9 y 736.9 mm.
  - Broca de 3.3 mm y rosca de 8 mm de fondo. La placa tiene 10 mm, así que también pueden ser pasantes. El tornillo enrosca unos 6.8 mm.
  - Otra opción, sin mecanizar: un canal en T a lo largo del perfil, en la cara exterior de cada placa extrema, con tuercas de martillo M4.
- **Sin empaques, para probar en el prototipo:**
  - **Fuga de aire:** medir la presión en el pleno, o el caudal, con todos los ventiladores y con uno apagado. Si la fuga pesa, se puede bajar la luz de la banda o del collar.
  - **Vibración del ventilador:** ahora va unido rígido a la carcasa y al disipador, así que su vibración pasa al equipo sin aislamiento. Hay que medirla. Si hace falta, se pueden poner pasadores antivibración entre el ventilador y el portaventilador, por los mismos agujeros; los apoyos del portaventilador no cambian.
  - **Asiento de la carcasa:** una carcasa moldeada de 483 mm puede salir alabeada. Hay que pedir planitud en su cara de salida (por ejemplo, 0.2 mm). El borde del protector tiene que quedar al ras de la cara de entrada del disipador, o hasta 0.1 mm adentro, porque la carcasa también asienta en él.
  - **Moleteados que no se aflojen:** que tengan parche de nylon en la rosca. Conviene que los insertos tengan pestaña, o un limitador de compresión, para que la platina apriete contra metal y no contra plástico. El plástico cede con el calor y el apriete se pierde.
  - **Fondo del ventilador:** la luz de 0.8 mm a la mampara supone una tolerancia de ±0.5 mm. Hay que verificarla en el plano de cada ventilador.
- **Tornillos del ventilador:** en el plano de cada ventilador, verificar el espesor de la pestaña frontal y que la esquina detrás de ella sea abierta (ver «Tornillos del ventilador: M4 × 10 con tuerca»).
  - Con la vibración, la tuerca se puede aflojar. Si pasa, se puede usar una tuerca autoblocante DIN 985, que mide 5 mm de alto y pide M4 × 12.
- **Moleteados sueltos:** no son cautivos, así que en el poste se pueden caer. Opciones para evaluar:
  - Tornillo cautivo con resorte, tipo PEM PF11M-M4. Pide un agujero redondo de 7.92 mm en la platina, en vez de la ranura, y un alivio en la carcasa.
  - Tornillo moleteado con cuello reducido, tipo Ganter GN 653.2-M4. Queda retenido en la platina, pero la punta sobresale detrás de ella.
  - Cualquiera de los dos cambia el módulo colgado de las ranuras.
- **Moleteados hacia afuera:** las cabezas quedan 12.2 mm fuera de cada placa extrema. Con el disipador de 480 mm, las placas extremas ya son lo más ancho del equipo, así que las cabezas sobresalen 11 a 12 mm de su contorno. Hay que revisar que no estorben en el embalaje ni al montar el equipo en el poste.
- **Tarjeta de ventiladores:** va en su canal de la carcasa, abierto hacia la lámina frontal, a 6.9 mm de ella (4.4 mm con el de 80 mm).
  - Se monta en la carcasa antes de subir el módulo.
  - Para cambiarla hay que bajar el módulo (4 moleteados, sin herramientas). Los ventiladores se siguen cambiando sin bajarlo.
- **Cable al controlador:** sale por el extremo de la bahía 1 (z+), junto a la platina. Falta definir por dónde entra a la caja, por ejemplo con un prensaestopas en la lámina frontal.
- **Lado del poste:** los pulsadores de las trabas quedan del lado del poste.
  - Hasta el plano del soporte de poste hay 18 mm con los de 60 mm y 6.3 mm con el de 80 mm. Donde el poste se curva hay más espacio.
  - Hay que probar el cambio con guantes, sobre todo con el de 80 mm.
- **Módulo bajo la caja:** con el disipador de 480 mm, el fondo de la caja queda 50 mm bajo la cara de entrada (antes 90 mm), así que el módulo sobresale por debajo.
  - La carcasa sobresale 15.3 mm con la 9WPA y 28.3 mm con la PFC y la QFR. Las manijas, 33.3 y 46.3 mm.
  - Hay que revisar que no estorbe en el embalaje ni al montar el equipo en el poste, y que no quede expuesto a golpes.
  - Para subirlo habría que acortar el pleno (la salida del ventilador queda 40.3 mm bajo la cara de entrada), con un difusor más abierto.
- **Fuera del módulo, para revisar con el equipo térmico:**
  - **Salida del aire:** arriba, la pantalla de sol queda 20 mm sobre el disipador y ahora tapa todo el alto de las aletas (antes dejaba libres 10 de los 85 mm). Solo quedan destapados los canales de los extremos. El resto del aire tiene que salir de lado por ese hueco de 20 mm, hacia el poste y por los dos extremos. Por una estimación de áreas, sale por unos 14 500 mm², cerca de 49 % del paso entre aletas (29 700 mm²). Puede sumar una pérdida de presión del orden de la de las aletas.
  - **Protector:** en el ensamble nuevo, la pestaña del protector del lado z+ queda metida en la placa extrema del disipador (17 000 mm³ de solape): por dentro, el protector mide 478.6 mm y el disipador 480 mm. No afecta al módulo.
- **Los demás puntos** del concepto C siguen abiertos: recirculación, receptáculo, cable del ventilador, guantes, material y pruebas (ver «Supuestos y puntos abiertos» en la sección siguiente). Lo que allí se dice de los empaques aplica solo a la versión con el disipador del reporte térmico.

## Concepto C: quick release en cada ventilador

**Revisión del 14 de diciembre de 2026:**

- **Quick release por ventilador:** el quick release es de cada ventilador, no del módulo completo. Se quitaron los receptores laterales, los rieles, las trabas de los extremos y el conector blind-mate del módulo.
- **Carcasa fija:** queda atornillada al disipador.
- **Portaventilador:** cada ventilador va en un portaventilador, una pieza adicional. El ventilador comercial no se modifica: se sujeta con 4 tornillos por sus propios agujeros.
- **Entrada de 85 mm:** la entrada a las aletas mide 85 mm de alto (la altura marcada en rosado), igual que las aletas del reporte térmico.
- **Sin antirretorno:** va un ventilador por alojamiento, como en las versiones «sin antirretorno» del concepto B (ver «Supuestos y puntos abiertos»).

| Ventilador | STEP | Ventiladores | Carcasa: ancho × fondo × alto |
| --- | --- | --- | --- |
| Sanyo Denki 9WPA0612P4G001, 60 × 60 × 25 mm | `step/F58HS_QR_por_ventilador_60mm_9WPA0612P4G001.step` | 5 | 430 × 65.5 × 93 mm |
| Delta PFC0612DE-F00, 60 × 60 × 38 mm | `step/F58HS_QR_por_ventilador_60mm_PFC0612DE-F00.step` | 5 | 430 × 78.5 × 93 mm |
| Delta QFR0812UHEVN9, 80 × 80 × 38 mm | `step/F58HS_QR_por_ventilador_80mm_QFR0812UHEVN9.step` | 4 | 430 × 78.5 × 106.7 mm |

Con las manijas, el fondo es de 83.5 mm con la 9WPA y de 96.5 mm con la PFC y la QFR. Las imágenes muestran la versión con 9WPA0612P4G001, salvo donde se indica.

![Ensamble: carcasa fija y 5 portaventiladores](img/20_ensamble_qr_por_ventilador_60mm_9WPA0612P4G001.png)

### Cómo se cambia un ventilador

En el poste, con una mano y sin herramientas:

1. **Sacar:** apretar con el pulgar el pulsador estriado contra la manija y tirar de la manija. El portaventilador sale con su ventilador, y su conector se desacopla solo.
2. **Meter el repuesto:** con el pulsador hacia el mismo lado que en los demás. Solo entra así: la quilla de abajo y el brazo de la traba solo caben en sus ranuras (poka-yoke).
3. **Empujar hasta el clic.** El conector se acopla solo con el de la tarjeta. El frente queda apoyado en la carcasa: si no está trabado, el empaque del ventilador lo empuja hacia afuera y se ve una luz.

- **Los demás ventiladores siguen girando,** porque cada uno tiene su propio conector en la tarjeta.
- **Número del alojamiento:** está grabado en la carcasa, bajo el frente de cada portaventilador, y es el mismo de la alarma.

![Portaventilador 3 afuera: se ven el empaque en la mampara, la ranura de la quilla y el conector de la tarjeta](img/21_portaventilador_afuera_60mm_9WPA0612P4G001.png)

### Piezas

![Vista explosionada con el nombre y la cantidad de cada pieza](img/24_explosionada_qr_por_ventilador_60mm_9WPA0612P4G001.png)

- **Carcasa (`01_carcasa`), fija.** Es una sola pieza con:
  - los alojamientos numerados;
  - la mampara, con una salida redonda por ventilador;
  - el pleno unificado hasta la boca de 406 × 85 mm entre los rieles del disipador;
  - el canal de la tarjeta y las ventanas de las trabas.

  Se atornilla con 4 tornillos M4 × 20 a las puntas de los rieles del disipador. Los tornillos entran desde el frente por tubos de acceso en los extremos. La carcasa está aligerada con bolsillos que dejan paredes de 2.5 mm.
- **Portaventilador (`02_portaventilador`), uno por ventilador.** Es la pieza adicional que se cambia en campo:
  - **Camisa:** rodea el ventilador con 0.3 mm de holgura y entra en su alojamiento con 0.5 mm.
  - **Frente:** rejilla de dedos de 7.6 mm de paso y agujeros para los 4 tornillos del ventilador. Tapa 3 mm del borde del alojamiento.
  - **Manija y traba:** un brazo en voladizo sobre la camisa, con un diente que entra en una ventana de la carcasa y queda 1.3 mm detrás de un labio de 2.5 mm. El pulsador va sobre la manija, y la manija es su tope, así que el brazo no se puede forzar.
  - **Quilla:** un canal bajo la camisa, a la derecha, que lleva el receptáculo del conector y el cable del ventilador.
- **Empaque del ventilador (`03_empaque_ventilador`).** Es una junta comercial de silicona o EPDM de 3 mm, pegada a la mampara alrededor de la salida redonda. El ventilador la comprime a 2 mm al entrar, y con eso cumple tres funciones:
  - sella la salida;
  - aísla la vibración;
  - empuja el portaventilador contra el diente, así que no queda juego que suene con la vibración.
- **Empaque de salida (`04_empaque_salida`).** Es una espuma EPDM de 1 mm entre la carcasa y el disipador: va sobre las puntas de los rieles, el borde de la base y el borde del shroud.
- **Tarjeta de ventiladores (`05_tarjeta_ventiladores_ref`).** Es un circuito impreso fijo en un canal bajo la mampara, abierto por debajo:
  - Tiene un conector acodado frente a la quilla de cada alojamiento.
  - El conector del cable al controlador sale por el extremo izquierdo.
  - Se atornilla a tetones del canal con tornillos autorroscantes PT 3 × 8.
- **Comerciales:** los ventiladores, sus tornillos (4 por ventilador), los receptáculos flotantes, los conectores de la tarjeta y los tornillos M4 y PT.

| Repuesto: portaventilador con su ventilador | Corte por el centro del ventilador 1 |
| --- | --- |
| ![](img/25_portaventilador_repuesto_60mm_9WPA0612P4G001.png) | ![](img/22_corte_portaventilador_60mm_9WPA0612P4G001.png) |

### El ventilador no se modifica

- **Sujeción:** va con 4 tornillos autorroscantes estándar de ventilador, desde el frente del portaventilador, por los agujeros del propio ventilador. No se perfora, recorta ni pega nada en el ventilador.
  - En el disipador V1 van tornillos M4 × 10 con tuerca (ver «Tornillos del ventilador: M4 × 10 con tuerca»).
- **Orientación:** el ventilador entra en la camisa por detrás.
  - Con el flujo hacia las aletas, su cable cae en el paso del piso de la camisa, que está junto a la cara de salida.
  - Volteado, el cable queda adelante, contra el frente, y no tiene por dónde salir, porque la holgura alrededor del marco es de 0.3 mm.
  - Igual conviene marcar una flecha de flujo en la camisa.
- **Cable:** baja por el paso del piso, corre por la quilla y llega al receptáculo, en unos 38 mm de recorrido.
  - Lo ideal es pedir el ventilador con el cable corto y el terminal del receptáculo, si el fabricante lo ofrece como opción de pedido. Hay que confirmarlo con Sanyo Denki o Delta.
  - Si no, en el taller se corta el cable a unos 45 mm y se crimpan los terminales.
  - En los dos casos, el marco, el rotor y los agujeros del ventilador quedan como vienen.
- **Para cambiar el ventilador de un portaventilador (en el taller):** quitar los 4 tornillos, sacar el receptáculo de la quilla y sacar el ventilador por detrás.

### Conector

![Corte por la quilla: el receptáculo del portaventilador acoplado al conector de la tarjeta](img/23_corte_quilla_conector_60mm_9WPA0612P4G001.png)

- **Receptáculo flotante en la quilla:** es del tipo Molex Mini-Fit BMI del brief, con 4 vías: alimentación, tierra, PWM y tacómetro. Flota 0.8 mm para absorber las tolerancias, y se acopla solo al conector acodado de la tarjeta al empujar el portaventilador.
- **Corriente:** cada ventilador pide como máximo 0.93 A (9WPA), 1.4 A (PFC) o 1.15 A (QFR).
- **Poka-yoke:** el conector va en la quilla, que solo entra en una posición, y además es polarizado.
- **Alarma por alojamiento:** cada conector de la tarjeta lleva su tacómetro, así que el controlador sabe qué alojamiento falló. El número de la alarma es el grabado en la carcasa.
- **Hot-swap:** el conector se acopla con tensión, así que conviene que la tarjeta limite la corriente de arranque de cada salida.

### Traba

| Ventilador | Brazo hasta el pulsador | Para soltar, el pulsador baja | En el tope de la manija | Al entrar |
| --- | --- | --- | --- | --- |
| 9WPA0612P4G001 | 31 mm | 3.8 mm (0.95 %) | 4.2 mm (1.05 %) | 0.93 % |
| PFC0612DE-F00 y QFR0812UHEVN9 | 44 mm | 2.8 mm (0.34 %) | 4.2 mm (0.52 %) | 0.32 % |

- **Porcentajes:** son la deformación máxima del brazo, calculada como viga en voladizo.
- **Margen en el tope:** el diente baja 1.76 mm con la 9WPA y 2.43 mm con la PFC y la QFR. Las dos cifras pasan los 1.6 mm que necesita para soltarse.
- **Material:** las deformaciones quedan bajo el 1.5 % que se suele tomar como límite para trabas de uso repetido en plásticos como PC/ABS o ASA. Hay que confirmarlo con el material elegido y con la prueba de 50 ciclos del brief.

### Medidas de cada versión

| Ventilador | Alojamientos | Paso | Carcasa: ancho × fondo × alto | Fondo con manijas | Portaventilador: ancho × fondo × alto | Plástico: carcasa / portaventilador |
| --- | --- | --- | --- | --- | --- | --- |
| 9WPA0612P4G001 | 5 | 81.2 mm | 430 × 65.5 × 93 mm | 83.5 mm | 71.6 × 43 × 82.8 mm | 371 / 26 cm³ |
| PFC0612DE-F00 | 5 | 81.2 mm | 430 × 78.5 × 93 mm | 96.5 mm | 71.6 × 56 × 82.8 mm | 442 / 34 cm³ |
| QFR0812UHEVN9 | 4 | 101.5 mm | 430 × 78.5 × 106.7 mm | 96.5 mm | 91.6 × 56 × 102.8 mm | 468 / 46 cm³ |

- **Altura:** el disipador va de 11 mm bajo la raíz de las aletas (base) a 87 mm sobre ella (shroud).
  - Con los de 60 mm, la carcasa queda dentro de ese alto: va de 5 mm bajo la raíz a 1 mm sobre el shroud.
  - Con el de 80 mm sobresale 3.3 mm bajo la base y 5.4 mm sobre el shroud.
- **Ruta del aire:** de cada ventilador, el aire pasa por la salida redonda de la mampara a un tramo recto de 13 mm sobre el canal de la tarjeta. Luego sigue a un difusor de 20 mm que abre hasta los 85 mm.
  - Con los de 60 mm, el difusor abre 31° por lado, el mismo criterio de unos 30° del concepto B.
  - Con el de 80 mm abre 6°.

| 9WPA0612P4G001 | PFC0612DE-F00 | QFR0812UHEVN9 |
| --- | --- | --- |
| ![](img/20_ensamble_qr_por_ventilador_60mm_9WPA0612P4G001.png) | ![](img/20_ensamble_qr_por_ventilador_60mm_PFC0612DE-F00.png) | ![](img/20_ensamble_qr_por_ventilador_80mm_QFR0812UHEVN9.png) |
| ![](img/22_corte_portaventilador_60mm_9WPA0612P4G001.png) | ![](img/22_corte_portaventilador_60mm_PFC0612DE-F00.png) | ![](img/22_corte_portaventilador_80mm_QFR0812UHEVN9.png) |
| ![](img/25_portaventilador_repuesto_60mm_9WPA0612P4G001.png) | ![](img/25_portaventilador_repuesto_60mm_PFC0612DE-F00.png) | ![](img/25_portaventilador_repuesto_80mm_QFR0812UHEVN9.png) |

### Archivos

| Archivo | Contenido |
| --- | --- |
| `step/F58HS_QR_por_ventilador_60mm_9WPA0612P4G001.step` | Disipador de referencia de 85 mm, carcasa, tarjeta y los 5 portaventiladores con sus ventiladores |
| `step/F58HS_QR_por_ventilador_60mm_PFC0612DE-F00.step` | Lo mismo, con PFC0612DE-F00 |
| `step/F58HS_QR_por_ventilador_80mm_QFR0812UHEVN9.step` | Lo mismo, con 4 QFR0812UHEVN9 |

Cada STEP tiene una carpeta con el mismo nombre y sus piezas:

| Archivo | Contenido |
| --- | --- |
| `01_carcasa.step` | Carcasa fija |
| `02_portaventilador.step` | Portaventilador, sin el ventilador |
| `03_empaque_ventilador.step` | Empaque comercial del ventilador |
| `04_empaque_salida.step` | Empaque de salida |
| `05_tarjeta_ventiladores_ref.step` | Tarjeta con sus conectores, como referencia para diseñar el circuito impreso |
| `10_portaventilador_con_ventilador_repuesto.step` | El repuesto: portaventilador con su ventilador, tornillos, cable y receptáculo |

En los ensambles, cada portaventilador es un subensamble `portaventilador_con_ventilador_N`, donde N es el número del alojamiento. El ventilador, los conectores, los cables y el disipador son referencias simplificadas.

### Piezas en STL

| Archivo | Piezas |
| --- | --- |
| `stl/F58HS_QR_por_ventilador_60mm_9WPA0612P4G001_stl.zip` | 13 distintas, 64 en total |
| `stl/F58HS_QR_por_ventilador_60mm_PFC0612DE-F00_stl.zip` | 13 distintas, 64 en total |
| `stl/F58HS_QR_por_ventilador_80mm_QFR0812UHEVN9_stl.zip` | 13 distintas, 53 en total |

- **Nombres:** cada pieza distinta va una sola vez, con la cantidad entre paréntesis, por ejemplo `02_portaventilador (5).stl` o `tornillo_ventilador (20).stl`.
- **Reglas:** son las mismas del concepto B (ver «Piezas en STL» más abajo):
  - milímetros y coordenadas del ensamble;
  - malla cerrada, con 0.02 mm de desviación máxima;
  - volumen igual al del STEP, con 0.11 % de diferencia o menos;
  - sin el disipador de referencia.
- **Para imprimir el piloto** sirven la carcasa y los portaventiladores. La carcasa mide 430 mm de ancho; los portaventiladores son pequeños.

### Regenerar

```bash
python3 cad/generar_qr_por_ventilador.py 9WPA0612P4G001
```

```bash
python3 cad/generar_qr_por_ventilador.py PFC0612DE-F00
```

```bash
python3 cad/generar_qr_por_ventilador.py QFR0812UHEVN9
```

Para los ZIP con las piezas en STL, después de generar el STEP:

```bash
python3 cad/exportar_stl.py cad/step/F58HS_QR_por_ventilador_60mm_9WPA0612P4G001.step
```

El script hace estas revisiones:

- **Interferencias:** entre la carcasa, el disipador, los empaques, la tarjeta, los conectores, los portaventiladores, los ventiladores, los tornillos y los cables. También entre portaventiladores vecinos.
- **Montaje:**
  - Cada portaventilador entra y sale por el frente sin tocar nada, con el brazo de la traba bajado lo justo para pasar el labio.
  - El receptáculo llega derecho a su conector.
  - La tarjeta entra por debajo.
- **Retención:** si el portaventilador sale 0.5 mm, el diente choca con el labio.
- **Tornillos y sólidos:** cada tornillo M4 rosca en su riel y cada PT en su tetón. Cada pieza es un solo sólido.

Ningún caso interfiere. Hay 143 revisiones con cada ventilador de 60 mm y 118 con el de 80 mm.

### Supuestos y puntos abiertos

- **85 mm:** se tomó como el alto libre de la entrada a las aletas (la línea rosada), igual a las aletas del reporte térmico.
- **Disipador de referencia:** es el del reporte térmico, con los 430 mm de ancho del brief:
  - aletas de 85 × 1.5 mm a 18.5 mm de paso;
  - base de 11 mm;
  - rieles de 12 mm;
  - shroud de 2 mm.

  El reporte térmico usa 500 mm de ancho. Si queda así, basta cambiar `W` en el script.
- **Rosca en los rieles:** la carcasa necesita 4 agujeros M4 de unos 12 mm de fondo en las puntas de los rieles, a 20 y 68 mm de la raíz de las aletas.
  - El reporte térmico ya prevé que los rieles reciban los tornillos de la bandeja de ventiladores.
  - Hay que confirmarlo con el diseño del disipador.
- **Recirculación por un ventilador detenido:** sin antirretorno, por un ventilador detenido se devuelve aire de los demás.
  - Se estiman 15–40 CFM con los de 60 mm y 27–70 CFM con el de 80 mm (ver «Antirretorno» en el concepto B).
  - No cumple «sin recirculación» del brief.
  - Si hace falta, el portaventilador puede llevar dos ventiladores en serie, como en el concepto B. El portaventilador y el alojamiento crecen 27 mm de fondo con la 9WPA y 40 mm con la PFC y la QFR.
- **Durante el cambio,** el alojamiento queda abierto unos segundos, y por el hueco también se devuelve aire.
  - El brief pide que, con un módulo retirado, los demás no recirculen aire por el hueco. Con el quick release por ventilador, eso solo se logra con una compuerta en cada salida, una pieza móvil como las que se descartaron por riesgo de atasco.
  - Según el reporte térmico, aun con todos los ventiladores detenidos, el SFP más caliente tarda 19 minutos en hacer la mitad de su subida y se estabiliza dentro del límite. Un cambio de menos de 2 minutos no debería comprometerlo.
  - Hay que confirmarlo con el equipo térmico.
- **Receptáculo en la quilla:** su alojamiento está simplificado. Hay que ajustarlo a las trabas de panel del conector elegido.
- **Salida del cable y agujeros del ventilador:** el paso del cable supone que el cable sale por la esquina inferior derecha, del lado de salida, y que los agujeros son de 4.3 mm. Hay que confirmarlo con el plano del ventilador elegido.
- **Guantes:** el hueco detrás de la manija mide 11 mm de fondo. De ancho mide 28 mm con los de 60 mm y 50 mm con el de 80 mm, porque la manija pasa entre los tornillos del ventilador.
  - Hay que probarlo con los guantes de los técnicos.
  - Si queda justo, se alarga la manija unos milímetros.
- **Antivibración (deseable del brief):** el empaque aísla la salida del ventilador. Si hace falta más, se pueden cambiar los 4 tornillos por pasadores antivibración de silicona comerciales, por los mismos agujeros.
- **Material:** para exterior y 60 °C, ASA o PC/ABS con estabilizador UV. Hay que validar la traba con el material elegido.
- **Validar en prototipo:**
  - Cambio con guantes y con una mano, en menos de 2 minutos.
  - 50 ciclos de inserción y retiro.
  - Flujo y presión.
  - Retorno con un ventilador detenido y con un alojamiento abierto.
  - Ruido y vibración.

**Frente al concepto B:**

- **Lo que se gana:**
  - Se cambia un ventilador sin sacar los demás ni detener el equipo.
  - El repuesto es más pequeño y barato: un portaventilador con su ventilador, que puede ser un SKU propio.
  - La carcasa queda fija: no hay receptores, rieles ni trabas de 430 mm.
  - El cambio se hace con una mano, no con dos.
- **Lo que se pierde:**
  - El antirretorno por pares, que se puede recuperar con dos ventiladores por portaventilador.
  - Hay 5 trabas (4 con el de 80 mm) en vez de 2.

# Concepto B (anterior): quick release del módulo completo

El concepto B está adaptado a tres ventiladores comerciales. Hay un STEP por ventilador, con su tamaño y su referencia en el nombre:

| Ventilador | STEP | Ventiladores | Módulo: alto × fondo |
| --- | --- | --- | --- |
| Sanyo Denki 9WPA0612P4G001, 60 × 60 × 25 mm | `step/F58HS_QR_60mm_9WPA0612P4G001.step` | 10: 5 posiciones × 2 | 79 × 103 mm |
| Delta PFC0612DE-F00, 60 × 60 × 38 mm | `step/F58HS_QR_60mm_PFC0612DE-F00.step` | 10: 5 posiciones × 2 | 79 × 129 mm |
| Delta QFR0812UHEVN9, 80 × 80 × 38 mm | `step/F58HS_QR_80mm_QFR0812UHEVN9.step` | 8: 4 posiciones × 2 | 99 × 147 mm |

Ninguno de los tres es contrarrotante, así que el antirretorno son **dos ventiladores iguales en serie en cada posición**: si uno se detiene, el otro sigue empujando hacia las aletas (ver «Antirretorno»).

También hay una versión de cada ventilador con **uno solo por posición y sin antirretorno**, para comparar, con sus piezas en STL (ver «Versiones con un solo ventilador por posición»).

## Revisiones

- **10 de diciembre de 2026**, tras revisar el concepto A con el equipo:
  - La salida hacia las aletas es un solo pleno de 430 mm.
  - El quick release es del módulo completo.
  - El módulo se sujeta y se libera desde los extremos laterales, para que el técnico tenga acceso con el equipo en el poste.
- **11 de diciembre**:
  - Carcasa en dos piezas, tapa frontal y cuerpo.
  - Tarjeta de ventiladores y tornillos PT 3 × 12.
  - Antirretorno con ventiladores contrarrotantes, en lugar de la lámina de PET.
- **11 de diciembre, esta versión**:
  - Tres ventiladores comerciales.
  - Antirretorno con dos ventiladores en serie.
  - Dos cables y dos conectores por posición.
  - Versiones con un solo ventilador por posición, sin antirretorno, para comparar.
  - Piezas en STL y vista explosionada de las versiones sin antirretorno.

El concepto A sigue en el historial de git, en el commit `fbbbf9c`. Su vista explosionada está en `img/09_explosionada_concepto_A.png`. La versión con contrarrotantes está en el commit `be98f81`, y sus STEP siguen en `step/F58HS_QR_modulo_*` (ver «Alternativas»).

Las imágenes muestran la versión con 9WPA0612P4G001, salvo donde se indica.

![Ensamble](img/01_ensamble.png)
![Módulo afuera](img/02_modulo_afuera.png)

## Cómo funciona

- **Carcasa del módulo, en dos piezas** unidas con tornillos autorroscantes para plástico, sin tuercas (ver «Unión de las dos piezas»):
  - **Tapa frontal (`01a_tapa_frontal`):** placa de 3 mm con las rejillas de dedos, el número de cada posición y las manijas de los extremos. Aprieta los ventiladores contra sus empaques y cierra el canal de la tarjeta.
  - **Cuerpo (`01b_cuerpo`):** una sola pieza con los alojamientos de los ventiladores, la mampara con una salida redonda por posición, el pleno unificado hasta la boca de 430 × 24 mm, los rieles, las trabas con pulsador y el canal de la tarjeta.
- **Dos ventiladores iguales en serie por posición:** el A adelante y el B atrás, con el mismo sentido de flujo, hacia las aletas. Son el antirretorno (ver «Antirretorno»).
- **Empaque antivibración (`02_empaque_ventilador`).** Es una junta comercial de silicona o EPDM de 2 mm, y van dos por posición: una entre el A y el B, y otra entre el B y la mampara. Aísla la vibración y sella cada ventilador, así el aire no puede rodearlo.
- **Tarjeta de ventiladores (`06_tarjeta_ventiladores_ref`).** Es un circuito impreso en L con dos conectores por posición (A y B) y el conector blind-mate (ver «Cableado»).
- **Empaque de salida (`03_empaque_salida`).** Es una espuma EPDM de 1 mm en la cara de salida, comprimida contra la lámina de aluminio, las aletas y la tapa de las aletas.
- **Receptores laterales (`04_receptor_izquierdo`, `05_receptor_derecho`).** Son dos piezas fijas que abrazan los extremos del disipador, con pestañas M3 bajo la lámina de aluminio y sobre la tapa de las aletas. Cada una tiene:
  - **Ranura de riel** a distinta altura en cada lado, para que el módulo no entre al revés.
  - **Canal y ventana para la traba:** el diente se ve por la ventana cuando el módulo queda trabado.
  - **Conector blind-mate**, solo en el receptor derecho, con receptáculo flotante y salida de cable lateral.
- **Trabas en los extremos.** Cada extremo del módulo tiene un brazo en voladizo con diente y un pulsador estriado al frente.
  - **Para retirar:** pulgares en los dos pulsadores, presionarlos hacia adentro, dedos en las manijas inferiores de cada extremo y tirar.
  - **Para instalar:** empujar hasta los dos clics. El riel guía el módulo y el conector se acopla solo.
  - **En el poste no se toca ningún tornillo:** los tornillos de la unión solo se quitan en el taller.

| Extremo izquierdo: traba y riel | Extremo derecho: conector |
| --- | --- |
| ![](img/03_extremo_izquierdo.png) | ![](img/04_extremo_derecho_conector.png) |

![Vista explosionada con el nombre de cada pieza](img/08_explosionada_piezas.png)

## Antirretorno: dos ventiladores en serie

**Qué es.** En cada posición van dos ventiladores iguales, uno detrás del otro, con un empaque de 2 mm entre ellos. Los dos empujan hacia las aletas. Es el mismo principio del contrarrotante, pero con ventiladores estándar, cada uno con su cable y su tacómetro.

**Por qué evita el retorno.** Si un ventilador se detiene, el otro sigue empujando aire hacia el pleno, así que esa posición no queda como un hueco abierto:

| Ventilador | Presión máxima del que queda, a la velocidad normal del par | A velocidad máxima | Presión del pleno |
| --- | --- | --- | --- |
| 9WPA0612P4G001 | 68 Pa | 268 Pa | 30–50 Pa |
| PFC0612DE-F00 | 65 Pa | 398 Pa | 30–50 Pa |
| QFR0812UHEVN9 | 47 Pa | 249 Pa | 30–50 Pa |

- **Con los de 60 mm**, el ventilador que queda supera la presión del pleno aun antes de que el controlador reaccione.
- **Con el QFR a 50 Pa** queda justo por debajo, así que depende del refuerzo del controlador durante los segundos que tarda en detectar la falla.
- **Detección y refuerzo:** cada ventilador tiene su tacómetro, así que el controlador sabe cuál se detuvo, sube la velocidad y genera la alarma, como pide el brief. Como el PWM es compartido, también acelera al compañero del que falló.
- **El ventilador detenido no gira al revés.** En paralelo, el aire de los demás puede hacer girar al revés un ventilador detenido, y Sanyo Denki advierte que así puede no volver a arrancar. En serie, el ventilador sano hace pasar aire hacia adelante por el detenido: si gira, gira en su sentido normal.

**Por qué es lo más seguro contra atascos y bueno para el flujo.**

- **Nada que se atasque:** no hay aletas, persianas ni otras piezas móviles en el aire, así que nada se pega, vibra, se rompe o se llena del polvo del poste.
- **Sin pérdida adicional:** no hay que vencer una persiana para abrir paso, y el empaque del medio deja el paso completo del ventilador.
- **Más presión disponible:** en serie, las presiones de los dos ventiladores se suman. La suma es algo menor que el doble, porque el de atrás recibe el aire girando. Eso da margen si las aletas se ensucian.
- **Ruta de aire limpia:** el aire va del par de ventiladores al pleno por una salida redonda del tamaño del rotor, y luego por una transición de unos 30 grados hasta la boca de las aletas. Los empaques sellan cada ventilador, así que no hay fugas alrededor.

**Cuánto aire se devuelve sin antirretorno.** Modelando el ventilador detenido como un orificio, con 30–50 Pa en el pleno y la densidad del aire de Bogotá:

| Ventilador | Retorno por un ventilador detenido | Flujo de un ventilador sano |
| --- | --- | --- |
| 60 mm | 15–40 CFM | 17 CFM |
| 80 mm | 27–70 CFM | 21 CFM |

El retorno es del orden del flujo de un ventilador sano o más, así que el antirretorno sí hace falta.

**Consumo.** Para 85 CFM en Bogotá (17 CFM por posición con 5 posiciones, 21 CFM con 4) contra 30–50 Pa:

| Ventilador | Velocidad de cada uno | Consumo total con 2 en serie | Con 1 por posición, sin antirretorno |
| --- | --- | --- | --- |
| 9WPA0612P4G001 × 10 | 44–50 % | 9.7–14.2 W | 8.2–13.2 W |
| PFC0612DE-F00 × 10 | 36–41 % | 7.6–11.2 W | 6.6–10.6 W |
| QFR0812UHEVN9 × 8 | 37–43 % | 5.4–9.0 W | 5.5–9.7 W |

- **Cómo se estimó:** con una curva de ventilador lineal y las leyes de afinidad. A baja velocidad el consumo real es algo mayor, así que es un mínimo.
- **Supuesto del par:** cada ventilador aporta la mitad de la presión. El de atrás recibe el aire girando y aporta algo menos, así que el par girará un poco más rápido de lo estimado. Hay que medirlo en el prototipo.
- **El par gasta casi lo mismo que un ventilador solo:** cada uno gira más lento, y el consumo baja con el cubo de la velocidad.
- **Velocidades:** quedan cerca del 40–60 % de operación normal que pide el brief.
- **Presupuesto:** a 50 Pa, los tres pasan de los 6 W de ventiladores del reporte térmico, y solo el QFR entra a 30 Pa. Es por el ventilador, no por el par: con uno solo por posición también se pasan.

**Alternativas:**

- **Persianas de gravedad (lamas):** permiten un solo ventilador por posición, y son más baratas. Pero no encontré persianas comerciales para ventiladores DC de 60 u 80 mm (las comerciales empiezan en ductos de 100 mm), así que habría que fabricarlas. Además, tienen piezas móviles que se pueden pegar con polvo o humedad, frenan el flujo, y una lama pegada cerrada es una falla oculta. Se quitaron en una revisión anterior.
- **Ventiladores contrarrotantes (versión anterior):** usan el mismo principio en un solo marco, con un cable por posición, pero exigen cambiar de referencia. Sus STEP siguen en `step/F58HS_QR_modulo_40mm_x5`, `..._60mm_x5` y `..._80mm_x4`.
- **Sin antirretorno, solo compensación:** no cumple «sin recirculación». Sus STEP están en «Versiones con un solo ventilador por posición».

![Versión anterior: contrarrotante de 60 mm, corte por el centro del ventilador 1](img/CR_11_corte_60mm.png)

**Lo que no cubre.**

- **Los dos ventiladores de un par detenidos:** esa posición sí deja pasar aire de regreso, unas 0.7 veces lo que pasa por un ventilador detenido, porque son dos rotores quietos en serie.
- **Probabilidad:** si las 2 fallas de la regla N-2 caen al azar, 1 de cada 9 veces caen en el mismo par, o 1 de cada 7 con 8 ventiladores.
- **Detección:** el controlador lo reconoce porque los dos tacómetros de la posición marcan cero, y puede dar una alarma urgente.
- **Validación pendiente:** hay que validar este caso con el equipo térmico.

## Los tres ventiladores

| | 9WPA0612P4G001 | PFC0612DE-F00 | QFR0812UHEVN9 |
| --- | --- | --- | --- |
| Fabricante | Sanyo Denki (San Ace 60W) | Delta | Delta |
| Medidas | 60 × 60 × 25 mm | 60 × 60 × 38 mm | 80 × 80 × 38 mm |
| Tensión | 12 V | 12 V | 12 V |
| Corriente y potencia máximas | 0.93 A, 11.2 W | 1.4 A, 16.8 W | 1.15 A, 13.8 W * |
| Velocidad máxima | 12 000 rpm | 12 000 rpm | 9 000 rpm * |
| Flujo máximo | 53.7 CFM | 67.8 CFM | 105 CFM * |
| Presión máxima | 357 Pa | 530 Pa | 332.5 Pa * |
| Ruido | 56 dB(A) | 65.5 dB(A) | por confirmar |
| Control | PWM y tacómetro, 4 hilos | PWM y tacómetro, 4 hilos | PWM y tacómetro * |
| Protección | IP68 | sin grado IP | por confirmar |
| Temperatura de operación | por confirmar | −10 a 60 °C | por confirmar |
| Ventiladores en el módulo | 10 | 10 | 8 |
| Corriente total a velocidad máxima | 9.3 A | 14 A | 9.2 A |

\* Datos de la QFR0812UHE: no encontré la hoja de datos con el sufijo VN9.

- **9WPA0612P4G001:**
  - Ventajas: es la única con IP68, como los ventiladores del reporte térmico, y da el módulo más corto (103 mm).
  - Desventaja: es la que más consume.
- **PFC0612DE-F00:**
  - Ventaja: es la de más presión, útil si las aletas se ensucian.
  - Desventajas: no tiene grado IP, opera solo hasta 60 °C (el techo del brief) y es la que más corriente pide a velocidad máxima.
- **QFR0812UHEVN9:**
  - Ventajas: es la que menos consume y usa 8 ventiladores en vez de 10.
  - Desventajas: da el módulo más grande, y con un ventilador detenido queda justa a 50 Pa.
  - Hay que confirmar sus datos y su disponibilidad: la QFR0812UHE base está obsoleta.

**Recomendación:** para un equipo en poste, la 9WPA0612P4G001, por el IP68 y el tamaño, si el consumo extra cabe en la unidad de potencia.

## Cableado

![Cableado sin la tapa: los dos cables de cada posición bajan por su ranura a sus conectores en la tarjeta](img/13_cableado_60mm_9WPA0612P4G001.png)

- **Tarjeta de ventiladores en L.** Es un circuito impreso de 1.6 mm que va en un canal bajo los alojamientos, fuera del aire:
  - **Conectores de ventilador:** dos polarizados por posición, justo debajo de su alojamiento. Se marcan con el número de la tapa y la letra del ventilador (1A, 1B…).
  - **Conector blind-mate:** va soldado en una pestaña que llega al extremo derecho, donde lo recibe el receptáculo flotante del receptor.
  - **Pistas en vez de arnés:** no hay cables sueltos entre ventiladores ni empalmes.
- **Cable de cada ventilador.** Sale por la esquina inferior derecha del ventilador, del lado de salida del aire. Corre por una ranura de 4 mm de ancho y 6.7 mm de alto en esa esquina del alojamiento, fuera del aire, y baja al canal junto a su conector:
  - **Dos niveles:** el cable del B va al fondo de la ranura y el del A encima, junto al costado de su ventilador, así que los cables no se cruzan.
  - **La ranura no se ensancha ni se hace más honda:** tiene el mismo ancho y el mismo fondo que con un solo cable. Así conserva al menos 1.5 mm de pared contra el paso del conector blind-mate y 2.3 mm de piso sobre la pestaña de la tarjeta.
  - **Ruta del B:** pasa por detrás del conector del A y llega al suyo, que está a la izquierda.
  - **Largo:** el recorrido dentro del módulo es de unos 24 mm para el A y 67 mm para el B con la 9WPA, y de 37 y 93 mm con la PFC y la QFR. Con holgura para enchufar, quedan cables de unos 55 y 100 mm (9WPA) o 70 y 125 mm (PFC y QFR).
- **Poka-yoke de orientación.** Cada cable solo cae en la ranura con la flecha de flujo hacia las aletas. En cualquier otra posición el cable queda pisado contra la pared, el ventilador no entra hasta el fondo y la tapa no cierra. Los conectores polarizados no se pueden enchufar al revés.
- **Nada en la unión.** Ningún cable cruza el plano entre la tapa y el cuerpo, así que la tapa no puede pellizcar un cable al cerrar. El script lo verifica.
- **La tarjeta no lleva tornillos.** La tapa la sostiene por delante, los tetones de los tornillos de abajo por encima, y la pestaña y el conector entran en sus ranuras del cuerpo.
- **Conector blind-mate.** Lleva alimentación, tierra, el PWM compartido y un tacómetro por ventilador: 13 señales con 10 ventiladores y 11 con 8.
  - **Corriente:** a velocidad máxima pasan 9.3 A (9WPA), 14 A (PFC) o 9.2 A (QFR).
  - **Vías:** con unos 5 A por vía, la alimentación y la tierra necesitan 2 vías cada una, o 3 con la PFC. Queda un conector de 2 × 8 vías con la 9WPA, de 2 × 9 con la PFC y de 2 × 7 con la QFR, por ejemplo de la serie Micro-Fit BMI.
  - Hay que confirmar la corriente por vía con la hoja del conector elegido.

| Corte por la ranura: el cable del B al fondo y el del A encima | Canal de la tarjeta, cortado bajo el piso de los alojamientos |
| --- | --- |
| ![](img/05_corte_ranura_cable.png) | ![](img/14_canal_tarjeta_60mm_9WPA0612P4G001.png) |

## Montaje de los ventiladores (en taller)

1. Meter la tarjeta en su canal por el frente del cuerpo: la pestaña entra en su ranura y el conector blind-mate queda en su canal del extremo derecho.
2. Poner un empaque contra la mampara, en el fondo de cada alojamiento.
3. Meter el ventilador B, con la flecha de flujo hacia las aletas y el cable al fondo de la ranura.
4. Enchufar el cable del B en su conector, el de la izquierda, pasándolo por detrás del conector del A.
5. Poner el segundo empaque contra el ventilador B.
6. Meter el ventilador A, con la flecha hacia las aletas y el cable en la ranura, encima del cable del B.
7. Enchufar el cable del A en su conector, el de la derecha. Sin la tapa, el canal queda abierto al frente y se enchufa con los dedos.
8. Poner la tapa y apretar los tornillos desde el frente con un destornillador Torx T10. Todos son iguales.

**Para cambiar un ventilador** de un módulo que se retiró del poste:

1. Quitar los tornillos y la tapa.
2. Desenchufar y cambiar el ventilador. Para cambiar el B, primero hay que sacar el A.
3. Volver a cerrar.

La tarjeta, los empaques y las demás posiciones no se mueven.

![Montaje: tarjeta en su canal, ventiladores B y A entrando por el frente con su empaque, y tapa](img/07_montaje_ventiladores.png)

### Unión de las dos piezas

| Ventilador | Tornillos | Largo | Rosca en el cuerpo |
| --- | --- | --- | --- |
| 9WPA0612P4G001 | 8 | 12 mm | 9 mm |
| PFC0612DE-F00 | 8 | 12 mm | 9 mm |
| QFR0812UHEVN9 | 7 | 12 mm | 9 mm |

- **Tornillo:** autorroscante para termoplástico con rosca de 30°, d = 3 mm, cabeza cilíndrica Torx T10 (tipo EJOT PT® K30 o Delta PT® 30, o equivalente). Rosca directo en un agujero piloto de 2.5 mm: no lleva tuercas ni insertos.
- **Distribución:** van dos en cada extremo, arriba y abajo, y uno entre cada par de posiciones, alternando arriba y abajo. Los de abajo entran en tetones que pasan sobre la tarjeta, salvo el del extremo derecho, que va más arriba para dejar pasar la pestaña de la tarjeta.
- **Material alrededor:** el script verifica que cada tornillo tenga material alrededor de la rosca en todo su largo.
- **Torque y reapriete:** hay que validar el apriete en el material del piloto. El tornillo PT aguanta varios desarmes si se vuelve a meter en la misma rosca. Si se esperan muchos cambios de ventilador en taller, se pueden poner insertos de latón M3 de inserción en caliente en los mismos agujeros, con tornillos M3 normales.

![Unión en el extremo izquierdo: tornillo arriba en la pared y abajo en un tetón sobre la tarjeta](img/12_union_tornillo_60mm_9WPA0612P4G001.png)

![Corte por el centro de la posición 1: los dos ventiladores, sus empaques, la salida redonda y la transición](img/11_corte_60mm_9WPA0612P4G001.png)
![Planta a media altura: los 5 pares y el pleno unificado](img/06_planta_pleno_unificado.png)

## Medidas de cada versión

| Ventilador | Posiciones | Alto del módulo | Fondo del módulo (sin manijas) | Transición | Unión |
| --- | --- | --- | --- | --- | --- |
| 9WPA0612P4G001 | 5 × 2 | 79 mm | 103 mm | 34 mm | 8 tornillos PT 3 × 12 |
| PFC0612DE-F00 | 5 × 2 | 79 mm | 129 mm | 34 mm | 8 tornillos PT 3 × 12 |
| QFR0812UHEVN9 | 4 × 2 | 99 mm | 147 mm | 52 mm | 7 tornillos PT 3 × 12 |

- **Fondo:** el par de 9WPA da un módulo 24 mm más corto que el contrarrotante de 60 mm (127 mm). El par de PFC queda casi igual (129 mm), y el de QFR también, frente al contrarrotante de 80 mm (149 mm). Hay que confirmar que el fondo cabe en el gabinete frente a las aletas.
- **80 mm va con 4 posiciones:** 5 de 80 mm caben en 430 mm, pero con paredes de 5 mm entre ellas y sin espacio para el número de cada posición.
- **La transición crece con el ventilador** para que sus paredes no pasen de unos 30 grados.
- **El módulo sobresale** bajo la lámina de aluminio y sobre la tapa de las aletas: unos 25 mm con los de 60 mm y 35 mm con el de 80 mm, por arriba y por abajo. Hay que confirmarlo contra el gabinete.

| 9WPA0612P4G001 | PFC0612DE-F00 | QFR0812UHEVN9 |
| --- | --- | --- |
| ![](img/10_ensamble_60mm_9WPA0612P4G001.png) | ![](img/10_ensamble_60mm_PFC0612DE-F00.png) | ![](img/10_ensamble_80mm_QFR0812UHEVN9.png) |
| ![](img/11_corte_60mm_9WPA0612P4G001.png) | ![](img/11_corte_60mm_PFC0612DE-F00.png) | ![](img/11_corte_80mm_QFR0812UHEVN9.png) |
| ![](img/13_cableado_60mm_9WPA0612P4G001.png) | ![](img/13_cableado_60mm_PFC0612DE-F00.png) | ![](img/13_cableado_80mm_QFR0812UHEVN9.png) |

## Versiones con un solo ventilador por posición (sin antirretorno)

| Ventilador | STEP | Ventiladores | Módulo: alto × fondo |
| --- | --- | --- | --- |
| 9WPA0612P4G001, 60 × 60 × 25 mm | `step/F58HS_QR_60mm_9WPA0612P4G001_sin_antirretorno.step` | 5 | 79 × 76 mm |
| PFC0612DE-F00, 60 × 60 × 38 mm | `step/F58HS_QR_60mm_PFC0612DE-F00_sin_antirretorno.step` | 5 | 79 × 89 mm |
| QFR0812UHEVN9, 80 × 80 × 38 mm | `step/F58HS_QR_80mm_QFR0812UHEVN9_sin_antirretorno.step` | 4 | 99 × 107 mm |

- **Qué cambia:** cada posición lleva un ventilador, un empaque contra la mampara, un cable y un conector en la tarjeta. La tapa, la unión, los receptores y las trabas son los mismos. El módulo queda 27 mm más corto con la 9WPA y 40 mm más corto con la PFC y la QFR.
- **Ventajas:**
  - La mitad de ventiladores, cables y conectores.
  - Módulo más corto y liviano.
  - Consumo parecido al del par: 8.2–13.2 W (9WPA), 6.6–10.6 W (PFC) y 5.5–9.7 W (QFR), con los ventiladores al 53–62 %, 43–50 % y 46–56 %.
- **Lo que se pierde:**
  - **Retorno:** si un ventilador se detiene, se estima que por su hueco se devuelven 15–40 CFM con los de 60 mm y 27–70 CFM con el de 80 mm (ver «Antirretorno»). Es del orden del flujo de un ventilador sano o más, así que no cumple «sin recirculación» del brief.
  - **Giro al revés:** el aire de los demás puede hacer girar al revés el ventilador detenido, y Sanyo Denki advierte que así puede no volver a arrancar.
  - **Más compensación:** el controlador tiene que subir más la velocidad de los demás, para reponer el flujo del ventilador detenido y el que se devuelve por su hueco. Con las 2 fallas de la regla N-2 son dos huecos.
- **Cableado:** un cable por posición, por una ranura de 4 × 4 mm. El recorrido es de unos 21 mm con la 9WPA y 34 mm con la PFC y la QFR; con holgura, los cables quedan de unos 50 y 65 mm.
- **Conector blind-mate:** el STEP lleva el mismo bloque de referencia que con los pares, pero el conector puede ser más chico:
  - **Señales:** alimentación, tierra, el PWM compartido y un tacómetro por ventilador: 8 señales con 5 ventiladores y 7 con 4.
  - **Corriente:** a velocidad máxima pasan 4.7 A (9WPA), 7 A (PFC) o 4.6 A (QFR).
  - **Vías:** con unos 5 A por vía, la alimentación y la tierra necesitan 2 vías cada una, así que alcanza un conector de 2 × 5 vías.

- **Piezas en STL:** cada versión tiene un ZIP con sus piezas, nombradas con su cantidad (ver «Piezas en STL»).

![Vista explosionada con 9WPA0612P4G001 sin antirretorno: cada pieza con su nombre y su cantidad, como en los STL](img/08_explosionada_piezas_60mm_9WPA0612P4G001_sin_antirretorno.png)

| 9WPA0612P4G001, sin antirretorno | PFC0612DE-F00, sin antirretorno | QFR0812UHEVN9, sin antirretorno |
| --- | --- | --- |
| ![](img/10_ensamble_60mm_9WPA0612P4G001_sin_antirretorno.png) | ![](img/10_ensamble_60mm_PFC0612DE-F00_sin_antirretorno.png) | ![](img/10_ensamble_80mm_QFR0812UHEVN9_sin_antirretorno.png) |
| ![](img/11_corte_60mm_9WPA0612P4G001_sin_antirretorno.png) | ![](img/11_corte_60mm_PFC0612DE-F00_sin_antirretorno.png) | ![](img/11_corte_80mm_QFR0812UHEVN9_sin_antirretorno.png) |
| ![](img/13_cableado_60mm_9WPA0612P4G001_sin_antirretorno.png) | ![](img/13_cableado_60mm_PFC0612DE-F00_sin_antirretorno.png) | ![](img/13_cableado_80mm_QFR0812UHEVN9_sin_antirretorno.png) |

## Archivos

Cada versión tiene un STEP del ensamble completo y una carpeta con sus piezas, con el mismo nombre:

| Archivo | Contenido |
| --- | --- |
| `step/F58HS_QR_60mm_9WPA0612P4G001.step` | Disipador de referencia, receptores y módulo instalado, con 9WPA0612P4G001 |
| `step/F58HS_QR_60mm_PFC0612DE-F00.step` | Lo mismo, con PFC0612DE-F00 |
| `step/F58HS_QR_80mm_QFR0812UHEVN9.step` | Lo mismo, con QFR0812UHEVN9 |
| `step/F58HS_QR_60mm_9WPA0612P4G001_sin_antirretorno.step` | Un 9WPA0612P4G001 por posición, sin antirretorno |
| `step/F58HS_QR_60mm_PFC0612DE-F00_sin_antirretorno.step` | Un PFC0612DE-F00 por posición, sin antirretorno |
| `step/F58HS_QR_80mm_QFR0812UHEVN9_sin_antirretorno.step` | Un QFR0812UHEVN9 por posición, sin antirretorno |

Cada carpeta (por ejemplo `step/F58HS_QR_60mm_9WPA0612P4G001/`) tiene:

| Archivo | Contenido |
| --- | --- |
| `01a_tapa_frontal.step` | Tapa frontal: rejillas, números y manijas |
| `01b_cuerpo.step` | Cuerpo: alojamientos, mampara, pleno, rieles, trabas, ranuras de cables y canal de la tarjeta |
| `02_empaque_ventilador.step` | Empaque antivibración comercial: dos por posición con el par, uno sin antirretorno |
| `03_empaque_salida.step` | Empaque de la cara de salida |
| `04_receptor_izquierdo.step` / `05_receptor_derecho.step` | Receptores fijos al disipador |
| `06_tarjeta_ventiladores_ref.step` | Tarjeta de ventiladores con sus conectores y el conector blind-mate, como referencia para diseñar el circuito impreso |
| `10_modulo_completo_repuesto.step` | Módulo de repuesto completo: tapa, cuerpo, ventiladores, empaques, tarjeta, cables, tornillos y conector |

En los ensambles, cada ventilador lleva su posición y su letra en el nombre, por ejemplo `ventilador_9WPA0612P4G001_1A_ref`. Sin antirretorno lleva solo la posición, por ejemplo `ventilador_9WPA0612P4G001_1_ref`. El ventilador, los conectores y el disipador son referencias simplificadas.

### Piezas en STL

Cada versión sin antirretorno tiene un ZIP con sus piezas en STL:

| Archivo | Piezas |
| --- | --- |
| `stl/F58HS_QR_60mm_9WPA0612P4G001_sin_antirretorno_stl.zip` | 14 distintas, 41 en total |
| `stl/F58HS_QR_60mm_PFC0612DE-F00_sin_antirretorno_stl.zip` | 14 distintas, 41 en total |
| `stl/F58HS_QR_80mm_QFR0812UHEVN9_sin_antirretorno_stl.zip` | 14 distintas, 35 en total |

- **Nombres:** cada pieza distinta va una sola vez, con su nombre y la cantidad entre paréntesis, por ejemplo `02_empaque_ventilador (5).stl` o `tornillo_PT_3x12 (8).stl`. Las piezas numeradas son las de la carpeta de cada STEP.
- **Coordenadas:** en milímetros y en las del ensamble, así que al abrirlas juntas cada pieza queda en su lugar. Las que se repiten están en la posición 1.
- **Malla:** cerrada, con una desviación máxima de 0.02 mm. El volumen de cada STL coincide con el del STEP, con 0.11 % de diferencia o menos.
- **No incluye** el disipador de referencia, que es parte del switch.
- **Para imprimir el piloto** sirven la tapa, el cuerpo y los receptores. La tapa y el cuerpo miden 430 y 454 mm de ancho (ver «Fabricación» en «Supuestos y puntos abiertos»). Los ventiladores, la tarjeta, los conectores, los cables y los tornillos son referencias simplificadas de piezas comerciales.

## Regenerar

```bash
python3 cad/generar_quick_release.py 9WPA0612P4G001
```

```bash
python3 cad/generar_quick_release.py PFC0612DE-F00
```

```bash
python3 cad/generar_quick_release.py QFR0812UHEVN9
```

Para la versión con un solo ventilador por posición y sin antirretorno, se agrega `sin_antirretorno` después de la referencia:

```bash
python3 cad/generar_quick_release.py 9WPA0612P4G001 sin_antirretorno
```

Para los ZIP con las piezas en STL, después de generar el STEP (acepta varios STEP a la vez):

```bash
python3 cad/exportar_stl.py cad/step/F58HS_QR_60mm_9WPA0612P4G001_sin_antirretorno.step
```

Sin argumentos genera la versión con 9WPA0612P4G001 en pares. Con un tamaño y una cantidad, genera la versión con contrarrotantes, por ejemplo `60 5`. Con un tercer argumento usa un ventilador estándar de ese fondo, sin antirretorno, por ejemplo `60 5 25`.

El script hace estas revisiones:

- **Interferencias** entre la carcasa, los receptores, el disipador, los ventiladores, los empaques, la tarjeta y los conectores.
- **Montaje:** los ventiladores de cada posición y la tarjeta entran por el frente sin tocar nada.
- **Pares:** los dos ventiladores y los dos cables de cada posición no se tocan.
- **Cables:** ninguno choca con el cuerpo, la tarjeta, los ventiladores, los empaques, la zona de aire del alojamiento, el plano de la unión ni los tornillos.
- **Tornillos y sólidos:** cada tornillo rosca en material y cada pieza es un solo sólido.

Ningún caso interfiere. Con los pares hay 173 revisiones con cada ventilador de 60 mm y 142 con el de 80 mm; sin antirretorno hay 83 y 70.

Aparte, se midió la distancia mínima de cada cable a todas las piezas, sin operaciones booleanas:

| Entre | Distancia mínima |
| --- | --- |
| Cable del B y la tarjeta (pasa encima) | 0.3 mm |
| Cable del A y la zona de aire de su ventilador | 0.4 mm |
| Los dos cables de una posición | 0.5 mm |
| Cable del A y su ventilador | 0.9 mm |
| Cables y cuerpo | 0.9 mm |
| Cables y tornillos | 4 mm |

Sin antirretorno, cada cable queda al menos a 0.9 mm del cuerpo, 1.0 mm de la zona de aire, 1.2 mm de la tarjeta, 1.7 mm de su ventilador y 6 mm de los tornillos. El conector del cable queda a 0.6 mm del cuerpo.

## Supuestos y puntos abiertos

- **Ventiladores:** hay que cotizarlos. Con los pares son 10 (u 8) por módulo; sin antirretorno, 5 (o 4). Hay que confirmar el peso del módulo y que su fondo cabe en el gabinete. La decisión de tamaño y cantidad es el 18 de diciembre.
- **QFR0812UHEVN9:** no encontré la hoja de datos del sufijo VN9. Hay que confirmar con Delta sus datos, su grado IP y su disponibilidad.
- **Grado IP y temperatura:** solo la 9WPA0612P4G001 es IP68, como los ventiladores del reporte térmico. La PFC0612DE-F00 no tiene grado IP y opera solo hasta 60 °C.
- **12 V o 48 V:** los tres son de 12 V. Si la unidad de potencia es de 48 V, la tarjeta necesita un convertidor a 12 V.
- **Consumo:** a 50 Pa los tres pasan del presupuesto de 6 W. Hay que revisarlo con el equipo térmico y con la unidad de potencia.
- **Salida y largo del cable:** el modelo supone que el cable sale por la esquina inferior derecha, del lado de salida del aire. Hay que confirmarlo con el ventilador elegido y ajustar la ranura. También hay que pedir el cable corto con su conector, o cortarlo y crimparlo en el taller.
- **PWM en 0 % o abierto:** hay que confirmar qué hace cada ventilador en esos dos casos, para que una falla del control no los detenga todos.
- **Corriente del blind-mate:** se debe elegir el conector con la corriente a velocidad máxima de la tabla, no con la de operación normal.
- **Compresión de los empaques:** el modelo muestra los empaques sin comprimir. En el piloto hay que ajustar el fondo del alojamiento para que la tapa los comprima un 20–30 %.
- **Vibración:** dos ventiladores iguales a velocidades parecidas pueden producir batimiento. El empaque del medio lo aísla, pero hay que medir ruido y vibración en el piloto. Si la tapa suena, se puede poner un tercer empaque igual por delante, con 2 mm más de fondo.
- **Paredes de 9 mm arriba y abajo del cuerpo:** para inyección hay que vaciarlas y dejar paredes de 2.5 mm. Para el piloto impreso se pueden dejar con relleno parcial.
- **Fabricación:** la tapa mide 430 mm y el cuerpo 454 mm con los rieles, así que para el piloto hay que imprimirlos en 2 o 3 tramos o usar una impresora grande. En serie se pueden inyectar.
- **Ancho total de 454 mm.** Los receptores sobresalen 12 mm por cada lado del disipador de 430 mm. Hay que confirmar que hay ese espacio en el gabinete; si no, se pueden meter dentro de los 430 mm, sacrificando los canales de aletas de los extremos.
- **Se pierde todo el flujo durante el cambio.** Según el reporte térmico Rev A, con todos los ventiladores detenidos el SFP más caliente tarda 19 minutos en hacer la mitad de su subida y se estabiliza dentro del límite absoluto. Un cambio de 2 minutos no debería comprometerlo, pero hay que confirmarlo con el equipo térmico.
- **El cambio es a dos manos,** una en cada extremo. El brief pedía ojalá una mano, pero un módulo de 430 mm no se puede manejar con una sola.
- **Espacio en altura y fibras:** se mantienen los supuestos del concepto A. El módulo entra de frente por el lado de los SFP.
- **Validar en prototipo:**
  - Flujo y presión con el par elegido, y cuánto aporta el ventilador de atrás.
  - Ruido, vibración y sello de los empaques.
  - Retorno con un ventilador detenido y con los dos de un par detenidos.
  - Que un ventilador detenido vuelva a arrancar con su compañero girando.
  - Si se elige la versión sin antirretorno: el retorno con uno y con dos ventiladores detenidos, y que el detenido vuelva a arrancar con los demás girando.

## Fuentes de los datos

- 9WPA0612P4G001: [RS Components](https://uk.rs-online.com/web/p/axial-fans/2176663), [element14](https://nz.element14.com/sanyo-denki/9wpa0612p4g001/axial-fan-53-7cfm-56dba-11-16w/dp/3604402), [DigiKey](https://www.digikey.com/en/products/detail/sanyo-denki-america-inc/9WPA0612P4G001/13170614)
- PFC0612DE-F00: [DigiKey](https://www.digikey.com/en/products/detail/delta-electronics/PFC0612DE-F00/1850531), [zenode](https://zenode.ai/parts/wv4dzc4kta), [Octopart](https://octopart.com/pfc0612de-f00-delta-8248480)
- QFR0812UHEVN9 (datos de la serie QFR 80 × 80 × 38 mm): [DigiKey](https://www.digikey.com/en/products/detail/delta-electronics/QFR0812UHEVN9/28772302), [hoja de datos QFR 80 × 80 × 38 mm (Mouser)](https://www.mouser.com/datasheet/2/632/QFR80x80x38mm-515848.pdf), [QFR0812UHE (DigiKey)](https://www.digikey.ch/en/products/detail/delta-electronics/QFR0812UHE/5799839)
- Giro al revés de un ventilador detenido: [Sanyo Denki, Reverse Rotation Prevention](https://www.sanyodenki.com/global/america/document/SanyoDenki-ReverseRotationPreventiontutorial.pdf)
- Persianas comerciales desde 100 mm: [Maico AVM 10](https://www.maico-ventilatoren.com/en/products/p/avm-g5998/avm-10-p7185), [AC Infinity 4"](https://acinfinity.com/wall-mount-duct-shutter-4-white-steel/)
