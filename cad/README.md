# F58-HS: quick release del módulo de ventiladores (concepto B)

Revisión del 10 de diciembre de 2026, tras la revisión del concepto A con el equipo:

1. La salida de aire hacia las aletas es **un solo pleno de 430 mm**, sin divisiones por ventilador.
2. Son **5 ventiladores de 40 mm** (paso de 86 mm).
3. El quick release es del **módulo completo**: carcasa, 5 ventiladores, persianas y pleno salen como una sola pieza de repuesto.
4. El módulo se sujeta y se libera **desde los extremos laterales**, para que el técnico tenga acceso con el equipo instalado en el poste.

El concepto A (un módulo por ventilador) sigue en el historial de git, en el commit `fbbbf9c`.

![Ensamble](img/01_ensamble.png)
![Módulo afuera](img/02_modulo_afuera.png)

## Cómo funciona

- **Carcasa del módulo (`01_carcasa_modulo`).** Es una sola pieza de 430 mm que contiene:
  - **5 alojamientos de ventilador** con rejilla de dedos y 4 pasadores de goma antivibración por ventilador.
  - **Número 1 a 5 y orificio para LED** junto a cada ventilador.
  - **Pleno unificado** que pasa de la altura del ventilador a la boca de 430 × 24 mm del túnel.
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

![Corte por el centro del ventilador 1](img/05_corte.png)
![Planta a media altura: pleno unificado](img/06_planta_pleno_unificado.png)

## Archivos

`step/F58HS_QR_modulo_40mm_x5/`

| Archivo | Contenido |
| --- | --- |
| `00_ensamble_completo.step` | Disipador de referencia, receptores y módulo instalado |
| `01_carcasa_modulo.step` | Carcasa del módulo con trabas, rieles, rejillas y pleno |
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

El script revisa que no haya interferencias entre la carcasa, los receptores, el disipador, los ventiladores, las lamas y el conector. Con 5 × 40 mm revisa 29 pares y ninguno interfiere.

## Supuestos y puntos abiertos

- **Ancho total de 454 mm.** Los receptores sobresalen 12 mm por cada lado del disipador de 430 mm. Hay que confirmar que hay ese espacio en el gabinete; si no, se pueden meter dentro de los 430 mm, sacrificando los canales de aletas de los extremos.
- **Se pierde todo el flujo durante el cambio.** Según el reporte térmico Rev A, con todos los ventiladores detenidos el SFP más caliente tarda 19 minutos en hacer la mitad de su subida y se estabiliza dentro del límite absoluto, así que un cambio de 2 minutos no debería comprometerlo. Hay que confirmarlo con el equipo térmico.
- **El cambio es a dos manos,** una en cada extremo. El brief pedía ojalá una mano, pero un módulo de 430 mm no se puede manejar con una sola.
- **Conector único** para los 5 ventiladores: PWM y alimentación compartidos y 5 tacómetros, con unas 8 vías (por ejemplo Micro-Fit BMI de 2 × 4 o 2 × 5). Falta definir 12 V o 48 V y el cableado interno.
- **Fabricación:** la carcasa mide 430 mm, así que para el piloto hay que imprimirla en 2 o 3 tramos unidos, o usar una impresora grande. En serie se puede inyectar o hacer en lámina con las trabas como piezas aparte.
- **La carcasa es maciza entre ventiladores.** Para producción conviene vaciarla y dejar paredes de 2.5 mm.
- **Espacio en altura y fibras:** se mantienen los supuestos del concepto A. El módulo sobresale unos 11 mm bajo la lámina y unos 12 mm sobre la tapa, y entra de frente por el lado de los SFP.
