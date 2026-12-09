"""
F58-HS - Quick release de ventiladores (concepto "cajón + persiana")
=====================================================================

Genera en STEP:
  * Bastidor por ranura (cage) que se atornilla a la boca del túnel de aletas
    e incluye el pleno de transición (F x F  ->  ancho de ranura x 24 mm).
  * Módulo portaventilador extraíble (carrier) con traba de clic, rieles
    asimétricos (poka-yoke), rejilla de dedos, manija y conector blind-mate.
  * Persiana antirretorno (marco + 3 lamas) que cierra la ranura cuando el
    módulo se retira o el ventilador se detiene.
  * Regleta de identificación con números de ranura y orificios para LED.
  * Referencias: ventilador 40x40x20, pasadores antivibración, conector,
    empaque y un disipador simplificado del montaje experimental.

Sistema de coordenadas (mm):
  X = a lo largo del lado de los SFP (0 ... 430)
  Y = dirección del aire (+Y entra a las aletas). Boca del túnel en Y = 0.
  Z = vertical. Cara superior de la lámina de aluminio en Z = 0.

Uso:
  python3 generar_quick_release.py            # 6 x 40 mm (montaje actual)
  python3 generar_quick_release.py 60 5       # tamaño de ventilador, ranuras
"""

import os
import sys

import cadquery as cq

# --------------------------------------------------------------------------
# Parámetros
# --------------------------------------------------------------------------
F = float(sys.argv[1]) if len(sys.argv) > 1 else 40.0   # lado del ventilador
N = int(sys.argv[2]) if len(sys.argv) > 2 else 6        # número de ranuras
FD = 20.0 if F <= 40 else 25.0                           # espesor ventilador
HOLE = {40: 32.0, 60: 50.0, 80: 71.5}.get(int(F), F * 0.8)  # paso agujeros

W_TOTAL = 430.0          # ancho disponible
H_T = 24.0               # alto de la boca del túnel (aletas de 24 mm)
PLATE_T = 3.0            # espesor lámina de aluminio (supuesto)
LID_T = 2.0              # espesor tapa de las aletas (supuesto)
ZC = H_T / 2             # eje del ventilador alineado con el centro del túnel

P = W_TOTAL / N          # paso entre ranuras
C = F / 2 + 4            # semiancho del portaventilador
CL = 0.5                 # holgura deslizante
WALL = 2.5               # pared del bastidor
L_DUCT = 40.0            # largo del pleno de transición
GASKET = 1.0             # empaque comprimido (2 mm libre)
L_CAR = 3.0 + FD + 0.5   # profundidad del portaventilador (placa + vent.)

Y_SH = -L_DUCT                     # cara del hombro (sello del módulo)
Y_CR = Y_SH - GASKET               # cara trasera del portaventilador
Y_FR = Y_CR - L_CAR                # cara frontal (enrasada con el bastidor)

# Z del portaventilador
Z_CB, Z_CT = ZC - C, ZC + C
# Traba en voladizo
BEAM_GAP, BEAM_T = 2.0, 1.8
Z_BB = Z_CT + BEAM_GAP
Z_BT = Z_BB + BEAM_T
Z_CH = Z_BT + 0.5                  # techo del canal de la traba
Z_TOP = Z_CH + 3.0                 # cara superior del bastidor
TOOTH_H = 1.8
# Saliente del conector (llave poka-yoke) abajo a la derecha
BOSS_X = (C - 16, C - 2)
BOSS_Z = (Z_CB - 8, Z_CB)
Z_BOT = BOSS_Z[0] - 0.5 - WALL

DUCT_IN = F / 2 + 1                # semiancho de la entrada del pleno
OUT_W = 1.2                        # pared lateral en la salida
OUT_HALF_IN = P / 2 - OUT_W - 0.1
OUT_HALF_OUT = P / 2 - 0.1
FRONT_HALF = C + 6                 # semiancho de la parte frontal del bastidor

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "step", f"F58HS_QR_{int(F)}mm_x{N}")
os.makedirs(OUT, exist_ok=True)


def box(x0, x1, y0, y1, z0, z1):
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


