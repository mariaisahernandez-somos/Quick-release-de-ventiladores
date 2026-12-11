# F58-HS: quick release del módulo de ventiladores (concepto B)

Revisión del 10 de diciembre de 2026, tras la revisión del concepto A con el equipo:

1. La salida de aire hacia las aletas es **un solo pleno de 430 mm**, sin divisiones por ventilador.
2. Son **5 ventiladores de 40 mm** (paso de 86 mm).
3. El quick release es del **módulo completo**: carcasa, 5 ventiladores y pleno salen como una sola pieza de repuesto.
4. El módulo se sujeta y se libera **desde los extremos laterales**, para que el técnico tenga acceso con el equipo instalado en el poste.

Revisión del 11 de diciembre de 2026:

- **Antirretorno con ventiladores contrarrotantes** comerciales, sin piezas móviles en el flujo. Se quita la lámina de PET (ver «Antirretorno»).
- **Carcasa en tapa frontal y cuerpo:** el pleno queda en una sola pieza, sin uniones por donde se fugue el aire.
- **Cableado en una tarjeta de ventiladores**, fuera del aire y fuera de la unión.
- **Menos piezas:** salen los 20 pasadores de goma, los 2 pines de centrado y los orificios para LED. Los tornillos bajan a 12 mm y son los mismos para todos los tamaños.

El concepto A (un módulo por ventilador) sigue en el historial de git, en el commit `fbbbf9c`. Su vista explosionada está en `img/09_explosionada_concepto_A.png`.

![Ensamble](img/01_ensamble.png)
![Módulo afuera](img/02_modulo_afuera.png)

## Cómo funciona

- **Carcasa del módulo, en dos piezas** unidas con tornillos autorroscantes para plástico, sin tuercas (ver «Unión de las dos piezas»):
  - **Tapa frontal (`01a_tapa_frontal`):** placa de 3 mm con las rejillas de dedos, el número de cada ventilador y las manijas de los extremos. Aprieta los ventiladores contra su empaque y cierra el canal de la tarjeta.
  - **Cuerpo (`01b_cuerpo`):** una sola pieza con los alojamientos de los ventiladores, la mampara con una salida redonda por ventilador, el pleno unificado hasta la boca de 430 × 24 mm, los rieles, las trabas con pulsador y el canal de la tarjeta.
- **Ventiladores contrarrotantes**, comerciales: dos rotores en serie en cada posición. Son el antirretorno (ver «Antirretorno»).
- **Empaque antivibración (`02_empaque_ventilador`).** Es una junta comercial de silicona o EPDM de 2 mm, una por ventilador, entre el ventilador y la mampara. Aísla la vibración y sella la salida de cada ventilador contra el pleno, así el aire no puede rodear el ventilador.
- **Tarjeta de ventiladores (`06_tarjeta_ventiladores_ref`).** Es un circuito impreso en L con un conector por ventilador y el conector blind-mate (ver «Cableado»).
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

## Antirretorno: ventiladores contrarrotantes

**Qué es.** Un ventilador contrarrotante (CR) tiene dos rotores en serie dentro de un mismo marco, girando en sentidos opuestos. Es un producto de catálogo, por ejemplo la serie San Ace CR de Sanyo Denki, y se usa en servidores y equipos de telecomunicaciones.

**Por qué evita el retorno.** Si un rotor se detiene, el otro sigue empujando aire hacia el pleno:

- **Margen de presión:** a velocidad máxima, un solo rotor del CR de 60 mm llega a unos 500 Pa, muy por encima de los 30–50 Pa del pleno. A la velocidad normal llega a unos 55–70 Pa: sigue por encima del pleno, pero con poco margen, y por eso importa el refuerzo del controlador.
- **Detección y refuerzo:** cada CR tiene un tacómetro por rotor, así que el controlador detecta la falla y sube la velocidad, como ya pide el brief. Como el PWM es compartido, también acelera el rotor sano de esa posición, y su presión crece con el cuadrado de la velocidad. El flujo de esa posición baja, pero no se invierte.
- **Evidencia publicada:** en una patente de Google (US 10,542,634), un ventilador CR con un rotor dañado sigue sacando aire hacia adelante, de 2 a 3 veces menos que sus vecinos sanos.

