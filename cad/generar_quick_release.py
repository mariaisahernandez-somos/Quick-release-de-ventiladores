"""
F58-HS - Quick release del módulo completo de ventiladores (concepto B)
=======================================================================

Cambios frente al concepto A (revisión del 10-dic-2026):
  1. Salida de aire unificada: un solo pleno de 430 mm hacia las aletas.
  2. 5 ventiladores de 40 mm (paso 86 mm).
  3. El quick release es del módulo completo (carcasa + ventiladores +
     pleno), no de cada ventilador.
  4. El módulo se sujeta por los extremos laterales: dos receptores fijos
     atornillados a los lados del disipador, con riel, traba de clic y,
     en el derecho, el conector blind-mate.

Antirretorno (revisión del 11-dic-2026, tarde): los ventiladores comerciales
evaluados (Sanyo Denki 9WPA0612P4G001, Delta PFC0612DE-F00 y Delta
QFR0812UHEVN9) no son contrarrotantes, así que cada posición lleva DOS
ventiladores iguales en serie, separados por un empaque. Si uno se detiene,
el otro sigue empujando hacia el pleno y el aire de los demás no se devuelve.
No hay aletas ni otras piezas móviles en el flujo: nada que se atasque y
ninguna pérdida de presión adicional. Con contrarrotantes (modo numérico,
ver «Uso») cada posición lleva un solo ventilador.

Carcasa en dos piezas: la tapa frontal (rejillas y manijas) y el cuerpo
(alojamientos, mampara, pleno, rieles, trabas y canal de cables). Los
ventiladores entran por el frente del cuerpo y la tapa los aprieta contra un
empaque antivibración comercial en la mampara, que además sella la salida de
cada ventilador contra el pleno. El pleno queda entero en una sola pieza, sin
uniones por donde se fugue el aire.

Cableado: una tarjeta de ventiladores (circuito impreso en L) va en un canal
bajo los alojamientos, con un conector polarizado por ventilador y el conector
blind-mate en el extremo derecho. El cable de cada ventilador corre por una
ranura en la esquina inferior derecha de su alojamiento, fuera del aire.
La ranura es además el poka-yoke de orientación: si el ventilador se pone al
revés, su cable no cae en la ranura y el ventilador no entra.

Sistema de coordenadas (mm):
  X = a lo largo del lado de los SFP (0 ... 430)
  Y = dirección del aire (+Y entra a las aletas). Boca del túnel en Y = 0.
  Z = vertical. Cara superior de la lámina de aluminio en Z = 0.

Uso:
  python3 generar_quick_release.py 9WPA0612P4G001   # 5 posiciones x 2 de 60x60x25
  python3 generar_quick_release.py PFC0612DE-F00    # 5 posiciones x 2 de 60x60x38
  python3 generar_quick_release.py QFR0812UHEVN9    # 4 posiciones x 2 de 80x80x38
  python3 generar_quick_release.py 9WPA0612P4G001 sin_antirretorno
                                  # 5 posiciones x 1, sin antirretorno (igual
                                  # con las otras dos referencias)
  python3 generar_quick_release.py 60 5             # 5 contrarrotantes de 60 mm
  python3 generar_quick_release.py 60 5 25          # 5 estándar de 25 mm de fondo
                                                    # (sin antirretorno)
  Sin argumentos genera el 9WPA0612P4G001. QR_STEP_DIR cambia la carpeta de
  salida (por defecto, cad/step).
"""

import os
import sys

import cadquery as cq

# --------------------------------------------------------------------------
# Parámetros
# --------------------------------------------------------------------------
# Ventiladores comerciales evaluados: 12 V, PWM de 4 hilos con tacómetro.
# F = lado, FD = fondo de un ventilador, N = posiciones en los 430 mm.
CATALOGO = {
    "9WPA0612P4G001": dict(F=60, FD=25.0, N=5, desc="Sanyo Denki San Ace 60W, IP68"),
    "PFC0612DE-F00": dict(F=60, FD=38.0, N=5, desc="Delta PFC"),
    "QFR0812UHEVN9": dict(F=80, FD=38.0, N=4, desc="Delta QFR"),
}
ARGS = sys.argv[1:]
if not ARGS or ARGS[0] in CATALOGO:
    REF = ARGS[0] if ARGS else "9WPA0612P4G001"
    F, FD, N = (float(CATALOGO[REF]["F"]), CATALOGO[REF]["FD"],
                CATALOGO[REF]["N"])
    CR = False
    # Ventiladores en serie por posición: 2 (antirretorno) o 1 (sin antirretorno)
    if len(ARGS) > 1 and ARGS[1] != "sin_antirretorno":
        sys.exit(f"Segundo argumento no reconocido: {ARGS[1]} "
                 "(el único válido es sin_antirretorno)")
    NF = 1 if len(ARGS) > 1 else 2
else:
    REF = None
    F = float(ARGS[0])                                  # lado del ventilador
    N = int(ARGS[1]) if len(ARGS) > 1 else 5            # número de posiciones
    # Fondo de los contrarrotantes comerciales (San Ace 40 CR, 60 CR, 80 CRH)
    FD_CR = {40: 56.0, 60: 76.0, 80: 80.0}
    CR = len(ARGS) <= 2
    FD = FD_CR.get(int(F), F) if CR else float(ARGS[2])
    NF = 1
