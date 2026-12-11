"""
F58-HS - Quick release del módulo completo de ventiladores (concepto B)
=======================================================================

Cambios frente al concepto A (revisión del 10-dic-2026):
  1. Salida de aire unificada: un solo pleno de 430 mm hacia las aletas.
  2. 5 ventiladores de 40 mm (paso 86 mm).
  3. El quick release es del módulo completo (carcasa + 5 ventiladores +
     pleno), no de cada ventilador.
  4. El módulo se sujeta por los extremos laterales: dos receptores fijos
     atornillados a los lados del disipador, con riel, traba de clic y,
     en el derecho, el conector blind-mate.

Antirretorno: una lámina de PET comercial troquelada con una aleta por
ventilador, atrapada entre el marco frontal y el cuerpo trasero. Si un
ventilador se detiene, su aleta se cierra y el aire de los demás no se devuelve.

Sistema de coordenadas (mm):
  X = a lo largo del lado de los SFP (0 ... 430)
  Y = dirección del aire (+Y entra a las aletas). Boca del túnel en Y = 0.
  Z = vertical. Cara superior de la lámina de aluminio en Z = 0.

Uso:
  python3 generar_quick_release.py            # 5 x 40 mm
  python3 generar_quick_release.py 60 5       # 5 x 60 mm
  python3 generar_quick_release.py 80 4       # 4 x 80 mm
"""

import os
import sys

import cadquery as cq

# --------------------------------------------------------------------------
# Parámetros
# --------------------------------------------------------------------------
F = float(sys.argv[1]) if len(sys.argv) > 1 else 40.0   # lado del ventilador
N = int(sys.argv[2]) if len(sys.argv) > 2 else 5        # número de ventiladores
FD = 20.0 if F <= 40 else 25.0
HOLE = {40: 32.0, 60: 50.0, 80: 71.5}.get(int(F), F * 0.8)

W = 430.0                # ancho del disipador / módulo
H_T = 24.0               # alto de la boca del túnel
PLATE_T = 3.0            # espesor de la lámina (supuesto)
LID_T = 2.0              # espesor de la tapa de aletas (supuesto)
ZC = H_T / 2             # eje de los ventiladores = centro del túnel
P = W / N                # paso entre ventiladores
XC = [P * (i + 0.5) for i in range(N)]

HALF = F / 2 + 4         # semialto del módulo alrededor del ventilador
WALL = 5.5               # pared superior e inferior (aloja los tornillos)
Z_BOT = ZC - HALF - WALL
Z_TOP = ZC + HALF + WALL

DIN = F / 2 + 1          # semiabertura de la entrada del pleno por ventilador

# Posiciones en Y, desde la salida hacia el frente
Y_OUT = -1.0             # cara de salida del módulo (empaque hasta Y = 0)
Y_TAP = -4.0             # fin de la transición
# Transición con paredes a ~30 grados como máximo (mínimo 23 mm)
L_TAPER = max(23.0, round(1.75 * (DIN + 0.5 - H_T / 2)))
Y_STR = Y_TAP - L_TAPER  # fin del tramo recto
Y_BH1 = Y_STR - 12.0     # tramo recto: aloja la rosca de los tornillos
Y_BH0 = Y_BH1 - 2.0      # mampara trasera de los ventiladores
Y_FAN1 = Y_BH0 - 0.5     # cara trasera del ventilador
Y_FAN0 = Y_FAN1 - FD
Y_FR = Y_FAN0 - 3.0      # cara frontal (placa con rejilla de 3 mm)
PLN_X = (2.5, W - 2.5)   # ancho interior del pleno unificado