**Por qué es lo más seguro contra atascos y lo mejor para el flujo.**

- **Nada que se atasque:** no hay aletas, persianas ni otras piezas móviles en el aire, así que nada se pega, vibra, se rompe o se llena del polvo del poste.
- **Sin pérdida adicional:** no hay que vencer una persiana para abrir paso.
- **Ruta de aire limpia:** el aire va del ventilador al pleno por una salida redonda del tamaño del rotor, y luego por una transición de unos 30 grados hasta la boca de las aletas. El empaque sella cada ventilador, así que no hay fugas alrededor.

**Corrección sobre la lámina de PET de la versión anterior.** La lámina de PET de 0.19 mm que propuse no funciona bien. Calculando la aleta como un voladizo con la presión del ventilador repartida, la flecha en la punta es:

| Aleta | 15 Pa | 40 Pa | Resultado |
| --- | --- | --- | --- |
| 40 mm | 2.1 mm | 5.6 mm | Casi no abre: frena el ventilador |
| 60 mm | 10.6 mm | 28.3 mm | Abre a medias |
| 80 mm | 34 mm | más que su largo | Abre del todo pero aletea |

Además, una aleta pegada cerrada es una falla oculta: el tacómetro marca normal pero no pasa aire. Solo había verificado que la aleta tuviera espacio para abrir, no que la presión alcanzara para abrirla. Por eso se quitó.

**Cuánto aire se devuelve sin antirretorno.** Modelando el ventilador detenido como un orificio, con 30–50 Pa en el pleno y la densidad del aire de Bogotá:

| Ventilador | Retorno por un ventilador detenido | Flujo de un ventilador sano |
| --- | --- | --- |
| 40 mm | 6–16 CFM | 17 CFM |
| 60 mm | 15–40 CFM | 17 CFM |
| 80 mm | 27–70 CFM | 21 CFM |

El retorno es del orden del flujo de un ventilador sano o más, así que el antirretorno sí hace falta.

**Modelos y consumo.** Para 85 CFM en Bogotá (17 CFM por posición con 5 ventiladores, 21 CFM con 4) contra 30–50 Pa:

| Tamaño | Modelo CR de referencia | Medidas | Velocidad | Consumo total estimado |
| --- | --- | --- | --- | --- |
| 40 mm × 5 | San Ace 9CRH0412P5J001 (12 V) | 40 × 40 × 56 mm | 55–57 % | 25–28 W |
| 60 mm × 5 | San Ace 9CRA0612P0G001 (12 V) | 60 × 60 × 76 mm | 33–37 % | 5–7 W |
| 80 mm × 4 | San Ace 9CRH0812P8G001 (12 V) o 9CRH0848P8G001 (48 V) | 80 × 80 × 80 mm | 19–22 % | 3–5 W |

- **Cómo se estimó:** con una curva de ventilador lineal y las leyes de afinidad. A baja velocidad el consumo real es algo mayor, así que es un mínimo.
- **40 mm:** el único CR de 40 mm del catálogo es de muy alta presión. Gastaría unas 4 veces los 6 W de ventiladores del reporte térmico.
- **60 mm:** queda dentro del presupuesto. **Es la opción recomendada.**
- **80 mm:** está sobredimensionado. Giraría cerca de su velocidad mínima, donde un solo rotor apenas iguala la presión del pleno, así que dependería por completo del refuerzo del controlador. Además es pesado y profundo.

**Alternativas que se descartaron:**

- **Dos ventiladores estándar en serie por posición:** es el mismo principio, son más baratos y fáciles de conseguir, y cada uno tiene su cable. A cambio son 10 ventiladores, 10 cables y 10 conectores.
- **Sin antirretorno, solo compensación:** no pierde presión ni agrega piezas, pero no cumple «sin recirculación».

**Lo que no cubre.** Si un ventilador CR pierde la alimentación completa por su cable o conector, se detienen los dos rotores y esa posición sí deja pasar aire de regreso. Para reducir ese riesgo, los cables son cortos, van en ranuras y se enchufan a una tarjeta, sin arnés suelto. El caso queda cubierto por la regla N-2 y la alarma del controlador.

## Cableado

