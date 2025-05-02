from collections import defaultdict
from math import inf
from pathlib import Path
from utils import cargar_diccionario_txt
import sys

# ------------------------------------------------------------------ #
# Config
# ------------------------------------------------------------------ #
RUTA_DICT = "0_palabras_todas.txt"
SEPARADOR = " | "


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
# Algoritmo de ruptura óptima con penalizaciones
# ------------------------------------------------------------------ #
def word_break(texto, dic, exc = None, min_len = 2):  
    exc = exc or set()  

    # Filtrar por longitud mínima salvo excepciones  
    dic_filtrado = {w for w in dic if len(w) >= min_len or w in exc}  
    if not dic_filtrado:  
        return False, []  

    # Agrupar por longitud  
    by_len = defaultdict(set)  
    for w in dic_filtrado:  
        by_len[len(w)].add(w)  
    largos = sorted(by_len.keys(), reverse=True)  

    n = len(texto)  
    # dp[i] = (penal_total, n_pal)  
    dp = [(inf, inf) for _ in range(n + 1)]  
    dp[0] = (0, 0)  # Estado base  

    # Construcción de la tabla dp  
    for i in range(1, n + 1):  
        for L in largos:  
            if L > i:  
                continue  
            j = i - L  
            if dp[j][0] == inf:  # Prefijo imposible  
                continue  
            
            sub = texto[j:i]  
            if sub in by_len[L]:  
                penal = coste_palabra(sub, exc)  
                # Cálculo de la penalización acumulada  
                cand_penal, cand_n_pal = dp[j][0] + penal, dp[j][1] + 1  

                if (cand_penal, cand_n_pal) < dp[i]:  # Comparar por penal_total y n_pal  
                    dp[i] = (cand_penal, cand_n_pal)  

    # Evaluar si hay solución  
    if dp[n][0] == inf:  
        return False, []  

    # Llamar a la función de reconstrucción  
    palabras = reconstruir_solucion(dp, texto, by_len, exc, largos)  
    
    return True, palabras  


# ------------------------------------------------------------------ #
# Reconstruir solución
# ------------------------------------------------------------------ #
def reconstruir_solucion(dp, texto, by_len, exc, largos):  
    palabras = []  
    i = len(texto)  

    while i > 0:  
        for L in largos:  
            if L > i:  
                continue  
            j = i - L  
            sub = texto[j:i]  
            if sub in by_len[L]:  
                penal = coste_palabra(sub, exc)  
                # Asegurarse de que la penalización coincide  
                if dp[j][0] + penal == dp[i][0]:  
                    palabras.append(sub)  
                    i = j  # Desplazarse hacia la izquierda  
                    break  

    palabras.reverse()  
    return palabras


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
                print(SEPARADOR.join(segmentacion))
            else:
                print(f"No es un mensaje")


# --------------------------------------------------------------------------- #
# Main
# --------------------------------------------------------------------------- #
if __name__ == "__main__":
    # 0. Comprobar argumentos
    if len(sys.argv) != 2:
        print("Uso: python3 tp2.py <ruta_archivo>")
        sys.exit(1)
    # 1. Comprobar existencia del archivo
    archivo = Path(sys.argv[1])
    if not archivo.is_file():
        print(f"El archivo {archivo} no existe.")
        sys.exit(1)
    
    # 2. Cargar diccionario desde archivo
    diccionario = cargar_diccionario_txt(RUTA_DICT)
    excepciones = {"a", "y", "o"}  # las más frecuentes de 1 letra

    # 3. Procesar el archivo de entrada
    procesar_archivo(archivo, diccionario, exc=excepciones, min_len=2)