"""
F58-HS - Quick release por ventilador (concepto C)
==================================================

Cambios frente al concepto B (revisión del 14-dic-2026):
  1. El quick release es de cada ventilador, no del módulo completo. Ya no
     hay receptores laterales, rieles, trabas de los extremos ni blind-mate
     del módulo: la carcasa queda fija, atornillada al disipador.
  2. Cada ventilador va en un portaventilador, una pieza adicional. El
     ventilador comercial no se modifica: se sujeta con 4 tornillos por sus
     propios agujeros.
  3. La entrada a las aletas mide 85 mm de alto (alto de las aletas del
     informe térmico). Los ventiladores de 60 y 80 mm caben en ese alto, así
     que el pleno ya no reduce: abre un poco (60 mm) o va casi recto (80 mm).

Un solo ventilador por posición, sin antirretorno (como las versiones
"sin_antirretorno" del concepto B).

Disipadores (segundo argumento):
  ref85  El del informe térmico: 430 mm de ancho, rieles de borde de 12 mm,
         base de 11 mm. Es el de los STEP F58HS_QR_por_ventilador_<vent>.step.
  OE     Disipador superior V1 del Ensamblaje OE, versión de 480 mm (segunda
         versión del 15-dic-2026): 480 mm de ancho, 37 aletas de 3 mm a
         12.25 mm de paso (8 mm de la placa extrema a la primera) y 85 mm de
         alto, base de 10 mm, placas extremas de 10 mm y protector de 1.2 mm
         sobre las puntas. El aire entra por la cara de abajo del disipador.
         Bajo esa cara, del lado de la base, baja la lámina frontal (una
         placa plana de 50 mm de alto). La
         carcasa tapa toda la cara de entrada: va de la lámina frontal (0.5 mm
         de luz) a 2 mm más allá del protector (con 80 mm, el eje de los
         ventiladores se corre 7.5 mm hacia el poste). Se sujeta con platinas
         laterales, no con tornillos por debajo, y no lleva empaques: la
         carcasa asienta directo en el disipador y cada portaventilador se
         ubica en apoyos rígidos (ver Piezas). El STEP sale en las
         coordenadas del Ensamblaje OE: se inserta con el origen coincidente
         y queda en su lugar.

Piezas:
  Carcasa (fija): alojamientos, mampara, pleno unificado hasta la boca entre
    los rieles (o placas extremas) del disipador, canal de la tarjeta y
    columnas para 4 tornillos M4 a las puntas de los rieles (ref85) o, en el
    OE, una ranura guía y 2 insertos roscados M4 en cada extremo.
  Platinas laterales (OE): una platina comercial de aluminio de 3/4" x 1/8"
    en cada extremo. Va fija a la cara exterior de la placa extrema del
    disipador con 2 tornillos avellanados M4 x 10. El módulo sube entre las
    dos platinas, guiado por sus ranuras, y se sujeta con 2 tornillos
    moleteados M4 x 8 por lado, a mano, por ranuras verticales de la platina:
    flojos, el módulo queda colgado de ellos; se sube hasta que la carcasa
    asienta en el disipador y se aprietan.
  Portaventilador (uno por ventilador): camisa alrededor del ventilador,
    frente con rejilla de dedos, manija, traba en voladizo con pulsador y
    quilla con el conector blind-mate del ventilador. En el OE, sin
    empaques, se ubica en apoyos rígidos: un collar en la boca del
    alojamiento y una banda de centrado junto a la mampara (0.1 mm por
    lado), el anclaje del brazo en su ranura angosta, la quilla en su
    ranura, el frente contra la carcasa y el diente en el labio. En el OE,
    el ventilador va con 4 tornillos M4 x 10 de cabeza redonda y 4 tuercas
    M4, que entran de lado por ranuras de la camisa (ver TORNILLO_VENT).
  Tarjeta de ventiladores (fija): un conector por alojamiento y el conector
    del cable al controlador.
  Empaque de cada ventilador en la mampara y empaque de salida (solo en
    ref85; el OE no lleva empaques).

Sistema de coordenadas del modelo (mm), el mismo de los conceptos anteriores:
  X = a lo largo de la fila de ventiladores (0 ... ancho del disipador)
  Y = dirección del aire (+Y entra a las aletas). Boca de las aletas en Y = 0.
  Z = perpendicular a la base del disipador. Raíz de las aletas en Z = 0.
  En el Ensamblaje OE: x = Y - 37.53 (x es la vertical, hacia arriba),
  y = -42.45 - Z (hacia el poste) y z = 1216.9 - X.

Uso:
  python3 generar_qr_por_ventilador.py 9WPA0612P4G001      # 5 de 60x60x25
  python3 generar_qr_por_ventilador.py PFC0612DE-F00       # 5 de 60x60x38
  python3 generar_qr_por_ventilador.py QFR0812UHEVN9       # 4 de 80x80x38
  python3 generar_qr_por_ventilador.py 9WPA0612P4G001 OE   # en el disipador V1
  Sin argumentos genera el 9WPA0612P4G001 en el disipador ref85. QR_STEP_DIR
  cambia la carpeta de salida (por defecto, cad/step).
"""

import os
import sys

import cadquery as cq
from OCP.gp import gp_Trsf

# --------------------------------------------------------------------------
# Parámetros
# --------------------------------------------------------------------------
CATALOGO = {
    "9WPA0612P4G001": dict(F=60, FD=25.0, N=5, desc="Sanyo Denki San Ace 60W, IP68"),
    "PFC0612DE-F00": dict(F=60, FD=38.0, N=5, desc="Delta PFC"),
    "QFR0812UHEVN9": dict(F=80, FD=38.0, N=4, desc="Delta QFR"),
}
# Disipadores. Medidas en el sistema del modelo. LOC ubica el modelo en el
# ensamble del usuario (origen de la boca en x, y de la raíz de las aletas,
# z de la placa extrema donde empieza X). Z_WALL es una pared bajo la boca,
# del lado de la base (la cara exterior de la lámina frontal): el eje de los
# ventiladores le deja CLR_WALL de luz a la quilla y la carcasa, LUZ_PARED.
# Z_POLE es el plano del poste (cara trasera del soporte de poste) e
# Y_BOTTOM el fondo de la caja. SOBRE_PROT es lo que la carcasa pasa del
# protector hacia el poste. FIJACION: "tornillos" (4 M4 por debajo, a las
# puntas de los rieles) o "platinas" (laterales, a las placas extremas).
# FIN_GAP0 es la luz de la placa extrema a la primera aleta (sin FIN_GAP0,
# las aletas se reparten con luces iguales entre los rieles).
# EMPAQUES=False quita el empaque de cada ventilador y el de salida: la
# carcasa asienta directo en el disipador y el portaventilador se ubica en
# puntos rígidos (banda de centrado, collar, frente y diente).
DISIPADORES = {
    "ref85": dict(W=430.0, H_T=85.0, BASE_T=11.0, LID_T=2.0, RAIL_W=12.0,
                  FIN_T=1.5, FIN_PITCH=18.5, L_HS=200.0, X_PAD=0.0, LOC=None,
                  Z_WALL=None, SOBRE_PROT=1.0, FIJACION="tornillos",
                  nombre="disipador del informe térmico"),
    "OE": dict(W=480.0, H_T=85.0, BASE_T=10.0, LID_T=1.2, RAIL_W=10.0,
               FIN_T=3.0, FIN_PITCH=12.25, FIN_GAP0=8.0, L_HS=290.0, X_PAD=1.5,
               LOC=(-37.5253, -42.4515, 1216.8987), Z_WALL=-8.8, LUZ_PARED=0.5,
               WALL_BOX=(20.0, 460.0, -50.0, 0.0, -10.0, -8.8),
               Z_POLE=106.2, Y_BOTTOM=-50.0, SOBRE_PROT=2.0,
               FIJACION="platinas", PL_ZC=23.0, EMPAQUES=False,
               TORNILLO_VENT="M4x10",
               nombre="Disipador superior V1 del Ensamblaje OE"),
}
ARGS = sys.argv[1:]
REF = ARGS[0] if ARGS else "9WPA0612P4G001"
DIS = ARGS[1] if len(ARGS) > 1 else "ref85"
if REF not in CATALOGO or DIS not in DISIPADORES or len(ARGS) > 2:
    sys.exit(f"Uso: generar_qr_por_ventilador.py [{' | '.join(CATALOGO)}] "
             f"[{' | '.join(DISIPADORES)}]")
DD = DISIPADORES[DIS]
EMP = DD.get("EMPAQUES", True)
F = float(CATALOGO[REF]["F"])        # lado del ventilador
FD = CATALOGO[REF]["FD"]             # fondo del ventilador
N = CATALOGO[REF]["N"]               # ventiladores
HOLE = {60: 50.0, 80: 71.5}[int(F)]  # distancia entre agujeros del ventilador
FAN_HOLE_D = 4.3                     # agujeros del ventilador (verificar en el plano)
# Tornillos del ventilador. TORNILLO_VENT="M4x10" (OE): tornillo M4 x 10 de
# cabeza redonda (ISO 7045) por el frente del portaventilador y tuerca M4
# (DIN 934) detrás de la pestaña frontal del ventilador, en la esquina abierta
# del marco (Sanyo Denki desaconseja los autorroscantes). La tuerca entra de
# lado por una ranura de la camisa, que la mantiene derecha. Sin
# TORNILLO_VENT (ref85), el tornillo genérico de ventilador, sin tuerca.
TV = DD.get("TORNILLO_VENT")
FL_T = 3.5               # pestaña frontal del ventilador (supuesta: verificar en el plano)
SC_DK, SC_K, SC_L = 8.0, 3.1, 10.0   # cabeza redonda M4: diámetro, alto; largo bajo la cabeza
NUT_S, NUT_M = 7.0, 3.2              # tuerca M4 DIN 934: entrecaras y alto
NUT_SLOT = 0.2                       # holgura de la ranura de la tuerca, por lado