HOLE = {40: 32.0, 60: 50.0, 80: 71.5}.get(int(F), F * 0.8)

W = 430.0                # ancho del disipador / módulo
H_T = 24.0               # alto de la boca del túnel
PLATE_T = 3.0            # espesor de la lámina (supuesto)
LID_T = 2.0              # espesor de la tapa de aletas (supuesto)
ZC = H_T / 2             # eje de los ventiladores = centro del túnel
P = W / N                # paso entre ventiladores
XC = [P * (i + 0.5) for i in range(N)]

HALF = F / 2 + 4         # semialto del módulo alrededor del ventilador
WALL = 5.5               # pared superior e inferior
Z_BOT = ZC - HALF - WALL
Z_TOP = ZC + HALF + WALL
FP = F / 2 + 0.5         # semiancho del alojamiento del ventilador

DIN = F / 2 + 1          # semialto del tramo recto del pleno

# Posiciones en Y, desde la salida hacia el frente
Y_OUT = -1.0             # cara de salida del módulo (empaque hasta Y = 0)
Y_TAP = -4.0             # fin de la transición
# Transición con paredes a ~30 grados como máximo (mínimo 23 mm)
L_TAPER = max(23.0, round(1.75 * (DIN + 0.5 - H_T / 2)))
Y_STR = Y_TAP - L_TAPER  # fin del tramo recto
L_STR = 6.0              # tramo recto corto: los chorros se juntan
Y_BH1 = Y_STR - L_STR
Y_BH0 = Y_BH1 - 2.0      # mampara: asiento del empaque de cada ventilador
GK_T = 2.0               # empaque antivibración comprimido (3 mm libre)
STACK = NF * FD + (NF - 1) * GK_T   # ventiladores (y empaque entre ellos)
Y_FAN1 = Y_BH0 - GK_T    # cara de salida del ventilador de atrás
Y_FAN0 = Y_FAN1 - STACK  # cara de entrada del ventilador del frente
Y_CI = Y_FAN0            # plano de unión tapa / cuerpo
T_COV = 3.0              # tapa frontal (placa con rejilla de dedos)


def fan_y(j):
    """Caras de entrada y salida del ventilador j (0 = el del frente)."""
    y0 = Y_FAN0 + j * (FD + GK_T)
    return y0, y0 + FD


Y_FR = Y_CI - T_COV      # cara frontal del módulo
PLN_X = (2.5, W - 2.5)   # ancho interior del pleno unificado

# Receptores laterales
R_W = 16.0               # ancho del receptor fuera del disipador
Y_RF = Y_FR - 1.5        # frente del receptor
TONGUE = {"L": (ZC - 9.5, ZC - 0.5), "R": (ZC + 3.5, ZC + 12.5)}  # poka-yoke
LATCH_Z = (Z_TOP - 12.0, Z_TOP - 5.0)
Y_CATCH = Y_FR + 4.5     # cara de enganche del diente

# Cableado: canal de la tarjeta bajo los alojamientos, abierto hacia la tapa
BW = 18.0                # fondo del canal desde la cara del cuerpo
Z_TR0 = Z_BOT + 1.2      # piso del canal
Z_TR1 = Z_BOT + 8.0      # techo del canal (1 mm bajo el piso del alojamiento)
PCB_T = 1.6
Z_PCB1 = Z_TR0 + PCB_T   # cara superior de la tarjeta
TAB_W = 14.0             # ancho de la pestaña de la tarjeta (extremo derecho)
HDR_H = 4.6              # alto del conector de cada ventilador sobre la tarjeta
LEAD_D = 2.2             # haz de cables de un ventilador
# Carriles de la ranura: los dos cables de una posición van uno sobre otro.
# El del ventilador de atrás (B) va al fondo, a la altura de siempre, y el
# del frente (A) encima, junto al costado de su ventilador. Así la ranura no
# se ensancha ni se hace más honda: conserva la pared contra el paso del
# blind-mate y el piso sobre la pestaña de la tarjeta.
LANE = [2.0, 2.0]        # cable j: distancia al costado del ventilador
LANE_Z = [2.7, 0.0] if NF == 2 else [0.0]   # cable j: altura sobre el carril de abajo
G_W = 3.5                # ancho de la ranura fuera del alojamiento
G_UP = 0.5 + max(LANE_Z)   # la ranura sube sobre el piso del alojamiento
# Conector blind-mate: en la pestaña de la tarjeta, al fondo del módulo
Y_PL1 = Y_BH0 - 3.0
Y_PL0 = Y_PL1 - 16.0
Z_PL0, Z_PL1 = Z_PCB1, Z_PCB1 + 8.0
PLUG = (W, W + 7, Y_PL0, Y_PL1, Z_PL0, Z_PL1)          # parte que sobresale
RECEP = (W + 0.3, W + 7.2, Y_PL1, Y_PL1 + 8.5, Z_PL0 - 0.3, Z_PL1 + 0.3)

