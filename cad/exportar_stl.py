"""Exporta a STL las piezas de los STEP del quick release, en un ZIP por STEP.

Uso:
  python3 cad/exportar_stl.py cad/step/F58HS_QR_por_ventilador_60mm_9WPA0612P4G001.step [...]

Por cada STEP escribe cad/stl/<nombre del STEP>_stl.zip. Cada pieza distinta
va una sola vez, con su nombre y, entre paréntesis, la cantidad que lleva el
ensamble, por ejemplo "03_empaque_ventilador (5).stl".

- Las piezas que se repiten salen de la posición 1.
- Todo queda en milímetros y en las coordenadas del ensamble: si se abren
  juntas, cada pieza queda en su lugar.
- No incluye las referencias del equipo (disipador, protector, pared de la
  lámina frontal): son piezas del switch.
- Los STEP en el disipador superior V1 ("_OE_") están en las coordenadas del
  Ensamblaje OE, y sus STL también.
- Sirve para el concepto C (STEP con "por_ventilador" en el nombre) y para
  el concepto B; cada uno tiene su numeración de piezas.
"""
import os
import re
import sys
import tempfile
import zipfile

import cadquery as cq
import numpy as np

# Piezas que tienen número en la carpeta de piezas de cada STEP
NUMERO_B = {
    "tapa_frontal": "01a_tapa_frontal",
    "cuerpo": "01b_cuerpo",
    "empaque_ventilador": "02_empaque_ventilador",
    "empaque_salida": "03_empaque_salida",
    "receptor_izquierdo": "04_receptor_izquierdo",
    "receptor_derecho": "05_receptor_derecho",
    "tarjeta_ventiladores_ref": "06_tarjeta_ventiladores_ref",
}
NUMERO_C = {
    "carcasa": "01_carcasa",
    "portaventilador": "02_portaventilador",
    "empaque_ventilador": "03_empaque_ventilador",
    "empaque_salida": "04_empaque_salida",
    "tarjeta_ventiladores_ref": "05_tarjeta_ventiladores_ref",
    "platina_lateral": "06_platina_lateral",
}
EXCLUIR = {"ref_disipador_experimental", "ref_disipador_85mm"}  # y todo lo que empieza con "ref_"
TOL, ANG = 0.02, 0.1        # desviación máxima de la malla: mm y radianes
# Posición en el nombre de la instancia: _3, _3A o _3B, con _ref opcional
INDICE = re.compile(r"_(\d+)([A-Z]?)(_ref)?$")
SALIDA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "stl")


def hojas(nodo, loc=None):
    """Piezas del ensamble con su forma en las coordenadas del ensamble."""
    loc = nodo.loc if loc is None else loc * nodo.loc
    if nodo.obj is not None:
        yield nodo.name, nodo.obj.moved(loc)
    for hijo in nodo.children:
        yield from hojas(hijo, loc)


def medidas(forma):
    """Medidas de la caja de la pieza, para confirmar que las repetidas son iguales."""
    bb = forma.BoundingBox()
    return tuple(sorted(round(v, 1) for v in (bb.xlen, bb.ylen, bb.zlen)))