# Disipador: ref85 es el del informe térmico (aletas de 85 x 1.5 mm a 18.5 mm
# de paso, base de 11 mm, rieles de borde de 12 mm, shroud sobre las puntas)
# con el ancho de 430 mm del brief; OE es el disipador superior V1.
W = DD["W"]              # ancho del disipador
H_T = DD["H_T"]          # alto de las aletas = alto libre de la entrada
BASE_T = DD["BASE_T"]    # base del disipador
LID_T = DD["LID_T"]      # shroud o protector sobre las puntas de las aletas
RAIL_W = DD["RAIL_W"]    # rieles o placas extremas (reciben los tornillos de la carcasa)
FIN_T, FIN_PITCH = DD["FIN_T"], DD["FIN_PITCH"]
L_HS = DD["L_HS"]        # largo dibujado del disipador (solo referencia)
X_PAD = DD["X_PAD"]      # la carcasa sobresale esto a cada lado del disipador
X_IN = (RAIL_W, W - RAIL_W)          # boca de las aletas entre los rieles
P = (X_IN[1] - X_IN[0]) / N          # paso entre ventiladores
XC = [X_IN[0] + P * (i + 0.5) for i in range(N)]

# Portaventilador
CC = 0.3                 # holgura ventilador / camisa
CW = 2.0                 # pared de la camisa
S = F / 2 + CC + CW      # semilado exterior de la camisa
BC = 0.5                 # holgura camisa / alojamiento
B = S + BC               # semilado del alojamiento
T_BZ = 3.0               # espesor del frente
BZ = B + 3.0             # semiancho del frente (tapa 3 mm de la cara de la carcasa)
LEAD_IN = 1.5            # chaflán de entrada de cada alojamiento
WALL = 2.5               # pared de la carcasa donde está aligerada
# Sin empaques, puntos de apoyo rígidos del portaventilador: atrás, el
# alojamiento se angosta en una banda junto a la mampara (centra la camisa y
# cierra el paso del aire alrededor de ella); adelante, un collar del
# portaventilador entra en la boca del alojamiento.
BANDA = None if EMP else (0.1, 4.0, 0.4)   # luz por lado, largo, chaflán de entrada
COLLAR = None if EMP else (BC - 0.1, 5.0)  # sobremedida por lado (0.1 mm de luz) y largo
SLOT_BANDA = 0.2         # en la banda, luz por lado del anclaje del brazo en su ranura
# Sin empaques, la cara de salida de la carcasa asienta en la boca del
# disipador (base, placas extremas) y en el borde del protector. Desde 0.3 mm
# antes de la cara exterior del protector se alivia 0.3 mm, para no asentar
# en otras piezas (soporte del poste) ni tocarlas en la arista.
ALIVIO = None if EMP else 0.3

# Quilla: va bajo la camisa, a la derecha. Lleva el conector del
# portaventilador atrás y el cable del ventilador. Solo cabe en su ranura en
# una posición: el portaventilador no entra al revés.
KH, KW, KT = 11.0, 19.0, 1.5         # alto, ancho y pared de la quilla
K_FLOOR = 3.5            # carcasa bajo el piso de la quilla (cubre los tornillos de la tarjeta)

# Eje de los ventiladores: al centro de la boca. Si hay una pared del lado de
# la base (Z_WALL), se corre hacia las puntas lo justo para dejarle CLR_WALL.
CLR_WALL = 2.0
ZC = H_T / 2
if DD["Z_WALL"] is not None:
    ZC = max(ZC, DD["Z_WALL"] + CLR_WALL + K_FLOOR + KH + S)
KZ0, KZ1 = ZC - S - KH, ZC - S       # piso y techo de la quilla
RC_W, RC_H, RC_L = 10.0, 10.0, 14.0  # conector del portaventilador (receptáculo flotante)
RC_FLOAT = 0.8                       # holgura para que flote
HD_L = 11.0                          # conector de la tarjeta (acodado)
PCB_T = 1.6
LEAD_D = 2.2                         # cable del ventilador (4 hilos)


def keel_x(xc):
    x1 = xc + F / 2 - 2.0
    return x1 - KW, x1


# Traba: brazo en voladizo sobre la camisa, anclado atrás. El diente entra en
# una ventana de la carcasa, detrás del labio de la cara frontal. Se libera
# apretando el pulsador contra la manija.
ARM_W, ARM_T = 8.0, 1.6
ARM_GAP = 3.2            # luz bajo el brazo para que baje
Z_ARM0 = ZC + S + ARM_GAP
Z_ARM1 = Z_ARM0 + ARM_T
Z_SLOT = Z_ARM1 + 0.3    # techo de la ranura del brazo
SLOT_W = 6.0             # semiancho de la ranura del brazo
TOOTH_H = 1.6            # el diente sube 1.3 mm sobre el techo de la ranura
LIP = 2.5                # labio de la carcasa que retiene el diente

# Posiciones en Y, desde la salida hacia el frente
Y_OUT = -1.0 if EMP else 0.0   # cara de salida (con empaque, el empaque llega a Y = 0)
Y_P2 = -4.0              # fin del difusor
L_DIF = 20.0             # difusor: de la salida de los ventiladores a 85 mm
Y_P1 = Y_P2 - L_DIF
L_STR = 13.0             # tramo recto del pleno, sobre el canal de la tarjeta
Y_BH1 = Y_P1 - L_STR     # cara trasera de la mampara
T_BH = 2.5
Y_BH0 = Y_BH1 - T_BH     # cara delantera de la mampara
# Con empaque: empaque del ventilador comprimido (3 mm libre). Sin empaque:
# luz del ventilador y la camisa a la mampara, mayor que la tolerancia de
# fondo del ventilador (±0.5 mm), para que nunca la toque antes de trabar.
GK_T = 2.0 if EMP else 0.8
Y_F1 = Y_BH0 - GK_T      # cara de salida del ventilador
Y_F0 = Y_F1 - FD         # cara de entrada del ventilador
Y_HF = Y_F0              # cara frontal de la carcasa = tope del frente
Y_CF = Y_F0              # cara trasera del frente del portaventilador
Y_KR = Y_F1              # cara de acople del conector del portaventilador
Y_T0 = Y_HF + LIP + 0.2  # cara de enganche del diente

# Pleno: tramo recto a la altura de los ventiladores, luego difusor a 85 mm
Z_PL0 = KZ1 + 2.0
Z_PL1 = 2 * ZC - Z_PL0

# Canal de la tarjeta: detrás de las quillas, bajo la mampara y el pleno.
# Abierto por debajo para montar la tarjeta, que se atornilla a tetones.
Y_CH0 = Y_KR + 0.3
Y_CH1 = Y_CH0 + 14.5
X_CH = (20.0, W - 18.0)
Z_PCB1 = KZ0 + 0.5       # cara superior de la tarjeta
Z_PCB0 = Z_PCB1 - PCB_T

FIJ = DD["FIJACION"]
LUZ_PARED = DD.get("LUZ_PARED", CLR_WALL)
Z_BOT = min(KZ0 - K_FLOOR, -5.0)
if FIJ == "platinas" and DD["Z_WALL"] is not None:
    # La carcasa tapa la base del disipador hasta la lámina frontal
    Z_BOT = min(KZ0 - K_FLOOR, DD["Z_WALL"] + LUZ_PARED)


def plenum_z(y):
    """Piso y techo del pleno en la posición y (tramo recto, difusor, boca)."""
    if y <= Y_P1:
        return Z_PL0, Z_PL1
    k = min(1.0, (y - Y_P1) / (Y_P2 - Y_P1))
    return Z_PL0 * (1 - k), Z_PL1 + (H_T - Z_PL1) * k

Z_TOP = max(Z_SLOT + 2.5, H_T + LID_T + DD["SOBRE_PROT"])

# Tornillos M4 x 20 de la carcasa a las puntas de los rieles (FIJACION "tornillos")
Z_MT = (20.0, 68.0)
MOUNT = ([(x, z) for x in (RAIL_W / 2, W - RAIL_W / 2) for z in Z_MT]
         if FIJ == "tornillos" else [])
CB_D = 7.6               # acceso a la cabeza (cabeza cilíndrica M4, d = 7)
Y_SEAT = Y_OUT - 10.0    # asiento de la cabeza

# Platinas laterales (FIJACION "platinas"). Cada una va contra la cara
# exterior de una placa extrema: la del lado del alojamiento 1 en X = 0 (y
# sale hacia -X), la otra en X = W (sale hacia +X).
PL_SIDES = [(-1, 0.0), (1, W)]       # (sentido hacia afuera, cara de la placa extrema)
PL_T, PL_W = 3.175, 19.05            # platina de aluminio de 1/8" x 3/4"
PL_ZC = DD.get("PL_ZC", 23.0)        # centro: entre la base y la pestaña del protector
PL_Y = (-64.0, 42.0)                 # de la carcasa a la placa extrema
PL_HS_Y = (12.0, 32.0)               # tornillos avellanados M4 x 10 a la placa extrema
PL_MOD_Y = (-18.0, -52.0)            # tornillos moleteados M4 x 8, con el módulo asentado
PL_DOWN, PL_UP = 4.0, 0.5            # la ranura deja bajar el módulo 4 mm y subir 0.5 mm
PL_GAP = 0.25                        # holgura de la ranura guía de la carcasa, por lado
HS_TAP = 8.0                         # rosca M4 en la placa extrema
INS_D, INS_L = 5.6, 5.7              # inserto roscado M4 de latón (termofijado)
TS_HEAD = (16.0, 7.0, 8.0, 2.0)      # tornillo moleteado: cabeza d x alto, cuello d x alto

# Tornillos PT 3 x 8 de la tarjeta, en tetones del canal
Y_PTS = (Y_CH0 + Y_CH1) / 2
X_PT = ([X_CH[0] + 26.0] + [(XC[i] + XC[i + 1]) / 2 for i in range(N - 1)]
        + [X_CH[1] - 6.0])

