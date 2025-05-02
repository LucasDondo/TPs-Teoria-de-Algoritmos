from collections import defaultdict
from math import inf
from typing import Iterable, List, Tuple, Set
from pathlib import Path
from utils import cargar_diccionario_txt


# ------------------------------------------------------------------ #
# coste / penalización de cada palabra
# ------------------------------------------------------------------ #
def coste_palabra(pal, exc, penal_short = 2):
    """
    • Si la palabra está en exc (p.e. {'a','y','o'}) → 0
    • Si len(pal) == 1 y NO está en exc           → penal_short
    • Si len(pal) == 2                              → 1
    • Largos ≥3                                     → 0
    """
    n = len(pal)
    if n == 1:
        return 0 if pal in exc else penal_short
    if n == 2:
        return 1
    return 0


# ------------------------------------------------------------------ #
# ruptura óptima con penalizaciones
# ------------------------------------------------------------------ #
def word_break(texto, dic, exc = None, min_len = 2):
    exc = exc or set()

    # filtrar por longitud mínima salvo exenciones
    dic_filtrado = {w for w in dic if len(w) >= min_len or w in exc}
    if not dic_filtrado:
        return False, []

    # agrupar por longitud
    by_len = defaultdict(set)
    for w in dic_filtrado:
        by_len[len(w)].add(w)
    largos = sorted(by_len.keys(), reverse=True)

    n = len(texto)
    # dp[i] = (penal_total, n_pal, -suma_len², prev_idx)
    dp = [(inf, inf, 0, -1) for _ in range(n + 1)]
    dp[0] = (0, 0, 0, -1)  # estado base

    for i in range(1, n + 1):
        for L in largos:
            if L > i:
                continue
            j = i - L
            if dp[j][0] == inf:  # prefijo imposible
                continue
            sub = texto[j:i]
            if sub in by_len[L]:
                penal = coste_palabra(sub, exc)
                cand = (
                    dp[j][0] + penal,  # penal acumulada
                    dp[j][1] + 1,  # +1 palabra
                    dp[j][2] - L * L,  # 3º criterio
                    j,
                )  # corte
                if cand[:3] < dp[i][:3]:  # orden lexicográfico
                    dp[i] = cand

    if dp[n][0] == inf:
        return False, []

    # reconstruir
    out: List[str] = []
    i = n
    while i > 0:
        j = dp[i][3]
        out.append(texto[j:i])
        i = j
    out.reverse()
    return True, out

# ------------------------------------------------------------------ #
# Procesar línea por línea
# ------------------------------------------------------------------ #
def procesar_archivo(input_file, diccionario, exc = None, min_len = 2):
    with Path(input_file).open(encoding="utf8") as f:
        for idx, linea in enumerate(f, start=1):
            mensaje = "".join(ch for ch in linea if not ch.isspace()).lower()  # Normalizar
            if not mensaje:  # Línea vacía
                print(f"Línea {idx:02d}: No es un mensaje")
                continue
            ok, segmentacion = word_break(mensaje, diccionario, exc, min_len)
            if ok:
                print(f"Line {idx:02d}: {' | '.join(segmentacion)}")
            else:
                print(f"Line {idx:02d}: No es un mensaje")


# --------------------------------------------------------------------------- #
# Ejemplo de uso
# --------------------------------------------------------------------------- #
if __name__ == "__main__":
    # 1. Cargar diccionario desde archivo
    #diccionario = cargar_diccionario_txt("tests/corto.txt")
    diccionario = cargar_diccionario_txt("0_palabras_todas.txt")
    excepciones = {"a", "y", "o"}  # las más frecuentes de 1 letra

    # 2. Procesar el archivo de entrada
    procesar_archivo("tests/500_in.txt", diccionario, exc=excepciones, min_len=2)