![Cableado sin la tapa: cada cable baja por su ranura a su conector en la tarjeta (40 mm)](img/13_cableado_40mm.png)

- **Tarjeta de ventiladores en L.** Es un circuito impreso de 1.6 mm que va en un canal bajo los alojamientos, fuera del aire:
  - **Conectores de ventilador:** uno polarizado por ventilador, justo debajo de su alojamiento y con el mismo número que la tapa.
  - **Conector blind-mate:** va soldado en una pestaña que llega al extremo derecho, donde lo recibe el receptáculo flotante del receptor.
  - **Pistas en vez de arnés:** no hay cables sueltos entre ventiladores ni empalmes.
- **Cable de cada ventilador.** Es corto, de unos 80 mm con 40 mm, 100 mm con 60 mm y 105 mm con 80 mm. Sale por la esquina inferior derecha del ventilador, corre por una ranura de 4 × 4 mm en esa esquina del alojamiento, fuera del aire, y baja al canal junto a su conector.
- **Poka-yoke de orientación.** La ranura solo está en la esquina inferior derecha. Con la flecha de flujo hacia las aletas, el cable cae en la ranura. En cualquier otra posición el cable queda pisado contra la pared, el ventilador no entra hasta el fondo y la tapa no cierra. Los conectores polarizados no se pueden enchufar al revés.
- **Nada en la unión.** Ningún cable cruza el plano entre la tapa y el cuerpo, así que la tapa no puede pellizcar un cable al cerrar. El script lo verifica.
- **La tarjeta no lleva tornillos.** La tapa la sostiene por delante, los tetones de los tornillos de abajo por encima, y la pestaña y el conector entran en sus ranuras del cuerpo.
- **Conector blind-mate.** Lleva alimentación, tierra, PWM compartido y los 10 tacómetros (2 por ventilador CR): 13 señales, en un conector de 14 a 16 vías (por ejemplo Micro-Fit BMI de 2 × 8). Las vías que sobran se usan para repartir la corriente de alimentación.

| Corte por la ranura del cable | Canal de la tarjeta, cortado bajo el piso de los alojamientos |
| --- | --- |
| ![](img/05_corte_ranura_cable.png) | ![](img/14_canal_tarjeta_40mm.png) |

## Montaje de los ventiladores (en taller)

1. Meter la tarjeta en su canal por el frente del cuerpo: la pestaña entra en su ranura y el conector blind-mate queda en su canal del extremo derecho.
2. Poner el empaque de cada ventilador contra la mampara, en el fondo de su alojamiento.
3. Meter cada ventilador por el frente, con la flecha de flujo hacia las aletas y el cable en la ranura de la esquina. Solo entra en esa posición.
4. Enchufar cada cable en el conector que tiene debajo. Sin la tapa, el canal queda abierto al frente y se enchufa con los dedos.
5. Poner la tapa y apretar los tornillos desde el frente con un destornillador Torx T10. Todos son iguales.

Para cambiar un ventilador de un módulo que se retiró del poste, se quitan los tornillos y la tapa, se desenchufa el ventilador, se cambia y se vuelve a cerrar. La tarjeta, los empaques y los demás ventiladores no se mueven.

![Montaje: tarjeta en su canal, ventiladores entrando por el frente y tapa](img/07_montaje_ventiladores.png)

### Unión de las dos piezas

| Tamaño | Tornillos | Largo | Rosca en el cuerpo |
| --- | --- | --- | --- |
| 40 mm × 5 | 8 | 12 mm | 9 mm |
| 60 mm × 5 | 8 | 12 mm | 9 mm |
| 80 mm × 4 | 7 | 12 mm | 9 mm |