def rect_wire_y(y, x0, x1, z0, z1):
    """Rectángulo en el plano XZ a la altura y (para lofts)."""
    return (cq.Workplane("XZ", origin=(0, y, 0))
            .center((x0 + x1) / 2, (z0 + z1) / 2)
            .rect(x1 - x0, z1 - z0))


def loft_y(y0, r0, y1, r1):
    a = rect_wire_y(y0, *r0).val()
    b = rect_wire_y(y1, *r1).val()
    return cq.Workplane("XY").add(cq.Solid.makeLoft([a, b], True))


# --------------------------------------------------------------------------
# 1. Bastidor por ranura (fijo, se atornilla una vez a la boca del túnel)
# --------------------------------------------------------------------------
def make_cage():
    y_out = -3.0
    # Parte frontal: alojamiento del módulo
    body = box(-FRONT_HALF, FRONT_HALF, Y_FR, Y_SH, Z_BOT, Z_TOP)
    # Pleno: exterior en loft desde el alojamiento a la boca del túnel
    body = body.union(loft_y(Y_SH, (-FRONT_HALF, FRONT_HALF, Z_BOT, Z_TOP),
                             y_out, (-OUT_HALF_OUT, OUT_HALF_OUT, -2, H_T + 2)))
    body = body.union(box(-OUT_HALF_OUT, OUT_HALF_OUT, y_out, 0, -2, H_T + 2))
    # Bloque del receptáculo del conector (debajo del pleno)
    body = body.union(box(BOSS_X[0] - 3.5, BOSS_X[1] + 3.5, Y_SH, Y_SH + 13,
                          Z_BOT - 2, Z_CB + 3))
    # Pestañas de fijación: abajo (bajo la lámina) y arriba (sobre la tapa)
    for z0, z1 in ((-PLATE_T - 3, -PLATE_T), (H_T + LID_T, H_T + LID_T + 2.5)):
        tab = box(-12, 12, y_out, 12, z0, z1)
        tab = tab.cut(cyl_z(0, 7, 3.4, z0 - 1, z1 + 1))
        body = body.union(tab)
    body = body.union(box(-12, 12, y_out, 0, -PLATE_T - 3, -2))
    body = body.union(box(-12, 12, y_out, 0, H_T + 2, H_T + LID_T + 2.5))

    # --- vaciados ---
    # Pleno interior: F+2 cuadrado -> ancho de ranura x 24 mm
    body = body.cut(loft_y(Y_SH - 0.01,
                           (-DUCT_IN, DUCT_IN, ZC - DUCT_IN, ZC + DUCT_IN),
                           y_out, (-OUT_HALF_IN, OUT_HALF_IN, 0, H_T)))
    body = body.cut(box(-OUT_HALF_IN, OUT_HALF_IN, y_out - 0.01, 0.01, 0, H_T))
    # Asiento recto para el marco de la persiana (5 mm antes del pleno)
    body = body.cut(box(-DUCT_IN - 0.1, DUCT_IN + 0.1, Y_SH - 0.01, Y_SH + 5,
                        ZC - DUCT_IN - 0.1, ZC + DUCT_IN + 0.1))
    # Alojamiento del módulo
    pc = C + CL
    body = body.cut(box(-pc, pc, Y_FR - 1, Y_SH, ZC - pc, ZC + pc))
    # Ranuras de los rieles asimétricos (izq. arriba, der. abajo)
    body = body.cut(box(-pc - 3.5, -pc + 0.1, Y_FR - 1, Y_SH, ZC + 6, ZC + 10))
    body = body.cut(box(pc - 0.1, pc + 3.5, Y_FR - 1, Y_SH, ZC - 10, ZC - 6))
    # Canal de la traba y ventana de enganche/indicador visual
    body = body.cut(box(-7.5, 7.5, Y_FR - 1, Y_SH, Z_CT - 0.1, Z_CH))
    body = body.cut(box(-7.5, 7.5, Y_FR + 4.2, Y_FR + 11, Z_CH - 0.1, Z_TOP + 1))
    # Canal del saliente del conector + cavidad del receptáculo flotante
    body = body.cut(box(BOSS_X[0] - 0.5, BOSS_X[1] + 0.5, Y_FR - 1, Y_SH,
                        BOSS_Z[0] - 0.5, Z_CB))
    body = body.cut(box(BOSS_X[0] - 0.5, BOSS_X[1] + 0.5, Y_SH - 0.1, Y_SH + 12,
                        BOSS_Z[0] - 1.0, Z_CB + 0.5))
    # Salida de cables del receptáculo
    body = body.cut(cyl_z((BOSS_X[0] + BOSS_X[1]) / 2, Y_SH + 8, 6,
                          Z_BOT - 5, BOSS_Z[0]))
    # Agujeros para la regleta de identificación (M3 autorroscante)
    for x in (-FRONT_HALF + 4, FRONT_HALF - 4):
        body = body.cut(cyl_z(x, Y_SH - 5, 2.5, Z_TOP - 8, Z_TOP + 1))
    return body