STEP_DIR = os.environ.get("QR_STEP_DIR") or os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "step")
if REF:
    BASE = f"F58HS_QR_{int(F)}mm_{REF}" + ("" if NF > 1 else "_sin_antirretorno")
    MAIN_STEP = os.path.join(STEP_DIR, f"{BASE}.step")   # archivo principal
else:
    suffix = "" if CR else f"_e{int(FD)}"
    BASE = f"F58HS_QR_modulo_{int(F)}mm_x{N}{suffix}"
    MAIN_STEP = os.path.join(STEP_DIR, BASE, "00_ensamble_completo.step")
OUT = os.path.join(STEP_DIR, BASE)
os.makedirs(OUT, exist_ok=True)


def box(x0, x1, y0, y1, z0, z1):
    x0, x1 = sorted((x0, x1))
    return (cq.Workplane("XY")
            .box(x1 - x0, y1 - y0, z1 - z0, centered=False)
            .translate((x0, y0, z0)))


def cyl_y(x, z, d, y0, y1):
    return (cq.Workplane("XZ").center(x, z).circle(d / 2)
            .extrude(-(y1 - y0)).translate((0, y0, 0)))


def cyl_x(y, z, d, x0, x1):
    return (cq.Workplane("YZ").center(y, z).circle(d / 2)
            .extrude(x1 - x0).translate((x0, 0, 0)))


def cyl_z(x, y, d, z0, z1):
    return (cq.Workplane("XY").center(x, y).circle(d / 2)
            .extrude(z1 - z0).translate((0, 0, z0)))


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


def mx(xa, xb, side):
    """Coordenadas X para el lado izquierdo (tal cual) o derecho (espejo)."""
    return (xa, xb) if side == "L" else (W - xb, W - xa)


# --------------------------------------------------------------------------
# Unión tapa / cuerpo: tornillos autorroscantes para termoplástico (rosca de
# 30°, tipo EJOT PT® K30 / Delta PT® 30, d = 3 mm, cabeza Torx T10) desde el
# frente. La tapa es una placa de 3 mm, así que todos los tamaños usan el
# mismo tornillo corto. Roscan directo en un agujero piloto del cuerpo: sin
# tuercas ni insertos.
# Distribución: arriba y abajo en el extremo izquierdo, arriba y sobre el
# conector en el derecho, y uno entre cada par de ventiladores, alternando
# arriba y abajo. Los de abajo roscan en tetones dentro del canal de cables,
# que además sujetan la tarjeta.
# --------------------------------------------------------------------------
_MID = [P * (i + 1) for i in range(N - 1)]       # entre ventiladores
Z_JT = ZC + F / 2 + 5.0                          # fila superior
Z_SB = Z_BOT + 6.1                               # fila inferior (en tetones)
JOINT_SCREWS = [(7.0, Z_JT), (7.0, Z_SB), (W - 7.0, Z_JT), (W - 7.0, Z_BOT + 15.0)]
JOINT_SCREWS += [(x, Z_JT if i % 2 == 0 else Z_SB) for i, x in enumerate(_MID)]
BOSSES = [(x, z) for x, z in JOINT_SCREWS if z == Z_SB]
PILOT_D = 2.5                  # agujero piloto (0.8 d, termoplásticos rígidos)
SCREW_L = 12                   # PT 3 x 12
ENGAGE = SCREW_L - T_COV       # largo roscado en el cuerpo


# --------------------------------------------------------------------------
# 1. Carcasa del módulo (tapa + cuerpo, antes de partirla)
# --------------------------------------------------------------------------
def lead_relief(xc):
    """Ranura del cable: esquina inferior derecha del alojamiento."""
    return box(xc + FP - 0.5, xc + FP + G_W, Y_CI, Y_FAN1,
               ZC - FP - 3.5, ZC - FP + G_UP)