STEP_DIR = os.environ.get("QR_STEP_DIR") or os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "step")
TAG = "" if DIS == "ref85" else f"{DIS}_"
BASE = f"F58HS_QR_por_ventilador_{TAG}{int(F)}mm_{REF}"
MAIN_STEP = os.path.join(STEP_DIR, f"{BASE}.step")
OUT = os.path.join(STEP_DIR, BASE)


def box(x0, x1, y0, y1, z0, z1):
    x0, x1 = sorted((x0, x1))
    return (cq.Workplane("XY")
            .box(x1 - x0, y1 - y0, z1 - z0, centered=False)
            .translate((x0, y0, z0)))


def cyl_y(x, z, d, y0, y1):
    return (cq.Workplane("XZ").center(x, z).circle(d / 2)
            .extrude(-(y1 - y0)).translate((0, y0, 0)))


def cyl_z(x, y, d, z0, z1):
    return (cq.Workplane("XY").center(x, y).circle(d / 2)
            .extrude(z1 - z0).translate((0, 0, z0)))


def cyl_x(y, z, d, x0, x1):
    x0, x1 = sorted((x0, x1))
    return (cq.Workplane("YZ").center(y, z).circle(d / 2)
            .extrude(x1 - x0).translate((x0, 0, 0)))


def hex_y(x, z, s, y0, y1):
    """Prisma hexagonal de entrecaras s y eje Y, con dos caras horizontales."""
    slab = box(x - s, x + s, y0, y1, z - s / 2, z + s / 2)
    h = slab
    for a in (60, 120):
        h = h.intersect(slab.rotate((x, 0, z), (x, 1, z), a))
    return h


def pan_head_y(x, z, dk, k, y):
    """Cabeza redonda de eje Y que asienta en el plano y y sale hacia -Y."""
    r = dk / 2
    prof = [(0, 0), (r, 0), (r, -0.6 * k), (0.75 * r, -k), (0, -k)]
    return (cq.Workplane("XY").polyline(prof).close()
            .revolve(360, (0, 0, 0), (0, 1, 0)).translate((x, y, z)))


def cone_x(y, z, d0, d1, x0, x1):
    """Cono de eje X: diámetro d0 en x0 y d1 en x1."""
    v = cq.Vector(1 if x1 > x0 else -1, 0, 0)
    return cq.Workplane("XY").add(cq.Solid.makeCone(
        d0 / 2, d1 / 2, abs(x1 - x0), cq.Vector(x0, y, z), v))


def cyl_seg(p0, p1, d):
    a, b = cq.Vector(*p0), cq.Vector(*p1)
    v = b - a
    return cq.Workplane("XY").add(
        cq.Solid.makeCylinder(d / 2, v.Length, a, v.normalized()))


def ball(p, d):
    return cq.Workplane("XY").add(cq.Solid.makeSphere(
        d / 2, cq.Vector(*p), angleDegrees1=-90, angleDegrees2=90))


def loft_y(y0, r0, y1, r1):
    def wire(y, x0, x1, z0, z1):
        return (cq.Workplane("XZ", origin=(0, y, 0))
                .center((x0 + x1) / 2, (z0 + z1) / 2)
                .rect(x1 - x0, z1 - z0)).val()
    return cq.Workplane("XY").add(
        cq.Solid.makeLoft([wire(y0, *r0), wire(y1, *r1)], True))


def union_all(parts):
    out = parts[0]
    for p in parts[1:]:
        out = out.union(p)
    return out


# --------------------------------------------------------------------------
# 1. Carcasa fija
# --------------------------------------------------------------------------
def bay_cut(xc):
    """Alojamiento de un portaventilador: camisa, ranura del brazo de la
    traba con su ventana y ranura de la quilla."""
    kx0, kx1 = keel_x(xc)
    if BANDA:
        # Banda de centrado junto a la mampara, con chaflán de entrada. En
        # ella, la ranura del brazo se angosta a 45° alrededor del anclaje del
        # brazo: lo guía de lado y cierra el paso del aire por la ranura.
        luz, lb, ch = BANDA
        bb, yb = S + luz, Y_BH0 - lb
        b = box(xc - B, xc + B, Y_HF - 1, yb - ch, ZC - B, ZC + B)
        b = b.union(loft_y(yb - ch - 0.01, (xc - B, xc + B, ZC - B, ZC + B),
                           yb, (xc - bb, xc + bb, ZC - bb, ZC + bb)))
        b = b.union(box(xc - bb, xc + bb, yb - 0.01, Y_BH0, ZC - bb, ZC + bb))
        sw = ARM_W / 2 + SLOT_BANDA
        ys = yb - ch - (SLOT_W - sw)
        b = b.union(box(xc - SLOT_W, xc + SLOT_W, Y_HF - 1, ys, ZC + B - 0.1, Z_SLOT))
        b = b.union(loft_y(ys - 0.01, (xc - SLOT_W, xc + SLOT_W, ZC + B - 0.1, Z_SLOT),
                           yb - ch, (xc - sw, xc + sw, ZC + B - 0.1, Z_SLOT)))
        b = b.union(box(xc - sw, xc + sw, yb - ch - 0.01, Y_BH0, ZC + bb - 0.1, Z_SLOT))
        z_kl = ZC - S + 0.1
    else:
        b = box(xc - B, xc + B, Y_HF - 1, Y_BH0, ZC - B, ZC + B)
        b = b.union(box(xc - SLOT_W, xc + SLOT_W, Y_HF - 1, Y_BH0, ZC + B - 0.1, Z_SLOT))
        z_kl = ZC - B + 0.1
    b = b.union(box(xc - ARM_W / 2 - 1, xc + ARM_W / 2 + 1, Y_HF + LIP, Y_HF + LIP + 8,
                    Z_SLOT - 0.1, Z_TOP + 1))
    b = b.union(box(kx0 - 0.3, kx1 + 0.3, Y_HF - 1, Y_CH0 + 0.1, KZ0 - 0.5, z_kl))
    return b


def make_housing():
    h = box(-X_PAD, W + X_PAD, Y_HF, Y_OUT, Z_BOT, Z_TOP)

    # Pleno unificado: tramo recto, difusor y boca entre los rieles
    h = h.cut(box(*X_IN, Y_BH1 - 0.01, Y_P1 + 0.01, Z_PL0, Z_PL1))
    h = h.cut(loft_y(Y_P1, (*X_IN, Z_PL0, Z_PL1), Y_P2, (*X_IN, 0, H_T)))
    h = h.cut(box(*X_IN, Y_P2 - 0.01, Y_OUT + 0.1, 0, H_T))

    for i, xc in enumerate(XC):
        h = h.cut(bay_cut(xc))
        # Entradas achaflanadas del alojamiento y de la ranura de la quilla
        h = h.cut(loft_y(Y_HF - 0.01, (xc - B - LEAD_IN, xc + B + LEAD_IN,
                                       ZC - B - LEAD_IN, ZC + B + LEAD_IN),
                         Y_HF + LEAD_IN, (xc - B, xc + B, ZC - B, ZC + B)))
        kx0, kx1 = keel_x(xc)
        h = h.cut(loft_y(Y_HF - 0.01, (kx0 - 1.3, kx1 + 1.3, KZ0 - 1.5, ZC - B),
                         Y_HF + 1.0, (kx0 - 0.3, kx1 + 0.3, KZ0 - 0.5, ZC - B)))
        # Salida redonda de cada ventilador en la mampara
        h = h.cut(cyl_y(xc, ZC, F - 2.5, Y_BH0 - 0.1, Y_BH1 + 0.1))
        # Número del alojamiento bajo el frente, a la izquierda de la quilla
        num = (cq.Workplane("XZ", origin=(0, Y_HF, 0))
               .text(str(i + 1), 6, -0.6, halign="center", valign="center",
                     kind="bold")
               .translate((xc - 12, 0, (Z_BOT + ZC - B - 3) / 2)))
        h = h.cut(num)

    # Vaciado entre alojamientos, abierto al frente
    for i in range(N - 1):
        h = h.cut(box(XC[i] + B + WALL, XC[i + 1] - B - WALL, Y_HF - 1, Y_CH0 - WALL,
                      Z_BOT + WALL, Z_TOP - WALL))
    h = h.cut(lightening())

    # Canal de la tarjeta, abierto por debajo, con tetones para sus tornillos
    h = h.cut(box(*X_CH, Y_CH0, Y_CH1, Z_BOT - 1, KZ1))
    for x in X_PT:
        boss = cyl_z(x, Y_PTS, 7.0, Z_PCB1, KZ1 + 0.5)
        h = h.union(boss.cut(cyl_z(x, Y_PTS, 2.5, Z_PCB1 - 0.1, Z_PCB1 + 7.0)))
    # Entrada del cable del controlador por el extremo izquierdo
    h = h.cut(box(-X_PAD - 1, X_CH[0] + 0.1, Y_CH0 + 1.5, Y_CH0 + 12.5,
                  Z_PCB1 - 0.5, Z_PCB1 + 8.5))

    # Columnas de los tornillos M4 a los rieles: acceso desde el frente
    for x, z in MOUNT:
        h = h.cut(cyl_y(x, z, CB_D, Y_HF - 1, Y_SEAT))
        h = h.cut(cyl_y(x, z, 4.5, Y_SEAT - 0.1, Y_OUT + 1))

    if ALIVIO:
        h = h.cut(box(-X_PAD - 1, W + X_PAD + 1, Y_OUT - ALIVIO, Y_OUT + 1,
                      H_T + LID_T - ALIVIO, Z_TOP + 1))

    # Platinas: en cada extremo, ranura guía abierta arriba y abajo (la
    # platina pasa por ella cuando el módulo sube) y 2 insertos M4
    if FIJ == "platinas":
        z0, z1 = PL_ZC - PL_W / 2 - PL_GAP, PL_ZC + PL_W / 2 + PL_GAP
        for s, xf in PL_SIDES:
            h = h.cut(box(xf, xf + s * (X_PAD + 1), Y_HF - 1, Y_OUT + 1, z0, z1))
            for y in PL_MOD_Y:
                h = h.cut(cyl_x(y, PL_ZC, INS_D, xf + s, xf - s * (INS_L + 0.8)))
    return h


