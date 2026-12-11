# F58-HS: quick release del módulo de ventiladores (concepto B)

Revisión del 10 de diciembre de 2026, tras la revisión del concepto A con el equipo:

1. La salida de aire hacia las aletas es **un solo pleno de 430 mm**, sin divisiones por ventilador.
2. Son **5 ventiladores de 40 mm** (paso de 86 mm).
3. El quick release es del **módulo completo**: carcasa, 5 ventiladores y pleno salen como una sola pieza de repuesto.
4. El módulo se sujeta y se libera **desde los extremos laterales**, para que el técnico tenga acceso con el equipo instalado en el poste.

El concepto A (un módulo por ventilador) sigue en el historial de git, en el commit `fbbbf9c`. Su vista explosionada está en `img/09_explosionada_concepto_A.png`.

![Ensamble](img/01_ensamble.png)
![Módulo afuera](img/02_modulo_afuera.png)

## Cómo funciona

- **Carcasa del módulo, en dos piezas** unidas con tornillos autorroscantes para plástico, sin tuercas (ver «Unión de las dos piezas»):
  - **Marco frontal (`01a_marco_frontal`):** placa con rejillas de dedos, número y orificio para LED por ventilador, manijas y tramo delantero de los rieles. Los alojamientos de ventilador están abiertos por detrás. Los tornillos entran por el frente y la cabeza queda en un avellanado.
  - **Cuerpo trasero (`01b_cuerpo_trasero`):** pared trasera con una abertura libre por ventilador, pleno unificado hasta la boca de 430 × 24 mm, trabas con pulsadores, tramo trasero de los rieles, agujeros piloto para los tornillos, 2 pines de centrado y un rebaje de 0.2 mm donde se aloja la lámina antirretorno.
- **Lámina antirretorno (`02_lamina_antirretorno`).** Evita que, si un ventilador se detiene, el aire de los demás se devuelva por su abertura en vez de ir a las aletas. Es una sola lámina de PET (poliéster tipo Mylar®) de 0.19 mm, troquelada, con una aleta por ventilador cortada en U y con la bisagra arriba. Queda atrapada entre el marco frontal y el cuerpo trasero, sin piezas adicionales:
  - **Ventilador funcionando:** el aire empuja la aleta y la abre hacia el pleno. Se verificó que cada aleta puede abrir 60° sin tocar el cuerpo trasero.
  - **Ventilador detenido:** la presión del pleno empuja la aleta contra la cara trasera del ventilador y cierra el paso.
  - **Por qué una lámina y no una persiana comprada:** no encontré persianas antirretorno de catálogo para ventiladores DC de 40 o 60 mm; las comerciales empiezan en 80–100 mm y son para ductos. La aleta de película de poliéster es la solución usual en servidores con ventiladores redundantes. La materia prima es estándar (rollo de PET de 0.19 mm) y cualquier proveedor de troquelado la corta desde el STEP o un DXF.
- **Empaque de salida (`03_empaque_salida`).** Es una espuma EPDM de 1 mm en la cara de salida, comprimida contra el frente de la lámina, las aletas y la tapa.
- **Receptores laterales (`04_receptor_izquierdo`, `05_receptor_derecho`).** Son dos piezas fijas que abrazan los extremos del disipador, con pestañas M3 bajo la lámina y sobre la tapa. Cada una tiene:
  - **Ranura de riel** a distinta altura en cada lado, para que el módulo no entre al revés.
  - **Canal y ventana para la traba:** el diente se ve por la ventana cuando el módulo queda trabado.
  - **Conector blind-mate**, solo en el receptor derecho, con receptáculo flotante y salida de cable lateral.
- **Trabas en los extremos.** Cada extremo del módulo tiene un brazo en voladizo con diente y un pulsador estriado al frente.
  - **Para retirar:** pulgares en los dos pulsadores, presionarlos hacia adentro, dedos en las manijas inferiores de cada extremo y tirar.
  - **Para instalar:** empujar hasta los dos clics. El riel guía el módulo y el conector se acopla solo.

| Extremo izquierdo: traba y riel | Extremo derecho: conector |
| --- | --- |
| ![](img/03_extremo_izquierdo.png) | ![](img/04_extremo_derecho_conector.png) |