def make_housing():
    b = box(0, W, Y_FR, Y_STR, Z_BOT, Z_TOP)
    b = b.union(loft_y(Y_STR, (0, W, Z_BOT, Z_TOP),
                       Y_TAP, (0, W, -PLATE_T, H_T + LID_T)))
    b = b.union(box(0, W, Y_TAP, Y_OUT, -PLATE_T, H_T + LID_T))

    # Pleno unificado: tramo recto + transición a 430 x 24 mm
    b = b.cut(box(*PLN_X, Y_BH1, Y_STR + 0.01, ZC - DIN - 0.5, ZC + DIN + 0.5))
    b = b.cut(loft_y(Y_STR, (*PLN_X, ZC - DIN - 0.5, ZC + DIN + 0.5),
                     Y_TAP, (*PLN_X, 0, H_T)))
    b = b.cut(box(*PLN_X, Y_TAP - 0.01, Y_OUT + 0.1, 0, H_T))

    for i, xc in enumerate(XC):
        # Alojamiento del ventilador + empaque, abierto hacia la tapa
        b = b.cut(box(xc - FP, xc + FP, Y_CI, Y_BH0, ZC - FP, ZC + FP))
        # Rejilla de dedos en la tapa
        gd = F - 2
        b = b.cut(cyl_y(xc, ZC, gd, Y_FR - 1, Y_CI + 0.1))
        grid = None
        kg = int(gd / 2 / 7.6) + 1
        for k in range(-kg, kg + 1):
            for g in (box(xc - gd / 2, xc + gd / 2, Y_FR, Y_CI,
                          ZC + k * 7.6 - 0.8, ZC + k * 7.6 + 0.8),
                      box(xc + k * 7.6 - 0.8, xc + k * 7.6 + 0.8, Y_FR, Y_CI,
                          ZC - gd / 2, ZC + gd / 2)):
                grid = g if grid is None else grid.union(g)
        b = b.union(grid.intersect(cyl_y(xc, ZC, gd + 0.4, Y_FR, Y_CI)))
        # Mampara: salida redonda de cada ventilador hacia el pleno
        b = b.cut(cyl_y(xc, ZC, F - 2.5, Y_BH0 - 0.1, Y_BH1 + 0.1))
        # Número de posición en la tapa
        num = (cq.Workplane("XZ", origin=(0, Y_FR, 0))
               .text(str(i + 1), 7, -0.6, halign="center",
                     valign="center", kind="bold")
               .translate((xc + F / 2 + 8, 0, ZC + 12)))
        b = b.cut(num)
        # Ranura del cable del ventilador
        b = b.cut(lead_relief(xc))

    # Vaciado entre ventiladores: abierto hacia la tapa, paredes de 2.5 mm,
    # con tetón alrededor de los tornillos de arriba
    for i, x in enumerate(_MID):
        core = box(x - P / 2 + FP + 2.5, x + P / 2 - FP - 2.5, Y_CI, Y_BH0 - 2.5,
                   Z_BOT + 12.0, Z_TOP - 2.5)
        if i % 2 == 0:
            core = core.cut(cyl_y(x, Z_JT, 7.5, Y_CI - 1, Y_CI + ENGAGE + 4))
        b = b.cut(core)

    for side in ("L", "R"):
        # Riel lateral (altura distinta a cada lado: poka-yoke)
        tz = TONGUE[side]
        b = b.union(box(*mx(-8.5, 0.1, side), Y_FR, Y_OUT - 1, *tz))
        # Traba en voladizo: anclada atrás, diente hacia afuera, pulsador
        b = b.union(box(*mx(-6, 0.1, side), Y_STR - 4, Y_STR, *LATCH_Z))
        b = b.union(box(*mx(-6, -4.2, side), Y_FR - 13.5, Y_STR, *LATCH_Z))
        prof = [(Y_CATCH, 0), (Y_CATCH, 2.0), (Y_CATCH + 2, 2.0),
                (Y_CATCH + 6, 0)]
        tooth = (cq.Workplane("XY")
                 .polyline([(-6 - d, y) for y, d in prof]).close()
                 .extrude(5).translate((0, 0, LATCH_Z[0] + 1)))
        if side == "R":
            tooth = tooth.mirror("YZ", (W / 2, 0, 0))
        b = b.union(tooth)
        pad = box(*mx(-11, -4, side), Y_FR - 15.5, Y_FR - 5.5,
                  LATCH_Z[0] - 1.5, LATCH_Z[1] + 1.5)
        for k in range(4):
            y = Y_FR - 14.5 + k * 2.5
            pad = pad.union(box(*mx(-12, -10.9, side), y, y + 1.2,
                                LATCH_Z[0] - 1, LATCH_Z[1] + 1))
        b = b.union(pad)
        # Manija frontal en cada extremo (dedos), pulgar en el pulsador
        lip = box(*mx(3, 33, side), Y_FR - 15.5, Y_FR + 0.1, Z_BOT, Z_BOT + 3)
        lip = lip.union(box(*mx(3, 33, side), Y_FR - 15.5, Y_FR - 12.5,
                            Z_BOT - 6, Z_BOT + 3))
        b = b.union(lip)

    # Canal de la tarjeta de ventiladores (bajo los alojamientos)
    b = b.cut(box(3, W - 3, Y_CI, Y_CI + BW, Z_TR0, Z_TR1))
    # Ranura de la pestaña de la tarjeta, hacia el fondo del extremo derecho
    b = b.cut(box(W - TAB_W - 0.5, W - 0.5, Y_CI, Y_PL1 + 1,
                  Z_TR0, Z_TR0 + PCB_T + 0.4))
    # Paso del conector blind-mate: la tarjeta entra desde el frente y el
    # conector corre por esta ranura del extremo derecho hasta su lugar
    b = b.cut(box(W - 7.5, W + 0.1, Y_CI, Y_PL1 + 0.5, Z_PL0 - 0.4, Z_PL1 + 0.5))
    # Tetones de los tornillos inferiores: cuelgan del techo del canal y
    # dejan pasar la tarjeta por debajo (la sujetan sin tornillos)
    for x, z in BOSSES:
        boss = cyl_y(x, z, 7.0, Y_CI, Y_CI + BW + 0.5).intersect(
            box(x - 4, x + 4, Y_CI, Y_CI + BW + 0.5,
                Z_PCB1 + 0.4, Z_TR1 + 0.5))
        b = b.union(boss)
    return b


