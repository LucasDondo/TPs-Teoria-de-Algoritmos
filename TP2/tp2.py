from utils import get_words_by_len, get_txt_lines_from_stdin
from math import inf
import sys
import os

SEPARADOR = " "


# Penalización de la palabra.
def p(word):
    match len(word):
        case 1:
            return 2
        case 2:
            return 1
        case default:
            return 0


def word_break(txt, dic):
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

            return [] # No se encontró una palabra válida

    palabras.reverse()
    return palabras


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Uso: `python3 tp2.py listado_de_palabras.txt < cadenas_a_descifrar.txt`")
        sys.exit(1)

    if not os.path.isfile(sys.argv[1]):
        print(f"El archivo {sys.argv[1]} no existe.")
        sys.exit(1)

    words_by_len = get_words_by_len(sys.argv[1])

    if sys.stdin.isatty():
        print("No se ha recibido un archivo de entrada para descifrar.")
        sys.exit(1)

    txt_lines = get_txt_lines_from_stdin(sys.stdin)

    for line in txt_lines:
        ok, message = word_break(line, words_by_len)
        if ok:
            print(SEPARADOR.join(message))
        else:
            print(f"No es un mensaje")