# --------------------------------------------------------------------------
# 2. Persiana antirretorno (marco + lamas) en la entrada del pleno
# --------------------------------------------------------------------------
SLAT_N = 3


def slat_layout():
    z0, z1 = ZC - DUCT_IN + 1.5, ZC + DUCT_IN - 1.5     # abertura del marco
    h = (z1 - z0) / SLAT_N
    bars = [z0 + h * k for k in range(1, SLAT_N)]
    return z0, z1, h, bars


def make_shutter_frame():
    z0, z1, h, bars = slat_layout()
    fr = box(-DUCT_IN, DUCT_IN, Y_SH, Y_SH + 2, ZC - DUCT_IN, ZC + DUCT_IN)
    fr = fr.cut(box(-DUCT_IN + 1.5, DUCT_IN - 1.5, Y_SH - 1, Y_SH + 3, z0, z1))
    for zb in bars:
        fr = fr.union(box(-DUCT_IN + 1.5, DUCT_IN - 1.5, Y_SH, Y_SH + 2,
                          zb - 1, zb + 1))
    # Orejas de bisagra
    for k in range(SLAT_N):
        zt = z1 - h * k
        for s in (-1, 1):
            xa, xb = sorted((s * (DUCT_IN - 1.4), s * (DUCT_IN - 0.1)))
            ear = box(xa, xb, Y_SH + 2, Y_SH + 4.5, zt - 2.5, zt + 1)
            ear = ear.cut(cyl_x(Y_SH + 2.6, zt - 0.8, 1.8, xa - 1, xb + 1))
            fr = fr.union(ear)
    return fr


def make_slats():
    z0, z1, h, bars = slat_layout()
    slats = []
    for k in range(SLAT_N):
        zt = z1 - h * k
        zb = zt - h - 1.0
        s = box(-DUCT_IN + 1.6, DUCT_IN - 1.6, Y_SH + 2, Y_SH + 2.8, zb, zt + 1)
        s = s.union(cyl_x(Y_SH + 2.6, zt - 0.8, 1.6,
                          -DUCT_IN + 0.2, DUCT_IN - 0.2))
        slats.append(s)
    return slats


