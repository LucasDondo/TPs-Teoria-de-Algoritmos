from math import inf
from pathlib import Path
from utils import cargar_diccionario_pickle
import sys

RUTA_DICT = "dicts/0_palabras_todas.pkl"
SEPARADOR = " | "


# Penalización de la palabra.
def p(word):
    match len(word):
        case 1:
            return 2
        case 2:
            return 1
        case default:
            return 0


def dp(txt, dic):
    sorted_word_lengths = sorted(dic.keys(), reverse=True)
    n = len(txt)

    opt = [inf for _ in range(n + 1)]
    opt[0] = 0

    for i in range(1, n + 1):
        for l in sorted_word_lengths:
            if l > i:
                continue
            word = txt[i - l : i]
            if word in dic[l]:
                penal = p(word)
                opt[i] = min(opt[i], opt[i - l] + penal)

    if opt[n] == inf:
        return False, []

    palabras = reconstruir_solucion(opt, txt, dic, sorted_word_lengths)
    return True, palabras


def reconstruir_solucion(opt, texto, dic, largos):
    palabras = []
    i = len(texto)

    while i > 0:
        for l in largos:
            if l > i:
                continue
            sub = texto[i - l : i]
            if sub in dic[l]:
                penal = p(sub)
                if opt[i] == opt[i - l] + penal:
                    palabras.append(sub)
                    i -= l
                    break
        else:

            return False, []  # Si no se encontró una palabra válida.

    palabras.reverse()
    return palabras


def procesar_archivo(input_file, dic):
    with Path(input_file).open(encoding="utf8") as f:
        for linea in f:
            txt = "".join(ch for ch in linea if not ch.isspace()).lower()  # Normalizar
            if not txt:  # Línea vacía
                print(f"No es un mensaje")
                continue
            ok, segmentacion = dp(txt, dic)
            if ok:
                print(SEPARADOR.join(segmentacion))
            else:
                print(f"No es un mensaje")


if __name__ == "__main__":
    # 0. Comprobar argumentos
    if len(sys.argv) != 2:
        print("Uso: `python3 tp2.py <ruta_archivo>`")
        sys.exit(1)

    # 1. Comprobar existencia del archivo
    file = Path(sys.argv[1])
    if not file.is_file():
        print(f"{file} no existe")
        sys.exit(1)

    # 2. Cargar diccionario desde archivo
    dic = cargar_diccionario_pickle(RUTA_DICT)
    excepciones = {"a", "y", "o"}  # Las más frecuentes de una letra.

    # 3. Procesar el archivo de entrada
    procesar_archivo(file, dic)