def lightening():
    """Aligerado de la carcasa: bolsillos abiertos arriba y abajo que dejan
    paredes de 2.5 mm alrededor de los alojamientos, las ranuras y el pleno.
    Quedan macizos el marco del frente, la brida de salida (6 mm) y las
    columnas de los tornillos."""
    t = WALL
    xa, xb = X_IN[0] + t, X_IN[1] - t
    xo0, xo1 = -X_PAD + t, W + X_PAD - t  # paredes exteriores de los extremos
    y_fl = Y_OUT - 6.0                    # brida de salida
    # Arriba: sobre los alojamientos y la mampara, y sobre el pleno
    top = box(xo0, xo1, Y_HF + t, Y_BH1, ZC + B + t, Z_TOP + 1)
    top = top.cut(union_all([box(xc - SLOT_W - t, xc + SLOT_W + t, Y_HF - 1,
                                 Y_BH0 + t, Z_BOT - 2, Z_TOP + 2) for xc in XC]))
    top = top.union(box(xa, xb, Y_BH1 - 0.01, Y_P1 + 0.01, Z_PL1 + t, Z_TOP + 1))
    top = top.union(loft_y(Y_P1, (xa, xb, Z_PL1 + t, Z_TOP + 1),
                           y_fl, (xa, xb, plenum_z(y_fl)[1] + t, Z_TOP + 1)))
    # Abajo: bajo los alojamientos (sin tocar las ranuras de las quillas)
    bot = box(xo0, xo1, Y_HF + t, Y_CH0 - t, Z_BOT - 1, ZC - B - t)
    bot = bot.cut(union_all([box(keel_x(xc)[0] - 0.3 - t, keel_x(xc)[1] + 0.3 + t,
                                 Y_HF - 1, Y_CH0 + 1, Z_BOT - 2, Z_TOP) for xc in XC]))
    # Abajo: bajo el difusor, detrás del canal de la tarjeta
    ya = Y_CH1 + t
    bot = bot.union(loft_y(ya, (xa, xb, Z_BOT - 1, plenum_z(ya)[0] - t),
                           y_fl, (xa, xb, Z_BOT - 1, plenum_z(y_fl)[0] - t)))
    ends = []
    xbay, xpl = XC[0] - B - t, X_IN[0] - t
    if FIJ == "platinas":
        # Extremos: macizos en la franja de la platina (ranura guía e
        # insertos); aligerados por encima y por debajo de ella
        zlo = PL_ZC - PL_W / 2 - PL_GAP - t
        zhi = PL_ZC + PL_W / 2 + PL_GAP + t
    else:
        # Extremos: alrededor de los tubos de acceso de los tornillos M4
        zt0 = Z_MT[0] + CB_D / 2 + t          # entre los dos tubos
        zt1 = Z_MT[1] - CB_D / 2 - t
        zlo = Z_MT[0] - CB_D / 2 - t          # bajo el tubo de abajo
        zhi = Z_MT[1] + CB_D / 2 + t          # sobre el tubo de arriba
    for left in (True, False):
        def xs(a, b):
            return (a, b) if left else (W - b, W - a)
        if FIJ != "platinas":
            ends += [box(*xs(xo0, xbay), Y_HF - 1, Y_BH1, zt0, zt1),
                     box(*xs(xo0, xpl), Y_BH1 - 0.01, y_fl, zt0, zt1)]
        ends += [box(*xs(xo0, xbay), Y_HF + t, Y_CH0 - t, Z_BOT - 1, zlo),
                 box(*xs(xo0, xpl), Y_CH1 + t, y_fl, Z_BOT - 1, zlo),
                 box(*xs(xo0, xbay), Y_HF + t, Y_BH1, zhi, Z_TOP + 1),
                 box(*xs(xo0, xpl), Y_BH1 - 0.01, y_fl, zhi, Z_TOP + 1)]
    return union_all([top, bot] + ends)


def make_outlet_gasket():
    """Espuma EPDM de 1 mm entre la carcasa y la boca de las aletas: puntas
    de los rieles, borde de la base y borde del shroud. Con platinas, llega
    hasta la lámina frontal y tapa toda la base."""
    z0 = DD["Z_WALL"] if FIJ == "platinas" and DD["Z_WALL"] is not None else -4.0
    g = box(0, W, Y_OUT, 0, z0, H_T + LID_T)
    g = g.cut(box(*X_IN, Y_OUT - 1, 1, 0, H_T))
    for x, z in MOUNT:
        g = g.cut(cyl_y(x, z, 4.5, Y_OUT - 1, 1))
    return g


def make_fan_gasket(xc):
    """Empaque comercial del ventilador (silicona o EPDM, 3 mm libre), pegado
    a la mampara: el ventilador lo comprime al entrar."""
    s = F - 0.4
    g = box(xc - s / 2, xc + s / 2, Y_BH0 - GK_T, Y_BH0, ZC - s / 2, ZC + s / 2)
    return g.cut(cyl_y(xc, ZC, F - 2.5, Y_BH0 - GK_T - 1, Y_BH0 + 1))


def make_mount_screws():
    """Tornillos M4 x 20 de cabeza cilíndrica, de la carcasa a los rieles."""
    return [cyl_y(x, z, 7.0, Y_SEAT - 4.0, Y_SEAT).union(
            cyl_y(x, z, 4.0, Y_SEAT, Y_SEAT + 20.0)) for x, z in MOUNT]


def make_platina(s, xf):
    """Platina lateral de aluminio de 1/8" x 3/4" contra la cara de la placa
    extrema en X = xf (s: sentido hacia afuera). Arriba, 2 avellanados para
    M4 a la placa extrema; abajo, 2 ranuras verticales para los tornillos
    moleteados a la carcasa."""
    xo = xf + s * PL_T
    p = box(xf, xo, PL_Y[0], PL_Y[1], PL_ZC - PL_W / 2, PL_ZC + PL_W / 2)
    p = p.edges("|X").fillet(3.0)
    for y in PL_HS_Y:
        p = p.cut(cyl_x(y, PL_ZC, 4.4, xf - s, xo + s))
        p = p.cut(cone_x(y, PL_ZC, 8.45, 4.4, xo + s * 0.025, xo - s * 2.0))
    for y in PL_MOD_Y:
        y0, y1 = y - PL_DOWN, y + PL_UP
        slot = box(xf - s, xo + s, y0, y1, PL_ZC - 2.25, PL_ZC + 2.25)
        for yy in (y0, y1):
            slot = slot.union(cyl_x(yy, PL_ZC, 4.5, xf - s, xo + s))
        p = p.cut(slot)
    return p


def make_csk_screws():
    """Tornillos avellanados M4 x 10 (DIN 7991), de las platinas a las placas
    extremas: [(lado, y, forma)]."""
    out = []
    for s, xf in PL_SIDES:
        xo = xf + s * PL_T
        for y in PL_HS_Y:
            head = cone_x(y, PL_ZC, 8.0, 4.0, xo, xo - s * 2.0)
            out.append((s, y, head.union(cyl_x(y, PL_ZC, 4.0, xo - s * 2.0, xo - s * 10.0))))
    return out


def make_thumb_screws():
    """Tornillos moleteados M4 x 8 (tipo DIN 464, inoxidable), de las platinas
    a los insertos de la carcasa; se aprietan a mano."""
    dh, hh, dc, hc = TS_HEAD
    out = []
    for s, xf in PL_SIDES:
        xo = xf + s * PL_T
        for y in PL_MOD_Y:
            sc = cyl_x(y, PL_ZC, dc, xo, xo + s * hc)
            sc = sc.union(cyl_x(y, PL_ZC, dh, xo + s * hc, xo + s * (hc + hh))
                          .faces(">X" if s > 0 else "<X").chamfer(0.8))
            out.append(sc.union(cyl_x(y, PL_ZC, 4.0, xo, xo - s * 8.0)))
    return out


def make_inserts():
    """Insertos roscados M4 de latón, termofijados en los extremos de la carcasa."""
    out = []
    for s, xf in PL_SIDES:
        for y in PL_MOD_Y:
            ins = cyl_x(y, PL_ZC, INS_D, xf, xf - s * INS_L)
            out.append(ins.cut(cyl_x(y, PL_ZC, 4.0, xf + s, xf - s * (INS_L + 1))))
    return out


# --------------------------------------------------------------------------
# 2. Tarjeta de ventiladores (fija) y conectores
# --------------------------------------------------------------------------
def receptacle_x(xc):
    kx0, _ = keel_x(xc)
    x0 = kx0 + KT + RC_FLOAT
    return x0, x0 + RC_W


def make_board():
    b = box(X_CH[0] + 0.5, X_CH[1] - 0.5, Y_CH0 + 0.2, Y_CH1 - 0.3, Z_PCB0, Z_PCB1)
    for x in X_PT:
        b = b.cut(cyl_z(x, Y_PTS, 3.4, Z_PCB0 - 1, Z_PCB1 + 1))
    return b


def make_header(xc):
    """Conector acodado de la tarjeta, frente a la quilla de su alojamiento."""
    return box(*receptacle_x(xc), Y_CH0 + 0.2, Y_CH0 + 0.2 + HD_L,
               Z_PCB1, Z_PCB1 + RC_H)


def make_ctrl_header():
    """Conector del cable al controlador (acodado, se enchufa por la izquierda)."""
    return box(X_CH[0] + 1.5, X_CH[0] + 17.5, Y_CH0 + 2.0, Y_CH0 + 12.0,
               Z_PCB1, Z_PCB1 + 8.0)