# --------------------------------------------------------------------------
# 3. Módulo portaventilador extraíble
# --------------------------------------------------------------------------
def make_carrier():
    c = box(-C, C, Y_FR, Y_CR, Z_CB, Z_CT)
    # Alojamiento del ventilador (abierto por detrás)
    fp = F / 2 + 0.5
    c = c.cut(box(-fp, fp, Y_FR + 3, Y_CR + 1, ZC - fp, ZC + fp))
    # Rejilla de protección de dedos (aberturas <= 7 mm)
    gd = F - 2
    c = c.cut(cyl_y(0, ZC, gd, Y_FR - 1, Y_FR + 4))
    pitch, bw = 7.6, 1.6
    bars = None
    k = int(gd / 2 / pitch) + 1
    for i in range(-k, k + 1):
        for b in (box(-gd / 2, gd / 2, Y_FR, Y_FR + 3, ZC + i * pitch - bw / 2,
                      ZC + i * pitch + bw / 2),
                  box(i * pitch - bw / 2, i * pitch + bw / 2, Y_FR, Y_FR + 3,
                      ZC - gd / 2, ZC + gd / 2)):
            bars = b if bars is None else bars.union(b)
    bars = bars.intersect(cyl_y(0, ZC, gd + 0.4, Y_FR, Y_FR + 3))
    c = c.union(bars)
    # Agujeros para pasadores antivibración
    for sx in (-1, 1):
        for sz in (-1, 1):
            c = c.cut(cyl_y(sx * HOLE / 2, ZC + sz * HOLE / 2, 4.5,
                            Y_FR - 1, Y_FR + 4))
    # Rieles asimétricos (poka-yoke): izquierda arriba, derecha abajo
    c = c.union(box(-C - 3, -C + 0.1, Y_FR, Y_CR, ZC + 6.5, ZC + 9.5))
    c = c.union(box(C - 0.1, C + 3, Y_FR, Y_CR, ZC - 9.5, ZC - 6.5))
    # Saliente del conector blind-mate (solo mitad trasera)
    c = c.union(box(BOSS_X[0], BOSS_X[1], Y_CR - 17, Y_CR, BOSS_Z[0], Z_CB + 0.1))
    c = c.cut(box(BOSS_X[0] + 2, BOSS_X[1] - 2, Y_CR - 6, Y_CR + 1,
                  BOSS_Z[0] + 1, Z_CB - 1))           # alojamiento del plug
    c = c.cut(box(BOSS_X[0] + 4, BOSS_X[1] - 4, Y_CR - 16, Y_CR - 5,
                  Z_CB - 3, Z_CB + 4))                # paso del cable
    # Traba en voladizo: anclada atrás, diente cerca del frente, pulsador fuera
    anchor = box(-6, 6, Y_CR - 4, Y_CR, Z_CT - 0.1, Z_BT)
    beam = box(-6, 6, Y_FR - 13.5, Y_CR - 4 + 0.1, Z_BB, Z_BT)
    y_catch = Y_FR + 4.5
    tooth = (cq.Workplane("YZ")
             .polyline([(y_catch, Z_BT - 0.1), (y_catch, Z_BT + TOOTH_H),
                        (y_catch + 2.0, Z_BT + TOOTH_H),
                        (y_catch + 6.0, Z_BT - 0.1)]).close()
             .extrude(10).translate((-5, 0, 0)))
    tab = box(-9, 9, Y_FR - 13.5, Y_FR - 3.5, Z_BB, Z_BT + 1.7)
    for i in range(3):
        y = Y_FR - 12 + i * 3
        tab = tab.union(box(-9, 9, y, y + 1.2, Z_BT + 1.7, Z_BT + 2.6))
    c = c.union(anchor).union(beam).union(tooth).union(tab)
    # Manija inferior (agarre con guantes: pulgar en el pulsador, dedos aquí)
    lip = box(-16, 16, Y_FR - 13.5, Y_FR + 0.1, Z_CB, Z_CB + 3)
    lip = lip.union(box(-16, 16, Y_FR - 13.5, Y_FR - 10.5, Z_CB - 6, Z_CB + 3))
    c = c.union(lip)
    # Flecha de flujo y tamaño grabados en la cara superior
    txt = (cq.Workplane("XY")
           .text(f"{int(F)} AIRE>", 3.6, -0.6, halign="center", valign="center",
                 kind="bold")
           .rotate((0, 0, 0), (0, 0, 1), 90)
           .translate((C - 12.5, (Y_FR + Y_CR) / 2, Z_CT)))
    c = c.cut(txt)
    return c


def make_gasket():
    g = box(-C, C, Y_CR, Y_SH, Z_CB, Z_CT)
    return g.cut(box(-F / 2 - 1.5, F / 2 + 1.5, Y_CR - 1, Y_SH + 1,
                     ZC - F / 2 - 1.5, ZC + F / 2 + 1.5))