- **Tornillo:** autorroscante para termoplástico con rosca de 30°, d = 3 mm, cabeza cilíndrica Torx T10 (tipo EJOT PT® K30 o Delta PT® 30, o equivalente). Rosca directo en un agujero piloto de 2.5 mm: no lleva tuercas ni insertos.
- **Distribución:** dos en cada extremo, arriba y abajo, y uno entre cada par de ventiladores, alternando arriba y abajo. Los de abajo entran en tetones que pasan sobre la tarjeta, salvo el del extremo derecho, que va más arriba para dejar pasar la pestaña de la tarjeta.
- **Más cortos que antes:** en la versión anterior eran de 30 y 35 mm porque atravesaban el marco frontal. Ahora la tapa tiene 3 mm, así que el tornillo es de 12 mm para los tres tamaños.
- **Material alrededor:** el script verifica que cada tornillo tenga material alrededor de la rosca en todo su largo.
- **Torque y reapriete:** el apriete se debe validar en el material del piloto. El tornillo PT aguanta varios desarmes si se vuelve a meter en la misma rosca. Si se esperan muchos cambios de ventilador en taller, se pueden poner insertos de latón M3 de inserción en caliente en los mismos agujeros, con tornillos M3 normales.

![Unión en el extremo izquierdo: tornillo arriba en la pared y abajo en un tetón sobre la tarjeta (40 mm)](img/12_union_tornillo_40mm.png)

![Corte por el centro del ventilador 1: los dos rotores, el empaque, la salida redonda y la transición (40 mm)](img/11_corte_40mm.png)
![Planta a media altura: pleno unificado](img/06_planta_pleno_unificado.png)

## Tamaños de ventilador

El mismo script genera el concepto B para 40, 60 y 80 mm. Cada tamaño tiene su carpeta en `step/`.

| Ventilador | Cantidad | Carpeta | Alto del módulo | Fondo del módulo (sin manijas) | Unión |
| --- | --- | --- | --- | --- | --- |
| CR 40 × 40 × 56 mm | 5 | `F58HS_QR_modulo_40mm_x5` | 59 mm | 96 mm | 8 tornillos PT 3 × 12 |
| CR 60 × 60 × 76 mm | 5 | `F58HS_QR_modulo_60mm_x5` | 79 mm | 127 mm | 8 tornillos PT 3 × 12 |
| CR 80 × 80 × 80 mm | 4 | `F58HS_QR_modulo_80mm_x4` | 99 mm | 149 mm | 7 tornillos PT 3 × 12 |

- **El módulo es más profundo:** los CR tienen más fondo que un ventilador estándar de 20 o 25 mm, así que el módulo crece 31.5 mm con 40 mm, 46.5 mm con 60 mm y 50.5 mm con 80 mm frente a la versión anterior.
- **80 mm va con 4 ventiladores:** 5 de 80 mm caben en 430 mm, pero con paredes de 5 mm entre ellos y sin espacio para el número de cada ventilador. La cantidad se cambia con el segundo argumento del script.
- **La transición crece con el ventilador** para que sus paredes no pasen de unos 30 grados: 23 mm para 40 mm, 34 mm para 60 mm y 52 mm para 80 mm.
- **El módulo sobresale más** bajo la lámina de aluminio y sobre la tapa de las aletas: unos 15 mm con 40 mm, 25 mm con 60 mm y 35 mm con 80 mm, por arriba y por abajo. Hay que confirmarlo contra el gabinete.

| 60 mm | 80 mm |
| --- | --- |
| ![](img/10_ensamble_60mm.png) | ![](img/10_ensamble_80mm.png) |
| ![](img/11_corte_60mm.png) | ![](img/11_corte_80mm.png) |
| ![](img/13_cableado_60mm.png) | ![](img/13_cableado_80mm.png) |

## Archivos

`step/F58HS_QR_modulo_40mm_x5/` (los de 60 y 80 mm tienen los mismos archivos)

| Archivo | Contenido |
| --- | --- |
| `00_ensamble_completo.step` | Disipador de referencia, receptores y módulo instalado |
| `01a_tapa_frontal.step` | Tapa frontal: rejillas, números y manijas |
| `01b_cuerpo.step` | Cuerpo: alojamientos, mampara, pleno, rieles, trabas y canal de la tarjeta |
| `02_empaque_ventilador.step` | Empaque antivibración de un ventilador (comercial, va uno por ventilador) |
| `03_empaque_salida.step` | Empaque de la cara de salida |
| `04_receptor_izquierdo.step` / `05_receptor_derecho.step` | Receptores fijos al disipador |
| `06_tarjeta_ventiladores_ref.step` | Tarjeta de ventiladores con sus conectores y el conector blind-mate, como referencia para diseñar el circuito impreso |
| `10_modulo_completo_repuesto.step` | Módulo de repuesto completo: tapa, cuerpo, ventiladores, empaques, tarjeta, cables, tornillos y conector |