def make_board_screws():
    """Tornillos autorroscantes PT 3 x 8 que sujetan la tarjeta a los tetones."""
    return [cyl_z(x, Y_PTS, 5.5, Z_PCB0 - 2.0, Z_PCB0).union(
            cyl_z(x, Y_PTS, 2.4, Z_PCB0, Z_PCB0 + 8.0)) for x in X_PT]


def make_receptacle(xc):
    """Conector del portaventilador: receptáculo flotante crimpado al cable
    del ventilador (tipo Molex Mini-Fit BMI, 4 vías)."""
    return box(*receptacle_x(xc), Y_KR - RC_L, Y_KR, KZ0 + 0.5, KZ0 + 0.5 + RC_H)


# --------------------------------------------------------------------------
# 3. Portaventilador
# --------------------------------------------------------------------------
def tooth(xc, dz=0.0):
    prof = [(Y_T0, Z_ARM1 - 0.01), (Y_T0, Z_ARM1 + TOOTH_H),
            (Y_T0 + 1.5, Z_ARM1 + TOOTH_H), (Y_T0 + 6.0, Z_ARM1 - 0.01)]
    return (cq.Workplane("YZ").polyline(prof).close().extrude(ARM_W)
            .translate((xc - ARM_W / 2, 0, dz)))


Y_PAD1 = Y_CF - T_BZ - 1.0       # pulsador, al frente del frente
Y_PAD0 = Y_PAD1 - 12.0
Y_HDL0 = Y_CF - T_BZ - 15.0      # manija
Z_HDL = (ZC + S - 7.0, ZC + S - 1.0)
X_PO = HOLE / 2 - 3.5 - 2.5      # borde de los postes de la manija (libra los tornillos)


def make_carrier(xc):
    # Camisa alrededor del ventilador, del frente hasta la cara de salida
    c = box(xc - S, xc + S, Y_CF, Y_F1, ZC - S, ZC + S)
    c = c.cut(box(xc - F / 2 - CC, xc + F / 2 + CC, Y_CF - 1, Y_F1 + 1,
                  ZC - F / 2 - CC, ZC + F / 2 + CC))
    if COLLAR:
        # Collar: centra el frente del portaventilador en la boca del
        # alojamiento (arriba, fuera de la ranura del brazo)
        co, cl = COLLAR
        col = box(xc - S - co, xc + S + co, Y_CF, Y_CF + cl, ZC - S - co, ZC + S + co)
        col = col.cut(box(xc - S + 0.01, xc + S - 0.01, Y_CF - 1, Y_CF + cl + 1,
                          ZC - S + 0.01, ZC + S - 0.01))
        col = col.cut(box(xc - SLOT_W, xc + SLOT_W, Y_CF - 1, Y_CF + cl + 1,
                          ZC + S - 0.01, ZC + S + co + 1))
        c = c.union(col)

    # Frente: rejilla de dedos, agujeros de los tornillos y paso del brazo
    bz = box(xc - BZ, xc + BZ, Y_CF - T_BZ, Y_CF, ZC - B - 3, ZC + B + 3)
    bz = bz.cut(box(xc - SLOT_W, xc + SLOT_W, Y_CF - T_BZ - 1, Y_CF + 1,
                    ZC + S, ZC + B + 4))
    gd = F - 2
    bz = bz.cut(cyl_y(xc, ZC, gd, Y_CF - T_BZ - 1, Y_CF + 1))
    bars = []
    kg = int(gd / 2 / 7.6) + 1
    for k in range(-kg, kg + 1):
        bars += [box(xc - gd / 2, xc + gd / 2, Y_CF - T_BZ, Y_CF,
                     ZC + k * 7.6 - 0.8, ZC + k * 7.6 + 0.8),
                 box(xc + k * 7.6 - 0.8, xc + k * 7.6 + 0.8, Y_CF - T_BZ, Y_CF,
                     ZC - gd / 2, ZC + gd / 2)]
    bz = bz.union(union_all(bars).intersect(
        cyl_y(xc, ZC, gd + 0.4, Y_CF - T_BZ, Y_CF)))
    for sx in (-1, 1):
        for sz in (-1, 1):
            bz = bz.cut(cyl_y(xc + sx * HOLE / 2, ZC + sz * HOLE / 2, 4.5,
                              Y_CF - T_BZ - 1, Y_CF + 1))
    c = c.union(bz)
    if TV:
        # Ranura de cada tuerca, en la pared lateral de la camisa: la tuerca
        # entra de lado hasta la esquina abierta del ventilador, detrás de
        # su pestaña frontal, y las caras de la ranura no la dejan girar
        for sx in (-1, 1):
            for sz in (-1, 1):
                z = ZC + sz * HOLE / 2
                c = c.cut(box(xc + sx * (F / 2 - 1), xc + sx * (S + 1),
                              Y_CF + FL_T - NUT_SLOT, Y_CF + FL_T + NUT_M + NUT_SLOT,
                              z - NUT_S / 2 - NUT_SLOT, z + NUT_S / 2 + NUT_SLOT))

    # Quilla: canal en U abierto por debajo y por detrás
    kx0, kx1 = keel_x(xc)
    k = box(kx0, kx1, Y_CF, Y_KR, KZ0, KZ1 + 1.0)
    k = k.cut(box(kx0 + KT, kx1 - KT, Y_CF + KT, Y_KR + 1, KZ0 - 1, KZ1))
    c = c.union(k)
    # Paso del cable del ventilador por el piso de la camisa
    xl = kx1 - KT - 1.9
    c = c.cut(box(xl - 1.5, xl + 1.5, Y_F1 - 4.5, Y_F1 - 1.5,
                  KZ1 - 0.1, ZC - F / 2 - CC + 0.1))

    # Traba: anclaje atrás, brazo, diente y pulsador estriado
    c = c.union(box(xc - ARM_W / 2, xc + ARM_W / 2, Y_F1 - 4.0, Y_F1,
                    ZC + S - 0.1, Z_ARM1))
    c = c.union(box(xc - ARM_W / 2, xc + ARM_W / 2, Y_PAD0, Y_F1 - 4.0, Z_ARM0, Z_ARM1))
    c = c.union(tooth(xc))
    pad = box(xc - 8, xc + 8, Y_PAD0, Y_PAD1, Z_ARM0, Z_ARM0 + 3.2)
    for kk in range(4):
        y = Y_PAD0 + 1.5 + kk * 2.6
        pad = pad.union(box(xc - 7.5, xc + 7.5, y, y + 1.2, Z_ARM0 + 3.1, Z_ARM0 + 4.0))
    c = c.union(pad)

    # Manija: barra al frente, bajo el pulsador; sus postes libran los tornillos
    for sx in (-1, 1):
        c = c.union(box(xc + sx * (X_PO - 5.0), xc + sx * X_PO, Y_HDL0, Y_CF - T_BZ,
                        *Z_HDL))
    c = c.union(box(xc - X_PO, xc + X_PO, Y_HDL0, Y_HDL0 + 4.0, *Z_HDL))
    return c


def make_fan(xc):
    """Ventilador comercial de referencia (un rotor, soportes a la salida)."""
    y0, y1 = Y_F0, Y_F1
    f = box(xc - F / 2, xc + F / 2, y0, y1, ZC - F / 2, ZC + F / 2)
    f = f.cut(cyl_y(xc, ZC, F - 2, y0 + 1.5, y1 - 1.5))
    f = f.cut(cyl_y(xc, ZC, F - 4, y0 - 1, y1 + 1))
    a, b2 = y0, y1 - 2
    f = f.union(cyl_y(xc, ZC, F * 0.45, a + 1, b2 - 1))
    yc = (a + b2) / 2
    for k in range(7):
        bl = box(xc - 0.6, xc + 0.6, a + 3, b2 - 3, ZC + F * 0.2, ZC + F / 2 - 2.5)
        bl = bl.rotate((xc, yc, 0), (xc, yc, 1), 30)
        f = f.union(bl.rotate((xc, 0, ZC), (xc, 1, ZC), k * 360 / 7 + 10))
    ys = y1 - 1
    f = f.union(cyl_y(xc, ZC, F * 0.45, ys - 1, ys + 1))
    for k in range(4):
        st = box(xc - 0.8, xc + 0.8, ys - 1, ys + 1, ZC, ZC + F / 2 - 0.5)
        f = f.union(st.rotate((xc, 0, ZC), (xc, 1, ZC), 45 + k * 90))
    for sx in (-1, 1):
        for sz in (-1, 1):
            f = f.cut(cyl_y(xc + sx * HOLE / 2, ZC + sz * HOLE / 2, FAN_HOLE_D,
                            y0 - 1, y1 + 1))
    if TV:
        # Esquinas abiertas entre la pestaña frontal y la trasera, como en el
        # marco con pestañas (supuesto: verificar en el plano)
        f = f.cut(box(xc - F / 2 - 1, xc + F / 2 + 1, y0 + FL_T, y1 - FL_T,
                      ZC - F / 2 - 1, ZC + F / 2 + 1)
                  .cut(cyl_y(xc, ZC, F - 0.6, y0 + FL_T - 1, y1 - FL_T + 1)))
    return f


def make_fan_screws(xc):
    """4 tornillos de ventilador por el frente, a los agujeros del ventilador
    (comerciales): M4 x 10 de cabeza redonda con TORNILLO_VENT, si no el
    autorroscante genérico."""
    y = Y_CF - T_BZ
    if TV:
        return [pan_head_y(xc + sx * HOLE / 2, ZC + sz * HOLE / 2, SC_DK, SC_K, y).union(
                cyl_y(xc + sx * HOLE / 2, ZC + sz * HOLE / 2, 4.0, y, y + SC_L))
                for sz in (1, -1) for sx in (-1, 1)]
    return [cyl_y(xc + sx * HOLE / 2, ZC + sz * HOLE / 2, 7.0, y - 2.5, y).union(
            cyl_y(xc + sx * HOLE / 2, ZC + sz * HOLE / 2, 4.0, y, y + 10.0))
            for sz in (1, -1) for sx in (-1, 1)]