def agrupar(asm, numero):
    """{nombre del archivo: (cantidad, forma de la primera)} de las piezas distintas."""
    grupos = {}
    for nombre, forma in hojas(asm):
        if nombre in EXCLUIR or nombre.startswith("ref_"):
            continue
        m = INDICE.search(nombre)
        if m:
            base = nombre[:m.start()] + (m.group(3) or "")
            orden, letra = (int(m.group(1)), m.group(2)), m.group(2)
        else:
            base, orden, letra = nombre, (0, ""), ""
        grupos.setdefault(base, []).append((orden, letra, forma))

    piezas = {}
    for base, inst in grupos.items():
        # Las que tienen las mismas medidas son la misma pieza
        por_medida = {}
        for orden, letra, forma in sorted(inst, key=lambda t: t[0]):
            por_medida.setdefault(medidas(forma), []).append((letra, forma))
        nombre = numero.get(base, base)
        for grupo in por_medida.values():
            letras = sorted({letra for letra, _ in grupo})
            if len(por_medida) > 1:
                if len(letras) != 1 or not letras[0]:
                    sys.exit(f"Hay piezas distintas con el nombre {base}: revisar el STEP")
                suf = "_ref" if nombre.endswith("_ref") else ""
                archivo = f"{nombre[:len(nombre) - len(suf)]}_{letras[0]}{suf}"
            else:
                archivo = nombre
            # La primera que sea un solo sólido válido (si hay)
            sanas = [f for _, f in grupo if len(f.Solids()) == 1 and f.isValid()]
            piezas[archivo] = (len(grupo), (sanas or [grupo[0][1]])[0])
    return piezas


REGISTRO = np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")])


def limpiar_y_revisar_stl(ruta):
    """Quita los triángulos degenerados (los polos de las esferas) y devuelve
    triángulos, volumen y si la malla es cerrada (cada arista en 2 triángulos)."""
    datos = open(ruta, "rb").read()
    n = int.from_bytes(datos[80:84], "little")
    reg = np.frombuffer(datos, offset=84, count=n, dtype=REGISTRO)
    _, idx = np.unique(np.round(reg["v"].reshape(-1, 3).astype(float), 4), axis=0,
                       return_inverse=True)
    idx = idx.reshape(-1, 3)
    sano = (idx[:, 0] != idx[:, 1]) & (idx[:, 1] != idx[:, 2]) & (idx[:, 0] != idx[:, 2])
    reg, idx = reg[sano], idx[sano]
    with open(ruta, "wb") as f:
        f.write(datos[:80] + len(reg).to_bytes(4, "little") + reg.tobytes())
    tri = reg["v"].astype(float)
    vol = np.einsum("ij,ij->i", tri[:, 0], np.cross(tri[:, 1], tri[:, 2])).sum() / 6
    aristas = np.sort(np.concatenate([idx[:, [0, 1]], idx[:, [1, 2]], idx[:, [2, 0]]]), axis=1)
    _, cuenta = np.unique(aristas, axis=0, return_counts=True)
    return len(reg), vol, bool(np.all(cuenta == 2))


def exportar(step):
    nombre = os.path.splitext(os.path.basename(step))[0]
    carpeta = f"{nombre}_stl"
    numero = NUMERO_C if "por_ventilador" in nombre else NUMERO_B
    piezas = agrupar(cq.Assembly.importStep(step), numero)
    os.makedirs(SALIDA, exist_ok=True)
    zip_ruta = os.path.join(SALIDA, f"{carpeta}.zip")
    print(f"{nombre}: {len(piezas)} piezas distintas, "
          f"{sum(c for c, _ in piezas.values())} en total")
    with tempfile.TemporaryDirectory() as tmp, \
            zipfile.ZipFile(zip_ruta, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for archivo, (cant, forma) in sorted(piezas.items()):
            stl = f"{archivo} ({cant}).stl"
            ruta = os.path.join(tmp, stl)
            forma.exportStl(ruta, tolerance=TOL, angularTolerance=ANG,
                            ascii=False, relative=False)
            n, vol, cerrada = limpiar_y_revisar_stl(ruta)
            dif = abs(vol - forma.Volume()) / forma.Volume() * 100
            print(f"  {stl:48s} {n:7d} triángulos  vol {vol / 1000:8.2f} cm3 "
                  f"(dif {dif:4.2f} %)  {'cerrada' if cerrada else 'ABIERTA'}")
            z.write(ruta, f"{carpeta}/{stl}")
    print(f"  -> {zip_ruta} ({os.path.getsize(zip_ruta) / 1e6:.1f} MB)")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for step in sys.argv[1:]:
        exportar(step)
