from math import inf
from pathlib import Path
from utils import cargar_diccionario_pickle
import sys

# ------------------------------------------------------------------ #
# Config
# ------------------------------------------------------------------ #
RUTA_DICT = "dict/0_palabras_todas.pkl"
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
def word_break(texto, dict, exc = None):  
    exc = exc or set()  

    largos = sorted(dict.keys(), reverse=True)  
    n = len(texto)

    # dp[i] = min(dp[i], dp[i-L] + penalizacion[i-L:i])
    dp = [inf for _ in range(n + 1)]  
    dp[0] = 0  # Estado base  

    # Construcción de la tabla dp  
    for i in range(1, n + 1):
        for L in largos:  
            if L > i:  
                continue
            sub = texto[i-L:i]  
            if sub in dict[L]:  
                penal = coste_palabra(sub, exc)  
                dp[i] = min(dp[i], dp[i-L] + penal)

    # Evaluar si hay solución  
    if dp[n] == inf:  
        return False, []

    # Llamar a la función de reconstrucción  
    palabras = reconstruir_solucion(dp, texto, dict, exc, largos)  
    
    return True, palabras  


# ------------------------------------------------------------------ #
# Reconstruir solución
# ------------------------------------------------------------------ #
def reconstruir_solucion(dp, texto, dict, exc, largos):  
    palabras = []  
    i = len(texto)  

    while i > 0:  
        for L in largos:  
            if L > i:  
                continue  
            sub = texto[i-L:i]
            if sub in dict[L]:
                penal = coste_palabra(sub, exc)  
                if dp[i] == dp[i-L] + penal:  
                    palabras.append(sub)  
                    i -= L  
                    break
        else:
            # No se encontró una palabra válida  
            return False, []

    palabras.reverse()  
    return palabras


# ------------------------------------------------------------------ #
# Procesar línea por línea
# ------------------------------------------------------------------ #
def procesar_archivo(input_file, dict, exc = None):
    with Path(input_file).open(encoding="utf8") as f:
        for linea in f:
            mensaje = "".join(ch for ch in linea if not ch.isspace()).lower()  # Normalizar
            if not mensaje:  # Línea vacía
                print(f"No es un mensaje")
                continue
            ok, segmentacion = word_break(mensaje, dict, exc)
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
    diccionario = cargar_diccionario_pickle(RUTA_DICT)
    excepciones = {"a", "y", "o"}  # las más frecuentes de 1 letra

    # 3. Procesar el archivo de entrada
    procesar_archivo(archivo, diccionario, exc=excepciones)