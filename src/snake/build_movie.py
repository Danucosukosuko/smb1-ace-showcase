"""Une la pelicula de Mikola Lysenko (hasta que el juego ejecuta los botones) con la carga del Snake.

    python build_movie.py [entrada.fm2] [salida.fm2]

El punto de corte se busca por contenido: la primera fila con $0E en el mando 1 y $8C en el mando 2.
"""
import os
import sys

import bootstrap as entrada

AQUI = os.path.dirname(os.path.abspath(__file__))
origen = sys.argv[1] if len(sys.argv) > 1 else os.path.join(AQUI, "..", "..", "third_party", "ratnes", "mario-3416.fm2")
destino = sys.argv[2] if len(sys.argv) > 2 else os.path.join(AQUI, "..", "..", "movies", "smb1-ace-snake.fm2")

lineas = open(origen, encoding="ascii").read().splitlines()
cabecera = [l for l in lineas if not l.startswith("|")]
filas = [l for l in lineas if l.startswith("|")]


def boton(campo):
    return sum(1 << i for i, c in enumerate(campo[:8]) if c not in ". ")


def mandos(fila):
    f = fila.split("|")
    return boton(f[2]), boton(f[3])


corte = next((i for i, f in enumerate(filas) if mandos(f) == (0x0E, 0x8C)), None)
if corte is None:
    sys.exit("No encuentro la fila $0E/$8C: esta no es la pelicula esperada.")

a, b, c, codigo, _ = entrada.build()
nuevas = [entrada.fm2(p) for p in a + b + c]
with open(destino, "w", encoding="ascii", newline="\n") as s:
    s.write("\n".join(cabecera + ["comment Snake: carga anadida tras el ACE del 1-2"] + filas[:corte] + nuevas) + "\n")
print(f"corte en la fila {corte}; {len(nuevas)} filas de carga; escrito {os.path.abspath(destino)}")
print("Al acabar la pelicula: Start para empezar y cruceta para jugar.")