def make_fan_nuts(xc):
    """4 tuercas M4 (DIN 934) detrás de la pestaña frontal del ventilador."""
    if not TV:
        return []
    y = Y_CF + FL_T
    return [hex_y(xc + sx * HOLE / 2, ZC + sz * HOLE / 2, NUT_S, y, y + NUT_M).cut(
            cyl_y(xc + sx * HOLE / 2, ZC + sz * HOLE / 2, 4.0, y - 1, y + NUT_M + 1))
            for sz in (1, -1) for sx in (-1, 1)]


def lead_points(xc):
    """Cable del ventilador: sale por debajo del marco, junto a la esquina de
    salida, baja a la quilla, corre hacia el frente y vuelve al conector."""
    kx0, kx1 = keel_x(xc)
    xl = kx1 - KT - 1.9
    xr = sum(receptacle_x(xc)) / 2
    zl, zr = KZ0 + 3.0, KZ0 + 0.5 + RC_H / 2
    yr = Y_KR - RC_L - 3.0
    return [(xl, Y_F1 - 3.0, ZC - F / 2), (xl, Y_F1 - 3.0, zl), (xl, yr, zl),
            (xr, yr, zl), (xr, yr, zr), (xr, Y_KR - RC_L, zr)]


def make_lead(xc):
    pts = lead_points(xc)
    segs = []
    for k, (p0, p1) in enumerate(zip(pts, pts[1:])):
        s = cyl_seg(p0, p1, LEAD_D)
        if k < len(pts) - 2:
            s = s.union(ball(p1, LEAD_D))
        segs.append(s)
    return union_all(segs)


def lead_length(xc):
    pts = lead_points(xc)
    return sum(cq.Vector(*b).sub(cq.Vector(*a)).Length for a, b in zip(pts, pts[1:]))


# --------------------------------------------------------------------------
# 4. Referencias: disipador de 85 mm y, en el Ensamblaje OE, protector y
#    pared de la lámina frontal (simplificados)
# --------------------------------------------------------------------------
def make_heatsink_ref(lid=True):
    """Disipador simplificado (sin radios en la raíz de las aletas). Con
    lid=False, sin el shroud o protector, que va aparte."""
    hs = box(0, W, 0, L_HS, -BASE_T, 0)
    hs = hs.union(box(0, RAIL_W, 0, L_HS, 0, H_T))
    hs = hs.union(box(W - RAIL_W, W, 0, L_HS, 0, H_T))
    inner = X_IN[1] - X_IN[0]
    g0 = DD.get("FIN_GAP0")                  # luz de la placa extrema a la primera aleta
    if g0 is None:                           # aletas repartidas con luces iguales
        n = int(round((inner - (FIN_PITCH - FIN_T)) / FIN_PITCH))
        gap = (inner - n * FIN_T) / (n + 1)
        xs = [X_IN[0] + gap + i * (FIN_T + gap) for i in range(n)]
    else:                                    # aletas al paso, desde g0
        n = int(round((inner - 2 * g0 - FIN_T) / FIN_PITCH)) + 1
        xs = [X_IN[0] + g0 + i * FIN_PITCH for i in range(n)]
    for x in xs:
        hs = hs.union(box(x, x + FIN_T, 0, L_HS, 0, H_T))
    if lid:
        hs = hs.union(make_lid_ref())
    for x, z in MOUNT:                       # rosca M4 en la punta del riel
        hs = hs.cut(cyl_y(x, z, 4.0, -1, 12))
    if FIJ == "platinas":                    # rosca M4 en las caras de las placas extremas
        for s, xf in PL_SIDES:
            for y in PL_HS_Y:
                hs = hs.cut(cyl_x(y, PL_ZC, 4.0, xf + s, xf - s * HS_TAP))
    return hs


def make_lid_ref():
    """Shroud o protector sobre las puntas de las aletas (solo la tapa)."""
    return box(0, W, 0, L_HS, H_T, H_T + LID_T)


def make_wall_ref():
    """Pared de la lámina frontal bajo la boca, del lado de la base."""
    return box(*DD["WALL_BOX"]) if "WALL_BOX" in DD else None


def location():
    """Ubicación del modelo en el ensamble del usuario (X -> -z, Y -> x, Z -> -y)."""
    if DD["LOC"] is None:
        return cq.Location()
    x0, y0, z0 = DD["LOC"]
    t = gp_Trsf()
    t.SetValues(0, 1, 0, x0,
                0, 0, -1, y0,
                -1, 0, 0, z0)
    return cq.Location(t)


# --------------------------------------------------------------------------
FAN_NAME = REF
COL = dict(hs=cq.Color(0.75, 0.77, 0.8, 0.6), car=cq.Color(0.3, 0.3, 0.33),
           por=cq.Color(0.16, 0.16, 0.18), gk=cq.Color(0.05, 0.05, 0.05),
           fan=cq.Color(0.4, 0.4, 0.45), brd=cq.Color(0.1, 0.45, 0.2),
           hdr=cq.Color(0.95, 0.95, 0.92), rc=cq.Color(1, 0.85, 0.3),
           lead=cq.Color(0.85, 0.15, 0.1), sc=cq.Color(0.75, 0.75, 0.78),
           lid=cq.Color(0.75, 0.25, 0.22, 0.6), wall=cq.Color(0.3, 0.5, 0.8, 0.6),
           pl=cq.Color(0.8, 0.82, 0.86), ins=cq.Color(0.8, 0.65, 0.3))
HS_NAME = "ref_disipador_85mm" if DIS == "ref85" else "ref_disipador_superior_V1"


def carrier_assembly(i, xc, name=None):
    """Portaventilador con su ventilador: el repuesto que se cambia en campo."""
    t = i + 1
    a = cq.Assembly(name=name or f"portaventilador_con_ventilador_{t}")
    a.add(make_carrier(xc), name=f"portaventilador_{t}", color=COL["por"])
    a.add(make_fan(xc), name=f"ventilador_{FAN_NAME}_{t}_ref", color=COL["fan"])
    a.add(make_receptacle(xc), name=f"conector_portaventilador_{t}_ref", color=COL["rc"])
    a.add(make_lead(xc), name=f"cable_ventilador_{t}_ref", color=COL["lead"])
    sn = "tornillo_ventilador_M4x10" if TV else "tornillo_ventilador"
    for k, s in enumerate(make_fan_screws(xc)):
        a.add(s, name=f"{sn}_{4 * i + k + 1}", color=COL["sc"])
    for k, s in enumerate(make_fan_nuts(xc)):
        a.add(s, name=f"tuerca_M4_{4 * i + k + 1}", color=COL["sc"])
    return a


def arm_strain():
    """Deformación del brazo de la traba (viga en voladizo, carga en el
    pulsador): al liberar el diente y en el tope contra la manija."""
    L = (Y_F1 - 4.0) - (Y_PAD0 + Y_PAD1) / 2            # anclaje a pulsador
    xt = (Y_F1 - 4.0) - Y_T0                            # anclaje a diente
    ratio = xt ** 2 * (3 * L - xt) / (2 * L ** 3)       # flecha diente / pulsador
    need = TOOTH_H - (Z_SLOT - Z_ARM1) + 0.3            # bajar el diente para soltar
    stop = Z_ARM0 - Z_HDL[1]                            # tope: el pulsador toca la manija
    eps = lambda d: 3 * ARM_T * d / (2 * L ** 2) * 100  # % de deformación
    ins = 3 * ARM_T * (need - 0.3) / (2 * xt ** 2) * 100  # al entrar (carga en el diente)
    return dict(L=L, xt=xt, need_tip=need / ratio, stop=stop, release=stop * ratio,
                need=need, eps_rel=eps(need / ratio), eps_stop=eps(stop), eps_ins=ins)


