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
def coste_palabra(pal):
    """
    • Si len(pal) == 1                              → 2
    • Si len(pal) == 2                              → 1
    • Largos ≥3                                     → 0
    """
    n = len(pal)

    match n:
        case 1:
            return 2
        case 2:
            return 1
        case default:
            return 0


# ------------------------------------------------------------------ #
# Algoritmo de ruptura óptima con penalizaciones
# ------------------------------------------------------------------ #
def word_break(texto, dict):

    largos = sorted(dict.keys(), reverse=True)  
    n = len(texto)

    # opt[i] = min(opt[i], opt[i-l] + penalizacion[i-l:i])
    opt = [inf for _ in range(n + 1)]  
    opt[0] = 0  # Estado base  

    # Construcción de la tabla opt  
    for i in range(1, n + 1):
        for l in largos:  
            if l > i:  
                continue
            sub = texto[i-l:i]  
            if sub in dict[l]:  
                penal = coste_palabra(sub)  
                opt[i] = min(opt[i], opt[i-l] + penal)

    # Evaluar si hay solución  
    if opt[n] == inf:  
        return False, []

    # Llamar a la función de reconstrucción  
    palabras = reconstruir_solucion(opt, texto, dict, largos)  
    
    return True, palabras  


# ------------------------------------------------------------------ #
# Reconstruir solución
# ------------------------------------------------------------------ #
def reconstruir_solucion(opt, texto, dict, largos):  
    palabras = []  
    i = len(texto)  

    while i > 0:  
        for l in largos:  
            if l > i:  
                continue  
            sub = texto[i-l:i]
            if sub in dict[l]:
                penal = coste_palabra(sub)  
                if opt[i] == opt[i-l] + penal:  
                    palabras.append(sub)  
                    i -= l  
                    break
        else:
            # No se encontró una palabra válida  
            return False, []

    palabras.reverse()  
    return palabras


# ------------------------------------------------------------------ #
# Procesar línea por línea
# ------------------------------------------------------------------ #
def procesar_archivo(input_file, dict):
    with Path(input_file).open(encoding="utf8") as f:
        for linea in f:
            mensaje = "".join(ch for ch in linea if not ch.isspace()).lower()  # Normalizar
            if not mensaje:  # Línea vacía
                print(f"No es un mensaje")
                continue
            ok, segmentacion = word_break(mensaje, dict)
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
    procesar_archivo(archivo, diccionario)