# Receptores laterales
R_W = 16.0               # ancho del receptor fuera del disipador
Y_RF = Y_FR - 1.5        # frente del receptor
TONGUE = {"L": (ZC - 9.5, ZC - 0.5), "R": (ZC + 3.5, ZC + 12.5)}  # poka-yoke
LATCH_Z = (Z_TOP - 12.0, Z_TOP - 5.0)
Y_CATCH = Y_FR + 4.5     # cara de enganche del diente

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "step", f"F58HS_QR_modulo_{int(F)}mm_x{N}")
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
# 1. Carcasa del módulo (pieza principal del repuesto)
# --------------------------------------------------------------------------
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

    fp = F / 2 + 0.5
    for xc in XC:
        # Alojamiento del ventilador, rejilla de dedos y pasadores
        b = b.cut(box(xc - fp, xc + fp, Y_FAN0, Y_BH0, ZC - fp, ZC + fp))
        gd = F - 2
        b = b.cut(cyl_y(xc, ZC, gd, Y_FR - 1, Y_FAN0 + 0.1))
        grid = None
        kg = int(gd / 2 / 7.6) + 1
        for i in range(-kg, kg + 1):
            for g in (box(xc - gd / 2, xc + gd / 2, Y_FR, Y_FAN0,
                          ZC + i * 7.6 - 0.8, ZC + i * 7.6 + 0.8),
                      box(xc + i * 7.6 - 0.8, xc + i * 7.6 + 0.8, Y_FR, Y_FAN0,
                          ZC - gd / 2, ZC + gd / 2)):
                grid = g if grid is None else grid.union(g)
        b = b.union(grid.intersect(cyl_y(xc, ZC, gd + 0.4, Y_FR, Y_FAN0)))
        for sx in (-1, 1):
            for sz in (-1, 1):
                b = b.cut(cyl_y(xc + sx * HOLE / 2, ZC + sz * HOLE / 2, 4.5,
                                Y_FR - 1, Y_FAN0 + 0.1))
        # Mampara: abertura libre de cada ventilador hacia el pleno
        # (del tamaño del alojamiento, para que la aleta antirretorno gire)
        b = b.cut(box(xc - fp, xc + fp, Y_BH0 - 0.1, Y_BH1 + 0.1,
                      ZC - fp, ZC + fp))
        # Número de posición y LED de falla por ventilador
        num = (cq.Workplane("XZ", origin=(0, Y_FR, 0))
               .text(str(XC.index(xc) + 1), 7, -0.6, halign="center",
                     valign="center", kind="bold")
               .translate((xc + F / 2 + 8, 0, ZC + 12)))
        b = b.cut(num)
        b = b.cut(cyl_y(xc + F / 2 + 8, ZC + 1, 3.2, Y_FR - 1, Y_FR + 6))

    for side in ("L", "R"):
        sgn = -1 if side == "L" else 1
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
        for i in range(4):
            y = Y_FR - 14.5 + i * 2.5
            pad = pad.union(box(*mx(-12, -10.9, side), y, y + 1.2, LATCH_Z[0] - 1, LATCH_Z[1] + 1))
        b = b.union(pad)
        # Manija frontal en cada extremo (dedos), pulgar en el pulsador
        lip = box(*mx(3, 33, side), Y_FR - 15.5, Y_FR + 0.1, Z_BOT, Z_BOT + 3)
        lip = lip.union(box(*mx(3, 33, side), Y_FR - 15.5, Y_FR - 12.5,
                              Z_BOT - 6, Z_BOT + 3))
        b = b.union(lip)
    return b


# Unión marco frontal / cuerpo trasero: tornillos autorroscantes para
# termoplástico (rosca de 30°, tipo EJOT PT® K30 / Delta PT® 30, d = 3 mm,
# cabeza cilíndrica Torx T10) desde el frente, en un avellanado del marco.
# Roscan directo en un agujero piloto del cuerpo trasero: sin tuercas, sin
# insertos, una sola herramienta y todos del mismo largo.
# Distribución: 4 esquinas + uno entre cada par de ventiladores, alternando
# arriba y abajo. Dos pines de centrado del cuerpo trasero entran en el marco
# y alinean las dos piezas y la lámina antirretorno antes de atornillar.
_MID = [P * (i + 1) for i in range(N - 1)]       # entre ventiladores
Z_JT = ZC + F / 2 + 6.0                          # eje de la fila superior
Z_JB = ZC - F / 2 - 6.0                          # eje de la fila inferior
JOINT_SCREWS = [(x, z) for x in (8.0, W - 8.0) for z in (Z_JT, Z_JB)]
JOINT_SCREWS += [(x, Z_JT if i % 2 == 0 else Z_JB) for i, x in enumerate(_MID)]
LOCATORS = [(_MID[0], Z_JB if 0 % 2 == 0 else Z_JT),
            (_MID[-1], Z_JB if (len(_MID) - 1) % 2 == 0 else Z_JT)]