def main():
    os.makedirs(OUT, exist_ok=True)
    if DD["Z_WALL"] is not None and Z_BOT < DD["Z_WALL"] + LUZ_PARED - 1e-6:
        sys.exit(f"La carcasa (Z {Z_BOT:.1f}) no le deja {LUZ_PARED} mm a la pared")
    housing = make_housing()
    gasket = make_outlet_gasket() if EMP else None
    sep = DD["LOC"] is not None          # en el ensamble del usuario, el protector va aparte
    hs = make_heatsink_ref(lid=not sep)
    lid = make_lid_ref() if sep else None
    wall = make_wall_ref()
    hs_all = hs.union(lid) if sep else hs
    board = make_board()
    headers = [make_header(xc) for xc in XC]
    ctrl = make_ctrl_header()
    mscrews = make_mount_screws()
    bscrews = make_board_screws()
    board_asm = union_all([board, ctrl] + headers)
    carriers = [make_carrier(xc) for xc in XC]
    fans = [make_fan(xc) for xc in XC]
    fgks = [make_fan_gasket(xc) for xc in XC] if EMP else []
    recs = [make_receptacle(xc) for xc in XC]
    leads = [make_lead(xc) for xc in XC]
    fscrews = [make_fan_screws(xc) for xc in XC]
    fnuts = [make_fan_nuts(xc) for xc in XC]
    plats = [make_platina(s, xf) for s, xf in PL_SIDES] if FIJ == "platinas" else []
    cscrews = make_csk_screws() if plats else []
    tscrews = make_thumb_screws() if plats else []
    inserts = make_inserts() if plats else []

    parts = {
        "01_carcasa": housing,
        "02_portaventilador": carriers[0],
    }
    if EMP:
        parts["03_empaque_ventilador"] = fgks[0]
        parts["04_empaque_salida"] = gasket
    if plats:
        parts["06_platina_lateral"] = plats[0]
    for name, wp in parts.items():
        cq.exporters.export(wp, os.path.join(OUT, f"{name}.step"))
    cq.exporters.export(board_asm, os.path.join(OUT, "05_tarjeta_ventiladores_ref.step"))
    carrier_assembly(0, XC[0], "portaventilador_con_ventilador").save(
        os.path.join(OUT, "10_portaventilador_con_ventilador_repuesto.step"))

    asm = cq.Assembly(name=BASE, loc=location())
    asm.add(hs, name=HS_NAME, color=COL["hs"])
    if lid is not None:
        asm.add(lid, name="ref_protector_disipador", color=COL["lid"])
    if wall is not None:
        asm.add(wall, name="ref_pared_lamina_frontal", color=COL["wall"])
    asm.add(housing, name="carcasa", color=COL["car"])
    if gasket is not None:
        asm.add(gasket, name="empaque_salida", color=COL["gk"])
    asm.add(board, name="tarjeta_ventiladores_ref", color=COL["brd"])
    asm.add(ctrl, name="conector_controlador_ref", color=COL["hdr"])
    for k, s in enumerate(mscrews):
        asm.add(s, name=f"tornillo_M4x20_{k + 1}", color=COL["sc"])
    for k, p in enumerate(plats):
        asm.add(p, name=f"platina_lateral_{k + 1}", color=COL["pl"])
    for k, (_, _, s) in enumerate(cscrews):
        asm.add(s, name=f"tornillo_avellanado_M4x10_{k + 1}", color=COL["sc"])
    for k, s in enumerate(tscrews):
        asm.add(s, name=f"tornillo_moleteado_M4x8_{k + 1}", color=COL["sc"])
    for k, s in enumerate(inserts):
        asm.add(s, name=f"inserto_M4_{k + 1}", color=COL["ins"])
    for k, s in enumerate(bscrews):
        asm.add(s, name=f"tornillo_PT_3x8_{k + 1}", color=COL["sc"])
    for i, xc in enumerate(XC):
        if fgks:
            asm.add(fgks[i], name=f"empaque_ventilador_{i + 1}", color=COL["gk"])
        asm.add(headers[i], name=f"conector_tarjeta_{i + 1}_ref", color=COL["hdr"])
        asm.add(carrier_assembly(i, xc))
    asm.save(MAIN_STEP)

    keep = set(parts) | {"05_tarjeta_ventiladores_ref",
                         "10_portaventilador_con_ventilador_repuesto"}
    for fn in sorted(os.listdir(OUT)):
        if fn.endswith(".step") and fn[:-5] not in keep:
            os.remove(os.path.join(OUT, fn))
            print(f"  borrado (versión anterior): {fn}")

    st = arm_strain()
    print(f"Salida: {MAIN_STEP}")
    print(f"  Piezas: {OUT}")
    print(f"  Disipador: {DD['nombre']} ({W:.0f} mm, boca de "
          f"{X_IN[1] - X_IN[0]:.0f} x {H_T:.0f} mm)")
    print(f"  Ventiladores: {N} x {REF} ({CATALOGO[REF]['desc']}, "
          f"{int(F)}x{int(F)}x{FD:g} mm), uno por portaventilador, paso {P:.1f} mm")
    print(f"  Carcasa: {W + 2 * X_PAD:.0f} x {Y_OUT - Y_HF:.1f} x {Z_TOP - Z_BOT:.1f} mm "
          f"(Z {Z_BOT:.1f} ... {Z_TOP:.1f}); con manijas, fondo "
          f"{Y_OUT - Y_HDL0:.1f} mm")
    if DD["LOC"] is not None:
        print(f"  En el ensamble: eje de los ventiladores a {ZC:.1f} mm de la raíz "
              f"de las aletas ({ZC - H_T / 2:+.1f} mm del centro de la boca)")
        print(f"  Luz de la carcasa a la pared de la lámina frontal: "
              f"{Z_BOT - DD['Z_WALL']:.1f} mm; al plano del poste: "
              f"{DD['Z_POLE'] - Z_TOP:.1f} mm")
        print(f"  Respecto al fondo de la caja: cara frontal de la carcasa "
              f"{Y_HF - DD['Y_BOTTOM']:+.1f} mm, manijas {Y_HDL0 - DD['Y_BOTTOM']:+.1f} mm "
              f"(negativo = por debajo)")
    if DD["Z_WALL"] is not None and EMP:
        zg = DD["Z_WALL"] if FIJ == "platinas" else -4.0
        print(f"  Cara de entrada del disipador: la tapan la lámina frontal (Z {-BASE_T:.1f} "
              f"... {DD['Z_WALL']:.1f}), el empaque de salida (Z {zg:.1f} ... "
              f"{H_T + LID_T:.1f}) y la carcasa (Z {Z_BOT:.1f} ... {Z_TOP:.1f}, "
              f"{Z_TOP - H_T - LID_T:.1f} mm más allá del protector; X {-X_PAD:.1f} ... "
              f"{W + X_PAD:.1f})")
    elif DD["Z_WALL"] is not None:
        print(f"  Cara de entrada del disipador: la tapan la lámina frontal (Z {-BASE_T:.1f} "
              f"... {DD['Z_WALL']:.1f}) y la carcasa (Z {Z_BOT:.1f} ... {Z_TOP:.1f}, "
              f"{Z_TOP - H_T - LID_T:.1f} mm más allá del protector; X {-X_PAD:.1f} ... "
              f"{W + X_PAD:.1f}), que asienta directo en la base, las placas extremas "
              f"y el borde del protector, sin empaque (alivio de {ALIVIO:g} mm desde "
              f"{ALIVIO:g} mm antes de la cara exterior del protector)")
    if not EMP:
        print(f"  Sin empaques. Apoyos rígidos del portaventilador: collar de "
              f"{COLLAR[1]:g} mm en la boca y banda de {BANDA[1]:g} mm junto a la "
              f"mampara ({BANDA[0]:g} mm por lado), anclaje del brazo en su ranura "
              f"({SLOT_BANDA:g} mm por lado), quilla en su ranura (0.3 mm por lado), "
              f"frente contra la carcasa y diente en el labio ({Y_T0 - Y_HF - LIP:.1f} mm "
              f"de juego); luz del ventilador a la mampara {GK_T:g} mm")
    if plats:
        print(f"  Fijación: 2 platinas de aluminio de 1/8\" x 3/4\" x "
              f"{PL_Y[1] - PL_Y[0]:.0f} mm, una en cada extremo (centro a Z {PL_ZC:g}); "
              f"por platina, 2 avellanados M4 x 10 a la placa extrema (Y {PL_HS_Y[0]:g} "
              f"y {PL_HS_Y[1]:g}, rosca de {HS_TAP:g} mm) y 2 moleteados M4 x 8 a "
              f"insertos de la carcasa (Y {PL_MOD_Y[0]:g} y {PL_MOD_Y[1]:g}); ranuras: "
              f"el módulo baja {PL_DOWN:g} mm y sube {PL_UP:g} mm")
    if TV:
        print(f"  Tornillos del ventilador: 4 M4 x {SC_L:g} de cabeza redonda por "
              f"ventilador, por el frente de {T_BZ:g} mm, con tuerca M4 DIN 934 detrás "
              f"de la pestaña frontal del ventilador (supuesta de {FL_T:g} mm: verificar "
              f"en el plano); la rosca sale "
              f"{(Y_CF - T_BZ + SC_L) - (Y_CF + FL_T + NUT_M):.1f} mm de la tuerca. Con "
              f"M4 x {SC_L:g}, la pestaña puede medir hasta {SC_L - T_BZ - NUT_M:.1f} mm")
    cb = carriers[0].val().BoundingBox()
    print(f"  Portaventilador: {cb.xlen:.1f} x {cb.ylen:.1f} x {cb.zlen:.1f} mm "
          f"(ancho x fondo x alto, con manija y pulsador)")
    print(f"  Traba: brazo {st['L']:.1f} mm al pulsador, diente a {st['xt']:.1f} mm; "
          f"soltar = pulsador {st['need_tip']:.2f} mm ({st['eps_rel']:.2f} %), "
          f"tope {st['stop']:.1f} mm ({st['eps_stop']:.2f} %, diente baja "
          f"{st['release']:.2f} de {st['need']:.2f} mm); al entrar {st['eps_ins']:.2f} %")
    print(f"  Cable del ventilador dentro del portaventilador: {lead_length(XC[0]):.0f} mm")
    for name, wp in parts.items():
        v = wp.val()
        bb = v.BoundingBox()
        ns = wp.solids().size()
        if ns != 1:
            print(f"  AVISO {name}: {ns} solidos separados (deberia ser 1)")
        print(f"  {name:24s} valido={v.isValid()} vol={v.Volume()/1000:7.1f} cm3 "
              f"bbox={bb.xlen:.1f} x {bb.ylen:.1f} x {bb.zlen:.1f} mm")

    # ---------------------------------------------------------------- revisión
    all_fscrews = union_all([s for ss in fscrews for s in ss])
    all_fnuts = union_all([s for ss in fnuts for s in ss]) if TV else None
    checks = [("carcasa/disipador", housing, hs_all),
              ("tarjeta+conectores/carcasa", board_asm, housing)]
    if gasket is not None:
        checks += [("carcasa/empaque_salida", housing, gasket),
                   ("empaque_salida/disipador", gasket, hs_all)]
    if wall is not None:
        checks += [("carcasa/pared", housing, wall),
                   ("tarjeta+conectores/pared", board_asm, wall),
                   ("tornillos_tarjeta/pared", union_all(bscrews), wall)]
        if gasket is not None:
            checks.append(("empaque_salida/pared", gasket, wall))
    for k, sc in enumerate(mscrews):
        x, z = MOUNT[k]
        checks += [(f"tornillo_M4_{k+1}/carcasa", sc, housing),
                   (f"tornillo_M4_{k+1}/disipador", sc, hs_all)]
        if gasket is not None:
            checks.append((f"tornillo_M4_{k+1}/empaque", sc, gasket))
        ring = cyl_y(x, z, 6.0, 0.5, Y_SEAT + 19.5).cut(cyl_y(x, z, 4.2, 0, 30))
        mat = ring.intersect(hs).val().Volume() / ring.val().Volume()
        if mat < 0.97:
            print(f"  AVISO tornillo_M4_{k+1}: solo {mat:.0%} de material en el riel")
    if plats:
        all_pl, all_ins = union_all(plats), union_all(inserts)
        for k, p in enumerate(plats):
            checks += [(f"platina_{k+1}/disipador", p, hs_all),
                       (f"platina_{k+1}/carcasa", p, housing)]
            if gasket is not None:
                checks.append((f"platina_{k+1}/empaque_salida", p, gasket))
            if wall is not None:
                checks.append((f"platina_{k+1}/pared", p, wall))
            # El módulo sube entre las platinas: cada platina, prolongada
            # hacia abajo, no toca la carcasa
            bb = p.val().BoundingBox()
            checks.append((f"montaje_modulo_por_debajo/platina_{k+1}",
                           box(bb.xmin, bb.xmax, Y_HF - 200, bb.ymax, bb.zmin, bb.zmax),
                           housing))
        for k, (s, y, sc) in enumerate(cscrews):
            checks += [(f"tornillo_avellanado_{k+1}/platinas", sc, all_pl),
                       (f"tornillo_avellanado_{k+1}/disipador", sc, hs_all),
                       (f"tornillo_avellanado_{k+1}/carcasa", sc, housing)]
            xf = 0.0 if s < 0 else W
            ring = cyl_x(y, PL_ZC, 6.0, xf, xf - s * (HS_TAP + 1.5)).cut(
                cyl_x(y, PL_ZC, 4.2, xf + s, xf - s * 20))
            mat = ring.intersect(hs).val().Volume() / ring.val().Volume()
            if mat < 0.97:
                print(f"  AVISO tornillo_avellanado_{k+1}: solo {mat:.0%} de material "
                      f"en la placa extrema")
        for k, sc in enumerate(tscrews):
            checks += [(f"tornillo_moleteado_{k+1}/platinas", sc, all_pl),
                       (f"tornillo_moleteado_{k+1}/carcasa", sc, housing),
                       (f"tornillo_moleteado_{k+1}/insertos", sc, all_ins),
                       (f"tornillo_moleteado_{k+1}/disipador", sc, hs_all)]
        for k, ins in enumerate(inserts):
            checks.append((f"inserto_{k+1}/carcasa", ins, housing))
            s, xf = PL_SIDES[k // len(PL_MOD_Y)]
            y = PL_MOD_Y[k % len(PL_MOD_Y)]
            ring = cyl_x(y, PL_ZC, INS_D + 5.0, xf, xf - s * (INS_L + 0.8)).cut(
                cyl_x(y, PL_ZC, INS_D + 0.2, xf + s, xf - s * 20))
            mat = ring.intersect(housing).val().Volume() / ring.val().Volume()
            if mat < 0.97:
                print(f"  AVISO inserto_{k+1}: solo {mat:.0%} de material alrededor")
    for k, sc in enumerate(bscrews):
        checks += [(f"tornillo_PT_{k+1}/carcasa", sc, housing),
                   (f"tornillo_PT_{k+1}/tarjeta+conectores", sc, board_asm)]
        x = X_PT[k]
        ring = cyl_z(x, Y_PTS, 5.0, Z_PCB1 + 0.5, Z_PCB0 + 8.0).cut(
            cyl_z(x, Y_PTS, 2.6, Z_PCB0 - 1, Z_PCB0 + 9))
        mat = ring.intersect(housing).val().Volume() / ring.val().Volume()
        if mat < 0.97:
            print(f"  AVISO tornillo_PT_{k+1}: solo {mat:.0%} de material en el tetón")
    # La tarjeta entra por debajo sin tocar la carcasa
    env = union_all([box(X_CH[0] + 0.5, X_CH[1] - 0.5, Y_CH0 + 0.2, Y_CH1 - 0.3,
                         Z_BOT - 40, Z_PCB1),
                     box(X_CH[0] + 1.5, X_CH[0] + 17.5, Y_CH0 + 2.0, Y_CH0 + 12.0,
                         Z_BOT - 40, Z_PCB1 + 8.0)]
                    + [box(*receptacle_x(xc), Y_CH0 + 0.2, Y_CH0 + 0.2 + HD_L,
                           Z_BOT - 40, Z_PCB1 + RC_H) for xc in XC])
    checks.append(("montaje_tarjeta_por_debajo", env, housing))

    for i, xc in enumerate(XC):
        t = i + 1
        car, fan, rc, ld = carriers[i], fans[i], recs[i], leads[i]
        fs = union_all(fscrews[i])
        kx0, kx1 = keel_x(xc)
        checks += [(f"carcasa/portaventilador_{t}", housing, car),
                   (f"carcasa/ventilador_{t}", housing, fan),
                   (f"carcasa/conector_portaventilador_{t}", housing, rc),
                   (f"carcasa/tornillos_ventilador_{t}", housing, fs),
                   (f"portaventilador_{t}/ventilador_{t}", car, fan),
                   (f"portaventilador_{t}/tornillos_ventilador", car, fs),
                   (f"portaventilador_{t}/conector", car, rc),
                   (f"portaventilador_{t}/tarjeta+conectores", car, board_asm),
                   (f"ventilador_{t}/tornillos", fan, fs),
                   (f"conector_{t}/tarjeta+conectores", rc, board_asm),
                   (f"cable_{t}/portaventilador", ld, car),
                   (f"cable_{t}/ventilador", ld, fan),
                   (f"cable_{t}/conector", ld, rc),
                   (f"cable_{t}/carcasa", ld, housing),
                   (f"cable_{t}/tarjeta+conectores", ld, board_asm),
                   (f"cable_{t}/tornillos_ventilador", ld, all_fscrews),
                   (f"cable_{t}/paso_de_aire", ld,
                    box(xc - F / 2, xc + F / 2, Y_F0, Y_F1, ZC - F / 2 + 0.05, ZC + F / 2))]
        if TV:
            nt = union_all(fnuts[i])
            checks += [(f"carcasa/tuercas_{t}", housing, nt),
                       (f"portaventilador_{t}/tuercas", car, nt),
                       (f"ventilador_{t}/tuercas", fan, nt),
                       (f"cable_{t}/tuercas", ld, all_fnuts)]
            # Cada tuerca entra de lado, por su ranura, hasta su agujero
            path = union_all([box(xc + sx * HOLE / 2, xc + sx * (S + 3),
                                  Y_CF + FL_T, Y_CF + FL_T + NUT_M,
                                  ZC + sz * HOLE / 2 - NUT_S / 2,
                                  ZC + sz * HOLE / 2 + NUT_S / 2)
                              for sz in (1, -1) for sx in (-1, 1)])
            checks += [(f"entrada_tuercas_{t}/portaventilador", path, car),
                       (f"entrada_tuercas_{t}/ventilador", path, fan),
                       (f"entrada_tuercas_{t}/cable", path, ld)]
        if fgks:
            gk = fgks[i]
            checks += [(f"empaque_{t}/carcasa", gk, housing),
                       (f"empaque_{t}/ventilador_{t}", gk, fan),
                       (f"empaque_{t}/portaventilador_{t}", gk, car)]
        if i + 1 < N:
            checks.append((f"portaventilador_{t}/portaventilador_{t+1}",
                           car, carriers[i + 1]))
        # Entra y sale por el frente: lo que va dentro del alojamiento, barrido
        # hacia afuera, con el brazo bajado lo justo para pasar el labio
        dz = -(TOOTH_H - (Z_SLOT - Z_ARM1) + 0.05)
        sweep = union_all([
            box(xc - S, xc + S, Y_CF - 150, Y_F1, ZC - S, ZC + S),
            box(kx0, kx1, Y_CF - 150, Y_KR, KZ0, KZ1),
            box(xc - ARM_W / 2, xc + ARM_W / 2, Y_CF - 150, Y_F1, ZC + S, Z_ARM1 + dz),
            tooth(xc, dz).union(box(xc - ARM_W / 2, xc + ARM_W / 2, Y_T0 - 150, Y_T0 + 6,
                                    Z_ARM1 + dz - 0.01, Z_ARM1 + TOOTH_H + dz))])
        if COLLAR:
            co, cl = COLLAR
            sweep = sweep.union(
                box(xc - S - co, xc + S + co, Y_CF - 150, Y_CF + cl, ZC - S - co, ZC + S + co)
                .cut(box(xc - SLOT_W, xc + SLOT_W, Y_CF - 151, Y_CF + cl + 1,
                         ZC + S - 0.01, ZC + S + co + 1)))
        checks.append((f"montaje_portaventilador_{t}_por_el_frente", sweep, housing))
        if wall is not None:
            checks += [(f"portaventilador_{t}/pared", car, wall),
                       (f"montaje_portaventilador_{t}/pared", sweep, wall)]
        # El conector llega derecho a su par de la tarjeta
        checks.append((f"acople_conector_{t}",
                       box(*receptacle_x(xc), Y_KR - 150, Y_KR, KZ0 + 0.5,
                           KZ0 + 0.5 + RC_H), housing))
        # Retención: si el portaventilador sale 0.5 mm, el diente choca con el labio
        hit = tooth(xc).translate((0, -0.5, 0)).intersect(housing).val().Volume()
        if hit < 0.5:
            print(f"  AVISO portaventilador_{t}: el diente no queda retenido ({hit:.2f} mm3)")
    bad = 0
    for nm, a, b in checks:
        v = a.intersect(b).val().Volume()
        if v > 0.01:
            # Se repite con tolerancia difusa: descarta fallas del booleano
            # cuando dos piezas solo se tocan (p. ej., el cable en la cara
            # del conector)
            v = min(v, a.intersect(b, tol=1e-4).val().Volume())
        if v > 0.01:
            bad += 1
            print(f"  INTERFERENCIA {nm}: {v:.3f} mm3")
    print(f"  {len(checks)} pares revisados, {bad} con interferencia")


if __name__ == "__main__":
    main()