def split_housing(h):
    """Parte la carcasa en el plano de la cara frontal de los ventiladores.

    Tapa frontal: placa de 3 mm con rejillas, números y manijas.
    Cuerpo: alojamientos abiertos hacia la tapa, mampara, pleno, rieles,
    trabas, pulsadores, canal de cables con tetones y agujeros piloto.
    """
    front_region = box(0, W, Y_FR - 20, Y_CI, Z_BOT - 10, Z_TOP + 5)
    cover = h.intersect(front_region)
    body = h.cut(front_region)
    for x, z in JOINT_SCREWS:
        cover = cover.cut(cyl_y(x, z, 3.4, Y_FR - 1, Y_CI + 1))
        body = body.cut(cyl_y(x, z, PILOT_D, Y_CI - 1, Y_CI + ENGAGE + 1.5))
    return cover, body


def make_joint_hardware():
    """Tornillos autorroscantes de la unión (referencia, comerciales)."""
    return [cyl_y(x, z, 6.0, Y_FR - 2.4, Y_FR).union(
            cyl_y(x, z, 2.4, Y_FR, Y_FR + SCREW_L))
            for x, z in JOINT_SCREWS]


def make_fan_gasket(xc, j=NF - 1):
    """Empaque antivibración comercial (silicona o EPDM, 3 mm libre) detrás
    del ventilador j: entre los dos ventiladores o contra la mampara."""
    s = F - 0.4
    y0 = fan_y(j)[1]
    g = box(xc - s / 2, xc + s / 2, y0, y0 + GK_T, ZC - s / 2, ZC + s / 2)
    return g.cut(cyl_y(xc, ZC, F - 2.5, y0 - 1, y0 + GK_T + 1))


def make_outlet_gasket():
    g = box(0, W, Y_OUT, 0, -PLATE_T, H_T + LID_T)
    return g.cut(box(*PLN_X, Y_OUT - 1, 1, 0, H_T))


def make_fan(xc, j=0):
    """Ventilador de referencia j de la posición (0 = el del frente).
    CR: dos rotores en serie que giran en sentidos opuestos, con el soporte
    de los motores en el medio. Estándar: un rotor, soportes a la salida."""
    y0, y1 = fan_y(j)
    f = box(xc - F / 2, xc + F / 2, y0, y1, ZC - F / 2, ZC + F / 2)
    f = f.cut(cyl_y(xc, ZC, F - 2, y0 + 1.5, y1 - 1.5))
    f = f.cut(cyl_y(xc, ZC, F - 4, y0 - 1, y1 + 1))
    if CR:
        ym = (y0 + y1) / 2
        stages = [(y0, ym - 1, 7, 30), (ym + 1, y1, 5, -30)]
        y_strut = ym
    else:
        stages = [(y0, y1 - 2, 7, 30)]
        y_strut = y1 - 1
    for a, b2, nb, tilt in stages:
        f = f.union(cyl_y(xc, ZC, F * 0.45, a + 1, b2 - 1))
        yc = (a + b2) / 2
        for k in range(nb):
            bl = box(xc - 0.6, xc + 0.6, a + 3, b2 - 3, ZC + F * 0.2,
                     ZC + F / 2 - 2.5)
            bl = bl.rotate((xc, yc, 0), (xc, yc, 1), tilt)
            f = f.union(bl.rotate((xc, 0, ZC), (xc, 1, ZC), k * 360 / nb + 10))
    # Soportes del motor (unen los rotores al marco)
    f = f.union(cyl_y(xc, ZC, F * 0.45, y_strut - 1, y_strut + 1))
    for k in range(4):
        st = box(xc - 0.8, xc + 0.8, y_strut - 1, y_strut + 1, ZC, ZC + F / 2 - 0.5)
        f = f.union(st.rotate((xc, 0, ZC), (xc, 1, ZC), 45 + k * 90))
    for sx in (-1, 1):
        for sz in (-1, 1):
            f = f.cut(cyl_y(xc + sx * HOLE / 2, ZC + sz * HOLE / 2, 3.4,
                            y0 - 1, y1 + 1))
    return f


# --------------------------------------------------------------------------
# Cableado: tarjeta de ventiladores, conectores y cables (referencias)
# --------------------------------------------------------------------------
def make_board():
    """Circuito impreso en L: tira bajo los alojamientos y pestaña al fondo
    del extremo derecho, donde va soldado el conector blind-mate."""
    b = box(4, W - 1, Y_CI + 0.5, Y_CI + BW - 0.5, Z_TR0, Z_PCB1)
    return b.union(box(W - TAB_W, W - 1, Y_CI + 0.5, Y_PL1 + 0.5, Z_TR0, Z_PCB1))


HDR_X = [16.0, 34.0]     # borde izquierdo del conector j, desde xc + FP


def make_header(xc, j=0):
    """Conector polarizado del ventilador j (acodado, el cable entra en -X)."""
    x0 = xc + FP - HDR_X[j]
    return box(x0, x0 + 6, Y_CI + 2, Y_CI + 14, Z_PCB1, Z_PCB1 + HDR_H)


def make_headers():
    return [make_header(xc, j) for xc in XC for j in range(NF)]