PIN_D, PIN_L = 4.0, 4.0        # pin de centrado (en el marco: agujero de 4.2)
CB_D, CB_H = 6.5, 3.2          # avellanado para cabeza de 6 mm
PILOT_D = 2.5                  # agujero piloto (0.8 d, termoplásticos rígidos)
FILM_T = 0.19                  # lámina antirretorno de PET (comercial)
FILM_POCKET = 0.2              # rebaje en el cuerpo trasero que la aloja
_grip = (Y_BH0 + FILM_POCKET) - (Y_FR + CB_H)
SCREW_L = next(L for L in (25, 30, 35, 40, 45) if L - _grip >= 7.5)
ENGAGE = SCREW_L - _grip       # largo roscado en el cuerpo trasero
# Aleta: bisagra en el borde superior de la abertura, cubre el ventilador
FLAP_X = F / 2 - 0.5           # semiancho de la aleta
FLAP_Z1 = ZC + F / 2 + 0.5     # línea de bisagra
FLAP_Z0 = ZC - F / 2 + 0.5     # borde inferior de la aleta
SLIT = 0.5                     # ancho del corte en U


def split_housing(h):
    """Parte la carcasa justo detrás de los ventiladores.

    Marco frontal: placa con rejillas y los alojamientos abiertos por detrás,
    manijas y tramo delantero de los rieles. Los ventiladores entran por detrás
    y se fijan con los pasadores antivibración.
    Cuerpo trasero: mampara, pleno, trabas, pulsadores, tramo
    trasero de los rieles, agujeros piloto y pines de centrado.
    """
    front_region = box(0, W, Y_FR - 20, Y_BH0, Z_BOT - 10, Z_TOP + 5).union(
        box(-20, W + 20, Y_FR - 1, Y_BH0, Z_BOT - 1, LATCH_Z[0] - 2))
    front = h.intersect(front_region)
    rear = h.cut(front_region)
    # Rebaje para la lámina antirretorno en la cara del cuerpo trasero
    rear = rear.cut(box(0.3, W - 0.3, Y_BH0 - 0.1, Y_BH0 + FILM_POCKET,
                        Z_BOT + 0.3, Z_TOP - 0.3))
    for x, z in JOINT_SCREWS:
        front = front.cut(cyl_y(x, z, 3.4, Y_FR - 1, Y_BH0 + 1))
        front = front.cut(cyl_y(x, z, CB_D, Y_FR - 1, Y_FR + CB_H))
        rear = rear.cut(cyl_y(x, z, PILOT_D, Y_BH0 - 1,
                              Y_BH0 + FILM_POCKET + ENGAGE + 1.5))
    for x, z in LOCATORS:
        front = front.cut(cyl_y(x, z, PIN_D + 0.2, Y_BH0 - PIN_L - 0.5,
                                Y_BH0 + 1))
        rear = rear.union(cyl_y(x, z, PIN_D, Y_BH0 - PIN_L,
                                Y_BH0 + FILM_POCKET + 0.5))
    return front, rear


def make_joint_hardware():
    """Tornillos autorroscantes de la unión (referencia, comerciales)."""
    y_head = Y_FR + CB_H
    return [cyl_y(x, z, 6.0, y_head - 2.4, y_head).union(
            cyl_y(x, z, 2.4, y_head, y_head + SCREW_L))
            for x, z in JOINT_SCREWS]


def make_film():
    """Lámina antirretorno: PET de 0.19 mm troquelado, una por módulo.

    Queda atrapada entre el marco frontal y el cuerpo trasero. Cada ventilador
    tiene una aleta cortada en U con bisagra arriba: el aire del ventilador la
    abre hacia el pleno; si el ventilador se detiene, la contrapresión del
    pleno la apoya contra la cara trasera del ventilador y cierra el paso.
    """
    y0, y1 = Y_BH0 + FILM_POCKET - FILM_T, Y_BH0 + FILM_POCKET
    f = box(0.5, W - 0.5, y0, y1, Z_BOT + 0.5, Z_TOP - 0.5)
    for xc in XC:
        f = f.cut(box(xc - FLAP_X - SLIT, xc + FLAP_X + SLIT, y0 - 1, y1 + 1,
                      FLAP_Z0 - SLIT, FLAP_Z1))
        f = f.union(box(xc - FLAP_X, xc + FLAP_X, y0, y1, FLAP_Z0, FLAP_Z1 + 0.1))
        f = f.cut(cyl_y(xc, FLAP_Z1, 1.0, y0 - 1, y1 + 1))  # alivio de bisagra
    for x, z in JOINT_SCREWS:
        f = f.cut(cyl_y(x, z, 3.6, y0 - 1, y1 + 1))
    for x, z in LOCATORS:
        f = f.cut(cyl_y(x, z, PIN_D + 0.1, y0 - 1, y1 + 1))
    return f


