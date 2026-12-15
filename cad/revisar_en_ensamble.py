"""
Revisa el módulo de ventiladores dentro del ensamble del equipo.

Uso:
  python3 cad/revisar_en_ensamble.py MODULO.step ENSAMBLE.step [LUZ]

MODULO.step es un STEP del quick release en las coordenadas del ensamble,
por ejemplo cad/step/F58HS_QR_por_ventilador_OE_60mm_9WPA0612P4G001.step.
ENSAMBLE.step es el ensamble del equipo (Ensamblaje OE), que no está en el
repositorio.

Para cada pieza del módulo y cada pieza del ensamble que estén a menos de
LUZ mm (10 por defecto), informa el solape (volumen común) o la luz mínima.
Un volumen común de menos de 1 mm3 cuenta como contacto: sale de redondear
la ubicación de las caras que se tocan. Las piezas repetidas del módulo
(portaventilador_1, _2...) se agrupan. Las piezas "ref_" del módulo no se
revisan: son copias simplificadas de piezas del ensamble.
"""
import math
import re
import sys
from collections import defaultdict

import cadquery as cq
from OCP.STEPCAFControl import STEPCAFControl_Reader
from OCP.TCollection import TCollection_ExtendedString
from OCP.TDataStd import TDataStd_Name
from OCP.TDF import TDF_Label, TDF_LabelSequence
from OCP.TDocStd import TDocStd_Document
from OCP.TopLoc import TopLoc_Location
from OCP.XCAFDoc import XCAFDoc_DocumentTool, XCAFDoc_ShapeTool

INDICE = re.compile(r"_(\d+)([A-Z]?)(_ref)?$")
SIN_NOMBRE = re.compile(r"^(NAUO\d+|)$")
SOLAPE_MIN = 1.0         # mm3: por debajo es contacto


def _nombre(lbl):
    attr = TDataStd_Name()
    if lbl.FindAttribute(TDataStd_Name.GetID_s(), attr):
        return attr.Get().ToExtString()
    return ""


def leer(ruta):
    """[(nombre, forma)] de las piezas del STEP en coordenadas globales. El
    nombre es el de la instancia; si no dice nada (NAUO1...), el de la pieza."""
    doc = TDocStd_Document(TCollection_ExtendedString("XmlOcaf"))
    lector = STEPCAFControl_Reader()
    lector.SetNameMode(True)
    lector.ReadFile(ruta)
    lector.Transfer(doc)
    st = XCAFDoc_DocumentTool.ShapeTool_s(doc.Main())
    piezas = []

    def recorrer(lbl, loc, nombre):
        if XCAFDoc_ShapeTool.IsAssembly_s(lbl):
            comps = TDF_LabelSequence()
            XCAFDoc_ShapeTool.GetComponents_s(lbl, comps)
            for i in range(1, comps.Length() + 1):
                c = comps.Value(i)
                ref = TDF_Label()
                XCAFDoc_ShapeTool.GetReferredShape_s(c, ref)
                n = _nombre(c)
                if SIN_NOMBRE.match(n):
                    n = _nombre(ref)
                recorrer(ref, loc.Multiplied(XCAFDoc_ShapeTool.GetLocation_s(c)), n)
        else:
            forma = XCAFDoc_ShapeTool.GetShape_s(lbl).Moved(loc)
            piezas.append((nombre or _nombre(lbl), cq.Shape.cast(forma)))

    libres = TDF_LabelSequence()
    st.GetFreeShapes(libres)
    for i in range(1, libres.Length() + 1):
        recorrer(libres.Value(i), TopLoc_Location(), _nombre(libres.Value(i)))
    return piezas


def grupo(nombre):
    m = INDICE.search(nombre)
    return nombre[:m.start()] + (m.group(3) or "") if m else nombre


def separacion(a, b):
    """Distancia mínima posible entre dos cajas (0 si se tocan)."""
    d = [max(0.0, a.xmin - b.xmax, b.xmin - a.xmax),
         max(0.0, a.ymin - b.ymax, b.ymin - a.ymax),
         max(0.0, a.zmin - b.zmax, b.zmin - a.zmax)]
    return math.sqrt(sum(v * v for v in d))


def main():
    if len(sys.argv) not in (3, 4):
        sys.exit(__doc__)
    luz = float(sys.argv[3]) if len(sys.argv) == 4 else 10.0
    modulo = [(n, s) for n, s in leer(sys.argv[1]) if not n.startswith("ref_")]
    ensamble = leer(sys.argv[2])
    print(f"Módulo: {len(modulo)} piezas; ensamble: {len(ensamble)} piezas")
    cajas = [(n, s, s.BoundingBox()) for n, s in ensamble]
    solape = defaultdict(float)
    cuantas = defaultdict(int)
    minima = {}
    for nm, sm in modulo:
        bm = sm.BoundingBox()
        for ne, se, be in cajas:
            if separacion(bm, be) > luz:
                continue
            clave = (ne, grupo(nm))
            v = sm.intersect(se).Volume()
            if v >= SOLAPE_MIN:
                solape[clave] += v
                cuantas[clave] += 1
            else:
                d = 0.0 if v > 0.001 else sm.distance(se)
                if d <= luz:
                    minima[clave] = min(d, minima.get(clave, d))
    for ne in dict.fromkeys(n for n, _ in ensamble):
        filas = sorted(k for k in set(solape) | set(minima) if k[0] == ne)
        if not filas:
            continue
        print(f"{ne}:")
        for clave in filas:
            if clave in solape:
                print(f"  SOLAPE {clave[1]}: {solape[clave]:.1f} mm3 "
                      f"({cuantas[clave]} pieza{'s' if cuantas[clave] > 1 else ''})")
            else:
                d = minima[clave]
                print(f"  {clave[1]}: {'contacto' if d < 0.01 else f'luz {d:.2f} mm'}")


if __name__ == "__main__":
    main()