def make_fan():
    y0, y1 = Y_CR - 0.5 - FD, Y_CR - 0.5
    fan = box(-F / 2, F / 2, y0, y1, ZC - F / 2, ZC + F / 2)
    fan = fan.cut(cyl_y(0, ZC, F - 2, y0 + 1.5, y1 - 1.5))
    fan = fan.cut(cyl_y(0, ZC, F - 4, y0 - 1, y1 + 1))
    fan = fan.union(cyl_y(0, ZC, F * 0.45, y0, y1))
    for a in range(7):  # aspas simplificadas
        blade = box(-0.6, 0.6, y0 + 3, y1 - 3, ZC + F * 0.2, ZC + F / 2 - 2.5)
        fan = fan.union(blade.rotate((0, 0, ZC), (0, 1, ZC), a * 360 / 7 + 10))
    for sx in (-1, 1):
        for sz in (-1, 1):
            fan = fan.cut(cyl_y(sx * HOLE / 2, ZC + sz * HOLE / 2, 3.4,
                                y0 - 1, y1 + 1))
    return fan


def make_pins():
    pins = []
    for sx in (-1, 1):
        for sz in (-1, 1):
            x, z = sx * HOLE / 2, ZC + sz * HOLE / 2
            p = cyl_y(x, z, 7, Y_FR - 1.5, Y_FR).union(
                cyl_y(x, z, 3.2, Y_FR, Y_CR - 0.5)).union(
                cyl_y(x, z, 4.6, Y_CR - 0.5, Y_CR + 0.0))
            pins.append(p)
    return pins


def make_plug():
    return box(BOSS_X[0] + 2.2, BOSS_X[1] - 2.2, Y_CR - 6, Y_CR + 4,
               BOSS_Z[0] + 1.2, Z_CB - 1.2)


def make_receptacle():
    return box(BOSS_X[0], BOSS_X[1], Y_CR + 4, Y_SH + 11,
               BOSS_Z[0] - 0.5, Z_CB)


# --------------------------------------------------------------------------
# 4. Regleta de identificación (números + LED por ranura)
# --------------------------------------------------------------------------
def make_id_strip():
    y0, y1 = Y_SH - 9, Y_SH - 6
    s = box(0, W_TOTAL, y0, y1, Z_TOP, Z_TOP + 16)
    s = s.union(box(0, W_TOTAL, y0, Y_SH, Z_TOP, Z_TOP + 2.5))
    for i in range(N):
        xc = P * (i + 0.5)
        num = (cq.Workplane("XZ", origin=(0, y0, 0))
               .text(str(i + 1), 10, -0.8, halign="center", valign="center",
                     kind="bold").translate((xc - 5, 0, Z_TOP + 9)))
        s = s.cut(num.translate((0, 0, 0)))
        s = s.cut(cyl_y(xc + 7, Z_TOP + 9, 3.2, y0 - 1, y1 + 1))   # LED 3 mm
        for x in (-FRONT_HALF + 4, FRONT_HALF - 4):
            s = s.cut(cyl_z(xc + x, Y_SH - 5, 3.4, Z_TOP - 1, Z_TOP + 3))
    return s


# --------------------------------------------------------------------------
# 5. Referencia: disipador simplificado del montaje experimental
# --------------------------------------------------------------------------
def make_heatsink_ref():
    hs = box(0, W_TOTAL, 0, 200, -PLATE_T, 0)
    fin_t, chan = 1.5, 6.0
    n = int((W_TOTAL - fin_t) / (fin_t + chan))
    x0 = (W_TOTAL - (n * (fin_t + chan) + fin_t)) / 2
    for i in range(n + 1):
        x = x0 + i * (fin_t + chan)
        hs = hs.union(box(x, x + fin_t, 0, 200, 0, H_T))
    hs = hs.union(box(0, W_TOTAL, 0, 200, H_T, H_T + LID_T))
    return hs