def make_plug():
    """Conector macho blind-mate soldado a la pestaña de la tarjeta."""
    return box(W - 7, W + 7, Y_PL0, Y_PL1, Z_PL0, Z_PL1)


def make_receptacle():
    return box(*RECEP)


def make_lead(xc, j=0):
    """Cable del ventilador j: sale por la esquina inferior derecha del lado
    de salida, corre por la ranura hasta el frente y baja a su conector.
    El del ventilador de atrás va al fondo de la ranura, debajo del otro, y
    pasa por detrás del conector del ventilador del frente. El del frente va
    encima, junto al costado de su ventilador."""
    xr, zr = xc + F / 2 + LANE[j], ZC - F / 2 - 2.0 + LANE_Z[j]
    y_out = fan_y(j)[1] - 2.0
    yb = Y_CI + 8.0
    if j == 0:
        zl, xh = Z_PCB1 + 2.3, xc + FP - 2.5
        pts = [(xr, y_out, zr), (xr, yb, zr), (xr, yb, zl), (xh, yb, zl)]
    else:
        yk, zl = Y_CI + 16.0, Z_PCB1 + 1.4
        xk, xh = xc + FP - 18.0, xc + FP - HDR_X[1] + 6 + 8 - 0.5
        pts = [(xr, y_out, zr), (xr, yk, zr), (xr, yk, zl), (xk, yk, zl),
               (xk, yb, zl), (xh, yb, zl)]
    lead = None
    for p0, p1 in zip(pts, pts[1:]):
        s = cyl_seg(p0, p1, LEAD_D).union(ball(p1, LEAD_D))
        lead = s if lead is None else lead.union(s)
    return lead


def make_lead_plug(xc, j=0):
    """Conector hembra del cable j, enchufado a su conector de la tarjeta."""
    x0 = xc + FP - HDR_X[j] + 6
    return box(x0, x0 + 8, Y_CI + 3, Y_CI + 13, Z_PCB1 + 0.2, Z_PCB1 + HDR_H)


def make_board_assembly():
    a = make_board().union(make_plug())
    for h in make_headers():
        a = a.union(h)
    return a


# --------------------------------------------------------------------------
# 2. Receptores laterales (fijos al disipador)
# --------------------------------------------------------------------------
def make_receiver(side):
    r = box(*mx(-R_W, 0, side), Y_RF, 0, Z_BOT, Z_TOP)
    # Columna y pestañas que abrazan la lámina y la tapa
    r = r.union(box(*mx(-R_W, 0, side), 0, 22, -PLATE_T - 3, H_T + LID_T + 2.5))
    for z0, z1 in ((-PLATE_T - 3, -PLATE_T), (H_T + LID_T, H_T + LID_T + 2.5)):
        tab = box(*mx(-R_W, 22, side), 2, 22, z0, z1)
        for y in (7, 17):
            x = 11 if side == "L" else W - 11
            tab = tab.cut(cyl_z(x, y, 3.4, z0 - 1, z1 + 1))
        r = r.union(tab)
    # Ranura del riel
    tz = TONGUE[side]
    r = r.cut(box(*mx(-9, 0.1, side), Y_RF - 1, 0.1, tz[0] - 0.5, tz[1] + 0.5))
    # Canal de la traba y ventana de enganche (indicador visual)
    r = r.cut(box(*mx(-6.3, 0.1, side), Y_RF - 1, -7, LATCH_Z[0] - 0.5,
                  LATCH_Z[1] + 0.5))
    r = r.cut(box(*mx(-R_W - 1, -6.2, side), Y_CATCH - 0.3, Y_CATCH + 7,
                  LATCH_Z[0] + 0.5, LATCH_Z[1] - 0.5))
    if side == "R":
        # Canal del conector, cavidad del receptáculo flotante y salida de cable
        r = r.cut(box(W - 0.1, W + 7.6, Y_RF - 1, RECEP[3] + 0.5,
                      Z_PL0 - 0.6, Z_PL1 + 0.6))
        r = r.cut(cyl_x((RECEP[2] + RECEP[3]) / 2, (Z_PL0 + Z_PL1) / 2, 6,
                        W + 6, W + R_W + 1))
    return r


# --------------------------------------------------------------------------
# 3. Referencia: disipador del montaje experimental
# --------------------------------------------------------------------------
def make_heatsink_ref():
    hs = box(0, W, 0, 200, -PLATE_T, 0)
    fin_t, chan = 1.5, 6.0
    n = int((W - fin_t) / (fin_t + chan))
    x0 = (W - (n * (fin_t + chan) + fin_t)) / 2
    for i in range(n + 1):
        x = x0 + i * (fin_t + chan)
        hs = hs.union(box(x, x + fin_t, 0, 200, 0, H_T))
    return hs.union(box(0, W, 0, 200, H_T, H_T + LID_T))


# --------------------------------------------------------------------------
FAN_NAME = (REF if REF else f"CR_{int(F)}x{int(F)}x{int(FD)}" if CR
            else f"{int(F)}x{int(F)}x{int(FD)}")