def make_flap_open(xc, ang=60):
    """Una aleta abierta ang grados (para revisar que gire libre)."""
    y0, y1 = Y_BH0 + FILM_POCKET - FILM_T, Y_BH0 + FILM_POCKET
    fl = box(xc - FLAP_X, xc + FLAP_X, y0, y1, FLAP_Z0, FLAP_Z1 - 0.5)
    return fl.rotate((0, y1, FLAP_Z1), (1, y1, FLAP_Z1), ang)


def make_outlet_gasket():
    g = box(0, W, Y_OUT, 0, -PLATE_T, H_T + LID_T)
    return g.cut(box(*PLN_X, Y_OUT - 1, 1, 0, H_T))


def make_fan(xc):
    y0, y1 = Y_FAN0, Y_FAN1
    f = box(xc - F / 2, xc + F / 2, y0, y1, ZC - F / 2, ZC + F / 2)
    f = f.cut(cyl_y(xc, ZC, F - 2, y0 + 1.5, y1 - 1.5))
    f = f.cut(cyl_y(xc, ZC, F - 4, y0 - 1, y1 + 1))
    f = f.union(cyl_y(xc, ZC, F * 0.45, y0, y1))
    for a in range(7):
        bl = box(xc - 0.6, xc + 0.6, y0 + 3, y1 - 3, ZC + F * 0.2,
                 ZC + F / 2 - 2.5)
        f = f.union(bl.rotate((xc, 0, ZC), (xc, 1, ZC), a * 360 / 7 + 10))
    for sx in (-1, 1):
        for sz in (-1, 1):
            f = f.cut(cyl_y(xc + sx * HOLE / 2, ZC + sz * HOLE / 2, 3.4,
                            y0 - 1, y1 + 1))
    return f


def make_pins(xc):
    pins = []
    for sx in (-1, 1):
        for sz in (-1, 1):
            x, z = xc + sx * HOLE / 2, ZC + sz * HOLE / 2
            pins.append(cyl_y(x, z, 7, Y_FR - 1.5, Y_FR)
                        .union(cyl_y(x, z, 3.2, Y_FR, Y_FAN1))
                        .union(cyl_y(x, z, 4.6, Y_FAN1, Y_FAN1 + 0.4)))
    return pins


# Conector blind-mate del módulo completo (extremo derecho, abajo)
PLUG = (W, W + 7, -22, -10, -11, -3)
RECEP = (W + 0.3, W + 7.2, -10, -1.5, -11.3, -2.7)


def make_plug():
    return box(*PLUG)


def make_receptacle():
    return box(*RECEP)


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
        # Canal del conector y cavidad del receptáculo flotante + salida cable
        r = r.cut(box(W - 0.1, W + 7.6, Y_RF - 1, -1, -11.6, -2.4))
        r = r.cut(cyl_x(-6, -7, 6, W + 6, W + R_W + 1))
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
def module_assembly(name, front, rear, film, gasket, plug, loc=None):
    m = cq.Assembly(name=name, loc=loc)
    m.add(front, name="marco_frontal", color=cq.Color(0.15, 0.15, 0.17))
    m.add(rear, name="cuerpo_trasero", color=cq.Color(0.28, 0.28, 0.3))
    m.add(film, name="lamina_antirretorno", color=cq.Color(0.85, 0.6, 0.2, 0.6))
    m.add(gasket, name="empaque_salida", color=cq.Color(0.05, 0.05, 0.05))
    m.add(plug, name="conector_macho_ref", color=cq.Color(1, 0.85, 0.3))
    for j, sc in enumerate(make_joint_hardware()):
        m.add(sc, name=f"tornillo_PT_3x{SCREW_L}_{j + 1}",
              color=cq.Color(0.75, 0.75, 0.78))
    for i, xc in enumerate(XC):
        m.add(make_fan(xc), name=f"ventilador_{i + 1}_ref",
              color=cq.Color(0.4, 0.4, 0.45))
        for j, p in enumerate(make_pins(xc)):
            m.add(p, name=f"pasador_{i + 1}_{j + 1}",
                  color=cq.Color(0.1, 0.35, 0.8))
    return m


