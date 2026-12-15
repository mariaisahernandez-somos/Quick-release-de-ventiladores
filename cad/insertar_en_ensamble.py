"""
Inserta el módulo de ventiladores en el STEP del ensamble del equipo.

Uso:
  python3 cad/insertar_en_ensamble.py MODULO.step ENSAMBLE.step SALIDA.step [NOMBRE]

MODULO.step es un STEP del quick release en las coordenadas del ensamble,
por ejemplo cad/step/F58HS_QR_por_ventilador_OE_60mm_9WPA0612P4G001.step.
ENSAMBLE.step es el ensamble del equipo (Ensamblaje OE), que no está en el
repositorio. SALIDA.step queda con una raíz nueva (NOMBRE) que contiene el
ensamble tal como viene (nombres, colores y ubicaciones) y el módulo, sin
sus piezas "ref_": son copias simplificadas de piezas del ensamble.

SALIDA.step contiene el ensamble del equipo: no se sube al repositorio.
"""
import sys

from OCP.IFSelect import IFSelect_RetDone
from OCP.STEPCAFControl import STEPCAFControl_Reader, STEPCAFControl_Writer
from OCP.STEPControl import STEPControl_AsIs
from OCP.TCollection import TCollection_ExtendedString
from OCP.TDataStd import TDataStd_Name
from OCP.TDF import TDF_Label, TDF_LabelSequence
from OCP.TDocStd import TDocStd_Document
from OCP.TopLoc import TopLoc_Location
from OCP.XCAFDoc import XCAFDoc_DocumentTool, XCAFDoc_ShapeTool


def nombre(lbl):
    attr = TDataStd_Name()
    if lbl.FindAttribute(TDataStd_Name.GetID_s(), attr):
        return attr.Get().ToExtString()
    return ""


def libres(st):
    seq = TDF_LabelSequence()
    st.GetFreeShapes(seq)
    return [seq.Value(i) for i in range(1, seq.Length() + 1)]


def leer_en(doc, st, ruta):
    """Agrega al documento las raíces de un STEP y las devuelve."""
    antes = {lbl.Tag() for lbl in libres(st)}
    lector = STEPCAFControl_Reader()
    lector.SetNameMode(True)
    lector.SetColorMode(True)
    lector.SetLayerMode(True)
    if lector.ReadFile(ruta) != IFSelect_RetDone:
        sys.exit(f"No se pudo leer {ruta}")
    lector.Transfer(doc)
    return [lbl for lbl in libres(st) if lbl.Tag() not in antes]


def quitar_ref(st, lbl):
    """Quita, en todo el árbol del módulo, los componentes "ref_"."""
    quitados = []
    if not XCAFDoc_ShapeTool.IsAssembly_s(lbl):
        return quitados
    comps = TDF_LabelSequence()
    XCAFDoc_ShapeTool.GetComponents_s(lbl, comps)
    for i in range(1, comps.Length() + 1):
        c = comps.Value(i)
        ref = TDF_Label()
        XCAFDoc_ShapeTool.GetReferredShape_s(c, ref)
        n = nombre(c) or nombre(ref)
        if n.startswith("ref_") or nombre(ref).startswith("ref_"):
            quitados.append(n)
            st.RemoveComponent(c)
            if XCAFDoc_ShapeTool.IsFree_s(ref):
                st.RemoveShape(ref, True)    # sin esto quedaría suelta en la raíz
        else:
            quitados += quitar_ref(st, ref)
    return quitados


def main():
    if len(sys.argv) not in (4, 5):
        sys.exit(__doc__)
    modulo, ensamble, salida = sys.argv[1:4]
    raiz = sys.argv[4] if len(sys.argv) == 5 else "Ensamblaje con quick release de ventiladores"

    doc = TDocStd_Document(TCollection_ExtendedString("XmlOcaf"))
    st = XCAFDoc_DocumentTool.ShapeTool_s(doc.Main())
    r_ens = leer_en(doc, st, ensamble)
    r_mod = leer_en(doc, st, modulo)
    if not r_ens or not r_mod:
        sys.exit("Uno de los STEP no trae piezas")

    quitados = []
    for lbl in r_mod:
        quitados += quitar_ref(st, lbl)

    nueva = st.NewShape()
    TDataStd_Name.Set_s(nueva, TCollection_ExtendedString(raiz))
    for lbl in r_ens + r_mod:
        comp = st.AddComponent(nueva, lbl, TopLoc_Location())
        TDataStd_Name.Set_s(comp, TCollection_ExtendedString(nombre(lbl)))
    st.UpdateAssemblies()

    escritor = STEPCAFControl_Writer()
    escritor.SetNameMode(True)
    escritor.SetColorMode(True)
    escritor.SetLayerMode(True)
    escritor.Transfer(doc, STEPControl_AsIs)
    if escritor.Write(salida) != IFSelect_RetDone:
        sys.exit(f"No se pudo escribir {salida}")
    print(f"Salida: {salida}")
    print(f"  Raíz: {raiz}")
    print(f"  Ensamble: {', '.join(nombre(lbl) or '(sin nombre)' for lbl in r_ens)}")
    print(f"  Módulo: {', '.join(nombre(lbl) or '(sin nombre)' for lbl in r_mod)}")
    print(f"  Piezas ref_ quitadas del módulo: {', '.join(quitados) or 'ninguna'}")


if __name__ == "__main__":
    main()