def tag(i, j):
    """Nombre de la posición i y del ventilador j (A = frente, B = atrás)."""
    return f"{i + 1}{'AB'[j]}" if NF > 1 else f"{i + 1}"


def module_assembly(name, cover, body, gasket, loc=None):
    m = cq.Assembly(name=name, loc=loc)
    m.add(cover, name="tapa_frontal", color=cq.Color(0.15, 0.15, 0.17))
    m.add(body, name="cuerpo", color=cq.Color(0.28, 0.28, 0.3))
    m.add(gasket, name="empaque_salida", color=cq.Color(0.05, 0.05, 0.05))
    m.add(make_board(), name="tarjeta_ventiladores_ref",
          color=cq.Color(0.1, 0.45, 0.2))
    m.add(make_plug(), name="conector_blind_mate_ref",
          color=cq.Color(1, 0.85, 0.3))
    for j, sc in enumerate(make_joint_hardware()):
        m.add(sc, name=f"tornillo_PT_3x{SCREW_L}_{j + 1}",
              color=cq.Color(0.75, 0.75, 0.78))
    for i, xc in enumerate(XC):
        for j in range(NF):
            t = tag(i, j)
            m.add(make_fan(xc, j), name=f"ventilador_{FAN_NAME}_{t}_ref",
                  color=cq.Color(0.4, 0.4, 0.45))
            m.add(make_fan_gasket(xc, j), name=f"empaque_ventilador_{t}",
                  color=cq.Color(0.1, 0.1, 0.1))
            m.add(make_header(xc, j), name=f"conector_tarjeta_{t}_ref",
                  color=cq.Color(0.95, 0.95, 0.92))
            m.add(make_lead_plug(xc, j), name=f"conector_cable_{t}_ref",
                  color=cq.Color(0.95, 0.95, 0.92))
            m.add(make_lead(xc, j), name=f"cable_ventilador_{t}_ref",
                  color=cq.Color(0.85, 0.15, 0.1))
    return m


