# F58-HS: quick release del módulo de ventiladores (concepto B)

Revisión del 10 de diciembre de 2026, tras la revisión del concepto A con el equipo:

1. La salida de aire hacia las aletas es **un solo pleno de 430 mm**, sin divisiones por ventilador.
2. Son **5 ventiladores de 40 mm** (paso de 86 mm).
3. El quick release es del **módulo completo**: carcasa, 5 ventiladores, persianas y pleno salen como una sola pieza de repuesto.
4. El módulo se sujeta y se libera **desde los extremos laterales**, para que el técnico tenga acceso con el equipo instalado en el poste.

El concepto A (un módulo por ventilador) sigue en el historial de git, en el commit `fbbbf9c`. Su vista explosionada está en `img/09_explosionada_concepto_A.png`.

![Ensamble](img/01_ensamble.png)
![Módulo afuera](img/02_modulo_afuera.png)

## Cómo funciona

- **Carcasa del módulo, en dos piezas** unidas con 8 tornillos M3 desde el frente e insertos roscados:
  - **Marco frontal (`01a_marco_frontal`):** placa con rejillas de dedos, número 1 a 5 y orificio para LED por ventilador, manijas y tramo delantero de los rieles. Los 5 alojamientos de ventilador están abiertos por detrás.
  - **Cuerpo trasero (`01b_cuerpo_trasero`):** pared con las persianas, pleno unificado hasta la boca de 430 × 24 mm, trabas con pulsadores y tramo trasero de los rieles.
- **Persiana antirretorno por ventilador (`02_lama_persiana`, 3 lamas cada uno).** Con el pleno unificado, un ventilador detenido sería el camino por donde se devuelve el aire de los demás. Las lamas lo cierran por gravedad y contrapresión, y el aire las abre cuando el ventilador gira.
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
4. Cerrar con el cuerpo trasero y apretar los 8 tornillos M3. Conviene una junta delgada o un cordón de silicona entre las dos piezas para evitar fugas.

Para cambiar un ventilador de un módulo que se retiró del poste, se quitan los 8 tornillos, se cambia el ventilador y el módulo vuelve al inventario de repuestos.

![Montaje de los ventiladores: marco frontal, ventiladores y cuerpo trasero](img/07_montaje_ventiladores.png)

![Corte por el centro del ventilador 1](img/05_corte.png)
![Planta a media altura: pleno unificado](img/06_planta_pleno_unificado.png)

## Archivos

`step/F58HS_QR_modulo_40mm_x5/`

| Archivo | Contenido |
| --- | --- |
| `00_ensamble_completo.step` | Disipador de referencia, receptores y módulo instalado |
| `01a_marco_frontal.step` | Marco frontal: rejillas, alojamientos de ventilador, manijas |
| `01b_cuerpo_trasero.step` | Cuerpo trasero: persianas, pleno, trabas y rieles |
| `02_lama_persiana.step` | Una lama (van 15) |
| `03_empaque_salida.step` | Empaque de la cara de salida |
| `04_receptor_izquierdo.step` / `05_receptor_derecho.step` | Receptores fijos al disipador |
| `10_modulo_completo_repuesto.step` | Módulo de repuesto completo: carcasa, ventiladores, lamas, empaque, pasadores y conector |

El ventilador, el conector y el disipador son referencias simplificadas.

## Regenerar

```bash
python3 cad/generar_quick_release.py
```

Con otra cantidad de ventiladores, por ejemplo 4:

```bash
python3 cad/generar_quick_release.py 40 4
```

El script revisa que no haya interferencias entre la carcasa, los receptores, el disipador, los ventiladores, las lamas y el conector. También verifica que cada ventilador pueda entrar por detrás del marco frontal sin tocarlo. Con 5 × 40 mm revisa 35 casos y ninguno interfiere.

## Supuestos y puntos abiertos

- **Ancho total de 454 mm.** Los receptores sobresalen 12 mm por cada lado del disipador de 430 mm. Hay que confirmar que hay ese espacio en el gabinete; si no, se pueden meter dentro de los 430 mm, sacrificando los canales de aletas de los extremos.
- **Se pierde todo el flujo durante el cambio.** Según el reporte térmico Rev A, con todos los ventiladores detenidos el SFP más caliente tarda 19 minutos en hacer la mitad de su subida y se estabiliza dentro del límite absoluto, así que un cambio de 2 minutos no debería comprometerlo. Hay que confirmarlo con el equipo térmico.
- **El cambio es a dos manos,** una en cada extremo. El brief pedía ojalá una mano, pero un módulo de 430 mm no se puede manejar con una sola.
- **Conector único** para los 5 ventiladores: PWM y alimentación compartidos y 5 tacómetros, con unas 8 vías (por ejemplo Micro-Fit BMI de 2 × 4 o 2 × 5). Falta definir 12 V o 48 V y el cableado interno.
- **Fabricación:** el marco frontal y el cuerpo trasero miden 430 mm, así que para el piloto hay que imprimirlos en 2 o 3 tramos o usar una impresora grande. En serie se puede inyectar o hacer en lámina con las trabas como piezas aparte.
- **El marco frontal es macizo entre ventiladores.** Para producción conviene vaciarla y dejar paredes de 2.5 mm.
- **Espacio en altura y fibras:** se mantienen los supuestos del concepto A. El módulo sobresale unos 11 mm bajo la lámina y unos 12 mm sobre la tapa, y entra de frente por el lado de los SFP.