El ventilador, los conectores y el disipador son referencias simplificadas.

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

Con un tercer argumento se usa un ventilador estándar de ese fondo, sin antirretorno. Por ejemplo, 60 × 60 × 25 mm:

```bash
python3 cad/generar_quick_release.py 60 5 25
```

El script hace estas revisiones:

- **Interferencias** entre la carcasa, los receptores, el disipador, los ventiladores, los empaques, la tarjeta y los conectores.
- **Montaje:** cada ventilador y la tarjeta entran por el frente sin tocar nada.
- **Cables:** ninguno choca con el cuerpo, su ventilador, su empaque, la zona de aire del alojamiento, el plano de la unión ni los tornillos.
- **Tornillos y sólidos:** cada tornillo rosca en material y cada pieza es un solo sólido.

Ningún caso interfiere: 78 revisiones con 40 mm, 78 con 60 mm y 66 con 80 mm.

## Supuestos y puntos abiertos

- **Ventiladores CR:** hay que cotizarlos. Son de gama servidor y cuestan más que un ventilador estándar. También hay que confirmar su peso y que el fondo del módulo (96, 127 o 149 mm) cabe en el gabinete frente a las aletas.
- **Tamaño de ventilador:** con CR, 60 mm es el punto óptimo de consumo (5–7 W); 40 mm se pasa del presupuesto de 6 W unas 4 veces. La decisión de tamaño es el 18 de diciembre.
- **12 V o 48 V:** los CR de 40 y 60 mm de referencia son de 12 V. Hay que confirmar si el modelo elegido existe en 48 V; si no, la tarjeta puede llevar un convertidor a 12 V.
- **Salida y largo del cable:** el modelo supone que el cable sale por la esquina inferior derecha, del lado de salida del aire. Hay que confirmarlo con el ventilador elegido y ajustar la ranura. También hay que pedir el cable corto con su conector, o cortarlo y crimparlo en el taller.
- **Conectores del ventilador:** hay que confirmar cuántos hilos trae el CR elegido (alimentación, PWM y 1 o 2 tacómetros) para elegir el conector de la tarjeta y el blind-mate.
- **Compresión del empaque:** el modelo muestra el empaque sin comprimir. En el piloto hay que ajustar el fondo del alojamiento para que la tapa lo comprima un 20–30 %.
- **Vibración de la tapa:** el ventilador apoya directo en la tapa por delante. Si el piloto muestra ruido en la tapa, se puede poner un segundo empaque igual por delante, con 2 mm más de fondo.
- **Paredes de 9 mm arriba y abajo del cuerpo:** para inyección hay que vaciarlas y dejar paredes de 2.5 mm. Para el piloto impreso se pueden dejar con relleno parcial.
- **Fabricación:** la tapa mide 430 mm y el cuerpo 454 mm con los rieles, así que para el piloto hay que imprimirlos en 2 o 3 tramos o usar una impresora grande. En serie se pueden inyectar.
- **Ancho total de 454 mm.** Los receptores sobresalen 12 mm por cada lado del disipador de 430 mm. Hay que confirmar que hay ese espacio en el gabinete; si no, se pueden meter dentro de los 430 mm, sacrificando los canales de aletas de los extremos.
- **Se pierde todo el flujo durante el cambio.** Según el reporte térmico Rev A, con todos los ventiladores detenidos el SFP más caliente tarda 19 minutos en hacer la mitad de su subida y se estabiliza dentro del límite absoluto, así que un cambio de 2 minutos no debería comprometerlo. Hay que confirmarlo con el equipo térmico.
- **El cambio es a dos manos,** una en cada extremo. El brief pedía ojalá una mano, pero un módulo de 430 mm no se puede manejar con una sola.
- **Espacio en altura y fibras:** se mantienen los supuestos del concepto A. El módulo entra de frente por el lado de los SFP.
- **Validar en prototipo:** flujo y presión con el CR elegido, ruido, vibración, sello de los empaques, y retorno con un rotor detenido y con un ventilador sin alimentación.