def main():
    housing = make_housing()
    cover, body = split_housing(housing)
    gasket = make_outlet_gasket()
    rl, rr = make_receiver("L"), make_receiver("R")
    plug, rec = make_plug(), make_receptacle()
    hs = make_heatsink_ref()
    board_asm = make_board_assembly()

    parts = {
        "01a_tapa_frontal": cover,
        "01b_cuerpo": body,
        "02_empaque_ventilador": make_fan_gasket(XC[0]),
        "03_empaque_salida": gasket,
        "04_receptor_izquierdo": rl,
        "05_receptor_derecho": rr,
    }
    for name, wp in parts.items():
        cq.exporters.export(wp, os.path.join(OUT, f"{name}.step"))
    cq.exporters.export(board_asm, os.path.join(OUT, "06_tarjeta_ventiladores_ref.step"))

    module_assembly("modulo_ventiladores", cover, body, gasket).save(
        os.path.join(OUT, "10_modulo_completo_repuesto.step"))

    asm = cq.Assembly(name=BASE)
    asm.add(hs, name="ref_disipador_experimental",
            color=cq.Color(0.75, 0.77, 0.8, 0.6))
    asm.add(rl, name="receptor_izquierdo", color=cq.Color(0.92, 0.92, 0.9))
    asm.add(rr, name="receptor_derecho", color=cq.Color(0.92, 0.92, 0.9))
    asm.add(rec, name="receptaculo_flotante_ref", color=cq.Color(1, 0.85, 0.3))
    asm.add(module_assembly("modulo_ventiladores", cover, body, gasket))
    asm.save(MAIN_STEP)

    # Archivos de versiones anteriores que ya no existen en este diseño
    keep = set(parts) | {"06_tarjeta_ventiladores_ref",
                         "10_modulo_completo_repuesto"}
    if not REF:
        keep.add("00_ensamble_completo")
    for fn in sorted(os.listdir(OUT)):
        if fn.endswith(".step") and fn[:-5] not in keep:
            os.remove(os.path.join(OUT, fn))
            print(f"  borrado (versión anterior): {fn}")

    print(f"Salida: {MAIN_STEP}")
    print(f"  Piezas: {OUT}")
    if REF:
        modo = "en serie" if NF > 1 else "sin antirretorno"
        print(f"  Ventiladores: {N} posiciones x {NF} {REF} {modo} "
              f"({CATALOGO[REF]['desc']}, {int(F)}x{int(F)}x{FD:g} mm), "
              f"{N * NF} en total")
    else:
        print(f"  Ventilador: {FAN_NAME} "
              f"({'contrarrotante' if CR else 'estándar'})")
    print(f"  Fondo del módulo: {Y_OUT - Y_FR + 1:.1f} mm (sin manijas), "
          f"alto {Z_TOP - Z_BOT:.1f} mm")
    print(f"  Unión: {len(JOINT_SCREWS)} tornillos autorroscantes PT 3x{SCREW_L} "
          f"(roscado {ENGAGE:.1f} mm), {len(BOSSES)} en tetones del canal")
    for name, wp in parts.items():
        v = wp.val()
        bb = v.BoundingBox()
        ns = wp.solids().size()
        if ns != 1:
            print(f"  AVISO {name}: {ns} solidos separados (deberia ser 1)")
        print(f"  {name:24s} valido={v.isValid()} vol={v.Volume()/1000:7.1f} cm3 "
              f"bbox={bb.xlen:.1f} x {bb.ylen:.1f} x {bb.zlen:.1f} mm")

    screws = make_joint_hardware()
    all_screws = screws[0]
    for s in screws[1:]:
        all_screws = all_screws.union(s)
    checks = [("tapa/cuerpo", cover, body)]
    for j, sc in enumerate(screws):
        x, z = JOINT_SCREWS[j]
        checks += [(f"tornillo_{j+1}/tapa", sc, cover),
                   (f"tornillo_{j+1}/tarjeta", sc, board_asm)]
        # el tornillo debe roscar en material (cruza el piloto, no un hueco)
        ring = cyl_y(x, z, 5.5, Y_CI + 0.5, Y_FR + SCREW_L).cut(
            cyl_y(x, z, 2.6, Y_CI, 0))
        mat = ring.intersect(body).val().Volume() / ring.val().Volume()
        if mat < 0.97:
            print(f"  AVISO tornillo_{j+1}: solo {mat:.0%} de material alrededor")
    checks += [
        ("carcasa/receptor_izq", housing, rl),
        ("carcasa/receptor_der", housing, rr),
        ("carcasa/disipador", housing, hs),
        ("receptores/disipador", rl.union(rr), hs),
        ("conector/receptor_der", plug, rr),
        ("receptaculo/receptor_der", rec, rr),
        ("conector/receptaculo", plug, rec),
        ("empaque/receptores", gasket, rl.union(rr)),
        ("tarjeta+conectores/cuerpo", board_asm, body),
        ("tarjeta+conectores/tapa", board_asm, cover)]
    # La tarjeta entra desde el frente hasta su lugar sin tocar el cuerpo
    env = box(4, W - 1, Y_CI - 80, Y_CI + BW - 0.5, Z_TR0, Z_PCB1).union(
        box(W - TAB_W, W - 1, Y_CI - 80, Y_PL1 + 0.5, Z_TR0, Z_PCB1)).union(
        box(W - 7, W + 7, Y_CI - 80, Y_PL1, Z_PL0, Z_PL1))
    for xc in XC:
        for j in range(NF):
            x0 = xc + FP - HDR_X[j]
            env = env.union(box(x0, x0 + 6, Y_CI - 80, Y_CI + 14,
                                Z_PCB1, Z_PCB1 + HDR_H))
    checks.append(("montaje_tarjeta_por_el_frente", env, body))
    joint = box(-20, W + 20, Y_CI - 0.5, Y_CI + 0.5, Z_BOT - 10, Z_TOP + 10)
    for i, xc in enumerate(XC):
        pocket = box(xc - FP, xc + FP, Y_CI, Y_BH0, ZC - FP, ZC + FP)
        fs = [make_fan(xc, j) for j in range(NF)]
        gs = [make_fan_gasket(xc, j) for j in range(NF)]
        ls = [make_lead(xc, j) for j in range(NF)]
        cs = [ls[j].union(make_lead_plug(xc, j)) for j in range(NF)]
        # Montaje: los ventiladores entran por el frente del cuerpo
        checks.append((f"montaje_posicion_{i+1}_por_el_frente", body,
                       box(xc - F / 2, xc + F / 2, Y_CI - 80, Y_FAN1,
                           ZC - F / 2, ZC + F / 2)))
        if NF > 1:
            checks += [(f"ventilador_{tag(i, 0)}/ventilador_{tag(i, 1)}", fs[0], fs[1]),
                       (f"cable_{tag(i, 0)}/cable_{tag(i, 1)}", cs[0], cs[1])]
        for j in range(NF):
            t = tag(i, j)
            checks += [(f"carcasa/ventilador_{t}", housing, fs[j]),
                       (f"empaque_{t}/carcasa", gs[j], housing)]
            checks += [(f"empaque_{t}/ventilador_{tag(i, k)}", gs[j], fs[k])
                       for k in range(NF)]
            # Cable: en su ranura y en el canal, fuera del aire y de la unión
            checks += [(f"cable_{t}/cuerpo", cs[j], body),
                       (f"cable_{t}/tarjeta_y_conectores", cs[j], board_asm),
                       (f"cable_{t}/zona_de_aire_del_alojamiento", ls[j], pocket),
                       (f"cable_{t}/plano_de_la_union", cs[j], joint),
                       (f"cable_{t}/tornillos", cs[j], all_screws)]
            checks += [(f"cable_{t}/ventilador_{tag(i, k)}", cs[j], fs[k])
                       for k in range(NF)]
            checks += [(f"cable_{t}/empaque_{tag(i, k)}", cs[j], gs[k])
                       for k in range(NF)]
    bad = 0
    for nm, a, b in checks:
        v = a.intersect(b).val().Volume()
        if v > 0.01:
            bad += 1
            print(f"  INTERFERENCIA {nm}: {v:.3f} mm3")
    print(f"  {len(checks)} pares revisados, {bad} con interferencia")


if __name__ == "__main__":
    main()
