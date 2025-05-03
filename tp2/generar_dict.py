import pickle
from pathlib import Path
from collections import defaultdict
from utils import cargar_diccionario_txt, PALABRAS_FRECUENTES

def guardar_diccionario_pickle(diccionario: set, ruta: str | Path) -> None:
    by_len = defaultdict(set)
    for w in diccionario:
        by_len[len(w)].add(w)

    # Agregar palabras frecuentes al diccionario (parche)  
    for w in PALABRAS_FRECUENTES:  
        by_len[len(w)].add(w)

    with open(ruta, 'wb') as f:  # Abre el archivo en modo binario
        # Serializar el defaultdict directamente
        pickle.dump(by_len, f)  # Guardar el dict con sets

def main():  
    # Cargar diccionario desde archivo de texto  
    diccionario = cargar_diccionario_txt("0_palabras_todas.txt")  
    # Guardarlo en formato pickle
    nombre_archivo = "dict.pkl"
    guardar_diccionario_pickle(diccionario, nombre_archivo)
    print(f"Diccionario guardado en {nombre_archivo}")

if __name__ == "__main__":  
    main()