def main():
    housing = make_housing()
    front, rear = split_housing(housing)
    film = make_film()
    gasket = make_outlet_gasket()
    rl, rr = make_receiver("L"), make_receiver("R")
    plug, rec = make_plug(), make_receptacle()
    hs = make_heatsink_ref()

    parts = {
        "01a_marco_frontal": front,
        "01b_cuerpo_trasero": rear,
        "02_lamina_antirretorno": film,
        "03_empaque_salida": gasket,
        "04_receptor_izquierdo": rl,
        "05_receptor_derecho": rr,
    }
    for name, wp in parts.items():
        cq.exporters.export(wp, os.path.join(OUT, f"{name}.step"))

    module_assembly("modulo_ventiladores", front, rear, film, gasket, plug).save(
        os.path.join(OUT, "10_modulo_completo_repuesto.step"))

    asm = cq.Assembly(name=f"F58HS_QR_modulo_{int(F)}mm_x{N}")
    asm.add(hs, name="ref_disipador_experimental",
            color=cq.Color(0.75, 0.77, 0.8, 0.6))
    asm.add(rl, name="receptor_izquierdo", color=cq.Color(0.92, 0.92, 0.9))
    asm.add(rr, name="receptor_derecho", color=cq.Color(0.92, 0.92, 0.9))
    asm.add(rec, name="receptaculo_flotante_ref", color=cq.Color(1, 0.85, 0.3))
    asm.add(module_assembly("modulo_ventiladores", front, rear, film, gasket, plug))
    asm.save(os.path.join(OUT, "00_ensamble_completo.step"))

    print(f"Salida: {OUT}")
    print(f"  Unión: {len(JOINT_SCREWS)} tornillos autorroscantes PT 3x{SCREW_L} "
          f"(roscado {ENGAGE:.1f} mm) + {len(LOCATORS)} pines de centrado")
    for name, wp in parts.items():
        v = wp.val()
        bb = v.BoundingBox()
        ns = wp.solids().size()
        if ns != 1:
            print(f"  AVISO {name}: {ns} solidos separados (deberia ser 1)")
        print(f"  {name:24s} valido={v.isValid()} vol={v.Volume()/1000:7.1f} cm3 "
              f"bbox={bb.xlen:.1f} x {bb.ylen:.1f} x {bb.zlen:.1f} mm")
    screws = make_joint_hardware()
    checks = [("marco_frontal/cuerpo_trasero", front, rear),
              ("lamina/marco_frontal", film, front),
              ("lamina/cuerpo_trasero", film, rear)]
    for j, sc in enumerate(screws):
        checks += [(f"tornillo_{j+1}/marco", sc, front),
                   (f"tornillo_{j+1}/lamina", sc, film)]
        # el tornillo debe roscar en material (cruza el piloto, no un hueco)
        ring = cyl_y(JOINT_SCREWS[j][0], JOINT_SCREWS[j][1], 5.5,
                     Y_BH0 + FILM_POCKET + 0.5, Y_FR + CB_H + SCREW_L).cut(
                         cyl_y(JOINT_SCREWS[j][0], JOINT_SCREWS[j][1], 2.6,
                               Y_BH0, 0))
        mat = ring.intersect(rear).val().Volume() / ring.val().Volume()
        if mat < 0.97:
            print(f"  AVISO tornillo_{j+1}: solo {mat:.0%} de material alrededor")
    checks += [
              ("carcasa/receptor_izq", housing, rl),
              ("carcasa/receptor_der", housing, rr),
              ("carcasa/disipador", housing, hs),
              ("receptores/disipador", rl.union(rr), hs),
              ("carcasa/conector", housing, plug),
              ("conector/receptor_der", plug, rr),
              ("receptaculo/receptor_der", rec, rr),
              ("conector/receptaculo", plug, rec),
              ("empaque/receptores", gasket, rl.union(rr))]
    fans = [make_fan(xc) for xc in XC]
    checks += [(f"lamina/ventilador_{i+1}", film, f) for i, f in enumerate(fans)]
    # Cada aleta debe poder abrir 60° sin tocar el cuerpo trasero
    checks += [(f"aleta_{i+1}_abierta_60/cuerpo", make_flap_open(xc), rear)
               for i, xc in enumerate(XC)]
    checks += [(f"carcasa/ventilador_{i+1}", housing, f)
               for i, f in enumerate(fans)]
    # Montaje: cada ventilador debe poder entrar por detrás del marco frontal
    # (barrido en +Y desde su posición hasta salir del marco) sin tocarlo.
    for i, f in enumerate(fans):
        sweep = box(XC[i] - F / 2, XC[i] + F / 2, Y_FAN0, Y_BH0 + 30,
                    ZC - F / 2, ZC + F / 2)
        checks.append((f"montaje_ventilador_{i+1}_por_detras", front, sweep))
    bad = 0
    for nm, a, b in checks:
        v = a.intersect(b).val().Volume()
        if v > 0.01:
            bad += 1
            print(f"  INTERFERENCIA {nm}: {v:.3f} mm3")
    print(f"  {len(checks)} pares revisados, {bad} con interferencia")


if __name__ == "__main__":
    main()