![Vista explosionada con el nombre de cada pieza](img/08_explosionada_piezas.png)

### Montaje de los ventiladores (en taller)

1. Poner cada ventilador en su alojamiento del marco frontal, entrando por detrás, con la flecha de flujo hacia las aletas.
2. Fijarlo con los 4 pasadores de goma desde el frente, a través de la placa.
3. Conectar los cables al arnés interno que va al conector del extremo derecho.
4. Poner la lámina antirretorno sobre los 2 pines de centrado del cuerpo trasero, con las bisagras de las aletas arriba.
5. Cerrar con el marco frontal: los pines entran en sus agujeros y alinean las dos piezas y la lámina.
6. Apretar los tornillos desde el frente con un destornillador Torx T10. Todos son iguales.

### Unión de las dos piezas

| Tamaño | Tornillos | Largo | Rosca en el cuerpo trasero |
| --- | --- | --- | --- |
| 40 mm × 5 | 8 | 30 mm | 9.5 mm |
| 60 mm × 5 | 8 | 35 mm | 9.5 mm |
| 80 mm × 4 | 7 | 35 mm | 9.5 mm |

- **Tornillo:** autorroscante para termoplástico con rosca de 30°, d = 3 mm, cabeza cilíndrica Torx T10 (tipo EJOT PT® K30 o Delta PT® 30, o equivalente). Rosca directo en un agujero piloto de 2.5 mm: no lleva tuercas ni insertos.
- **Distribución:** uno en cada esquina y uno entre cada par de ventiladores, alternando arriba y abajo. Antes eran 10 tornillos con 10 tuercas en 40 y 60 mm, y 8 con 8 tuercas en 80 mm.
- **Centrado:** 2 pines de Ø4 mm del cuerpo trasero alinean las piezas y la lámina antes de atornillar, así no hay que sostener nada mientras se aprieta.
- **Material alrededor:** el script verifica que cada tornillo tenga material alrededor de la rosca en todo su largo.
- **Torque y reapriete:** el apriete se debe validar en el material del piloto. El tornillo PT aguanta varios desarmes si se vuelve a meter en la misma rosca. Si se esperan muchos cambios de ventilador en taller, se pueden poner insertos de latón M3 de inserción en caliente en los mismos agujeros, con tornillos M3 normales.

Para cambiar un ventilador de un módulo que se retiró del poste, se quitan los tornillos de la unión, se cambia el ventilador y el módulo vuelve al inventario de repuestos.

![Montaje de los ventiladores: marco frontal, ventiladores y cuerpo trasero](img/07_montaje_ventiladores.png)

![Corte por el centro del ventilador 1](img/05_corte.png)
![Planta a media altura: pleno unificado](img/06_planta_pleno_unificado.png)

## Tamaños de ventilador

El mismo script genera el concepto B para 40, 60 y 80 mm. Cada tamaño tiene su carpeta en `step/`.

| Ventilador | Cantidad | Carpeta | Alto del módulo | Fondo del módulo (sin manijas) | Unión |
| --- | --- | --- | --- | --- | --- |
| 40 × 40 × 20 mm | 5 | `F58HS_QR_modulo_40mm_x5` | 59 mm | 64.5 mm | 8 tornillos PT 3 × 30 |
| 60 × 60 × 25 mm | 5 | `F58HS_QR_modulo_60mm_x5` | 79 mm | 80.5 mm | 8 tornillos PT 3 × 35 |
| 80 × 80 × 25 mm | 4 | `F58HS_QR_modulo_80mm_x4` | 99 mm | 98.5 mm | 7 tornillos PT 3 × 35 |

- **80 mm va con 4 ventiladores:** 5 de 80 mm caben en 430 mm, pero con paredes de 5 mm entre ellos y sin espacio para el número y el LED. La cantidad se cambia con el segundo argumento del script.
- **La transición crece con el ventilador** para que sus paredes no pasen de unos 30 grados: 23 mm para 40 mm, 34 mm para 60 mm y 52 mm para 80 mm.
- **El módulo sobresale más** bajo la lámina y sobre la tapa: unos 15 mm con 40 mm, 25 mm con 60 mm y 35 mm con 80 mm, por arriba y por abajo. Hay que confirmarlo contra el gabinete.