# --------------------------------------------------------------------------
# Construcción y exportación
# --------------------------------------------------------------------------
def main():
    cage = make_cage()
    frame = make_shutter_frame()
    slats = make_slats()
    carrier = make_carrier()
    gasket = make_gasket()
    fan = make_fan()
    pins = make_pins()
    plug = make_plug()
    rec = make_receptacle()
    strip = make_id_strip()
    hs = make_heatsink_ref()

    parts = {
        "01_bastidor_ranura": cage,
        "02_marco_persiana": frame,
        "03_lama_persiana": slats[0],
        "04_portaventilador": carrier,
        "05_empaque_EPDM": gasket,
        "06_regleta_identificacion": strip,
    }
    for name, wp in parts.items():
        cq.exporters.export(wp, os.path.join(OUT, f"{name}.step"))

    # Módulo de repuesto (SKU): portaventilador + ventilador + pasadores +
    # empaque + conector macho, en coordenadas del módulo instalado.
    mod = cq.Assembly(name="modulo_repuesto")
    mod.add(carrier, name="portaventilador", color=cq.Color(0.15, 0.15, 0.17))
    mod.add(fan, name="ventilador_ref", color=cq.Color(0.35, 0.35, 0.38))
    mod.add(gasket, name="empaque", color=cq.Color(0.05, 0.05, 0.05))
    mod.add(plug, name="conector_macho_ref", color=cq.Color(0.95, 0.95, 0.9))
    for j, p in enumerate(pins):
        mod.add(p, name=f"pasador_antivib_{j + 1}",
                color=cq.Color(0.1, 0.35, 0.8))
    mod.save(os.path.join(OUT, "10_modulo_repuesto_ensamble.step"))

    # Ensamble completo
    asm = cq.Assembly(name=f"F58HS_quick_release_{int(F)}mm_x{N}")
    asm.add(hs, name="ref_disipador_experimental",
            color=cq.Color(0.75, 0.77, 0.8, 0.6))
    asm.add(strip, name="regleta_identificacion",
            color=cq.Color(0.95, 0.95, 0.95))
    for i in range(N):
        xc = P * (i + 0.5)
        loc = cq.Location(cq.Vector(xc, 0, 0))
        sub = cq.Assembly(name=f"ranura_{i + 1}", loc=loc)
        sub.add(cage, name="bastidor", color=cq.Color(0.9, 0.9, 0.88))
        sub.add(frame, name="marco_persiana", color=cq.Color(0.3, 0.3, 0.3))
        for k, s in enumerate(slats):
            sub.add(s, name=f"lama_{k + 1}", color=cq.Color(0.6, 0.8, 0.95, 0.7))
        sub.add(rec, name="receptaculo_flotante_ref",
                color=cq.Color(0.95, 0.95, 0.9))
        if i != 2:  # la ranura 3 se muestra con el módulo retirado
            m = cq.Assembly(name=f"modulo_{i + 1}")
            m.add(carrier, name="portaventilador",
                  color=cq.Color(0.15, 0.15, 0.17))
            m.add(fan, name="ventilador_ref", color=cq.Color(0.35, 0.35, 0.38))
            m.add(gasket, name="empaque", color=cq.Color(0.05, 0.05, 0.05))
            m.add(plug, name="conector_macho_ref",
                  color=cq.Color(0.95, 0.95, 0.9))
            for j, p in enumerate(pins):
                m.add(p, name=f"pasador_antivib_{j + 1}",
                      color=cq.Color(0.1, 0.35, 0.8))
            sub.add(m)
        asm.add(sub)
    asm.save(os.path.join(OUT, "00_ensamble_completo.step"))

    # Reporte rápido
    print(f"Salida: {OUT}")
    for name, wp in parts.items():
        v = wp.val()
        bb = v.BoundingBox()
        print(f"  {name:28s} valido={v.isValid()} vol={v.Volume()/1000:7.1f} cm3 "
              f"bbox={bb.xlen:.1f} x {bb.ylen:.1f} x {bb.zlen:.1f} mm")
    # Verificación de interferencias módulo / bastidor
    for nm, other in (("portaventilador", carrier), ("ventilador", fan),
                      ("lama", slats[0]), ("marco", frame), ("empaque", gasket),
                      ("conector", plug)):
        inter = cage.intersect(other).val().Volume() if nm != "marco" else \
            cage.intersect(frame).val().Volume()
        print(f"  interferencia bastidor/{nm}: {inter:.3f} mm3")
    print(f"  interferencia portaventilador/ventilador: "
          f"{carrier.intersect(fan).val().Volume():.3f} mm3")


if __name__ == "__main__":
    main()