| 60 mm | 80 mm |
| --- | --- |
| ![](img/10_ensamble_60mm.png) | ![](img/10_ensamble_80mm.png) |
| ![](img/11_corte_60mm.png) | ![](img/11_corte_80mm.png) |

![Unión: tornillo arriba y pin de centrado abajo (60 mm)](img/12_union_tornillo_60mm.png)

![Lámina antirretorno vista desde el pleno, con una aleta abierta (40 mm)](img/13_aletas_antirretorno_40mm.png)

## Archivos

`step/F58HS_QR_modulo_40mm_x5/` (los de 60 y 80 mm tienen los mismos archivos)

| Archivo | Contenido |
| --- | --- |
| `00_ensamble_completo.step` | Disipador de referencia, receptores y módulo instalado |
| `01a_marco_frontal.step` | Marco frontal: rejillas, alojamientos de ventilador, manijas |
| `01b_cuerpo_trasero.step` | Cuerpo trasero: pleno, trabas, rieles y pines de centrado |
| `02_lamina_antirretorno.step` | Lámina antirretorno de PET (troquelado) |
| `03_empaque_salida.step` | Empaque de la cara de salida |
| `04_receptor_izquierdo.step` / `05_receptor_derecho.step` | Receptores fijos al disipador |
| `10_modulo_completo_repuesto.step` | Módulo de repuesto completo: carcasa, ventiladores, lámina antirretorno, empaque, pasadores, tornillos y conector |

El ventilador, el conector y el disipador son referencias simplificadas.

## Regenerar

```bash
python3 cad/generar_quick_release.py
```

Para 60 y 80 mm:

```bash
python3 cad/generar_quick_release.py 60 5
```

```bash
python3 cad/generar_quick_release.py 80 4
```

El script revisa que no haya interferencias entre la carcasa, los receptores, el disipador, los ventiladores y el conector. También verifica que cada ventilador pueda entrar por detrás del marco frontal sin tocarlo, que la lámina no choque con nada, que cada aleta abra 60° libre, que cada tornillo rosque en material y que cada pieza sea un solo sólido. Ningún caso interfiere: 48 revisiones con 40 mm, 48 con 60 mm y 42 con 80 mm.

## Supuestos y puntos abiertos

- **Lámina antirretorno por validar en prototipo.** Hay que medir que las aletas abran bien con la presión de los ventiladores elegidos, que no vibren ni hagan ruido, y cuánto aire se fuga con una aleta cerrada. El espesor puede ir de 0.125 a 0.25 mm según el resultado. El PET debe ser apto para la temperatura del aire de salida y, si da el sol, estabilizado UV.

- **Ancho total de 454 mm.** Los receptores sobresalen 12 mm por cada lado del disipador de 430 mm. Hay que confirmar que hay ese espacio en el gabinete; si no, se pueden meter dentro de los 430 mm, sacrificando los canales de aletas de los extremos.
- **Se pierde todo el flujo durante el cambio.** Según el reporte térmico Rev A, con todos los ventiladores detenidos el SFP más caliente tarda 19 minutos en hacer la mitad de su subida y se estabiliza dentro del límite absoluto, así que un cambio de 2 minutos no debería comprometerlo. Hay que confirmarlo con el equipo térmico.
- **El cambio es a dos manos,** una en cada extremo. El brief pedía ojalá una mano, pero un módulo de 430 mm no se puede manejar con una sola.
- **Conector único** para los 5 ventiladores: PWM y alimentación compartidos y 5 tacómetros, con unas 8 vías (por ejemplo Micro-Fit BMI de 2 × 4 o 2 × 5). Falta definir 12 V o 48 V y el cableado interno.
- **Fabricación:** el marco frontal y el cuerpo trasero miden 430 mm, así que para el piloto hay que imprimirlos en 2 o 3 tramos o usar una impresora grande. En serie se puede inyectar o hacer en lámina con las trabas como piezas aparte.
- **El marco frontal es macizo entre ventiladores.** Para producción conviene vaciarla y dejar paredes de 2.5 mm.
- **Espacio en altura y fibras:** se mantienen los supuestos del concepto A. Con 40 mm, el módulo sobresale unos 15 mm bajo la lámina y unos 15 mm sobre la tapa, y entra de frente por el lado de los SFP.
