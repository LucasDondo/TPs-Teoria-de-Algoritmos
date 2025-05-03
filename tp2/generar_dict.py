import pickle
from pathlib import Path
from collections import defaultdict
import sys
from utils import cargar_diccionario_txt

PALABRAS_FRECUENTES = {  
    "a", "y", "o", "e",       # conjunciones/​preposiciones 1‑letra  
    "el", "la", "los", "las",  
    "un", "una", "unos", "unas",  
    "al", "del",              # contracciones  
}

def guardar_diccionario_pickle(diccionario, ruta):
    by_len = defaultdict(set)
    for w in diccionario:
        by_len[len(w)].add(w)

    # Agregar palabras frecuentes al diccionario (parche)  
    # for w in PALABRAS_FRECUENTES:  
    #     by_len[len(w)].add(w)

    with open(ruta, 'wb') as f:  # Abre el archivo en modo binario
        # Serializar el defaultdict directamente
        pickle.dump(by_len, f)  # Guardar el dict con sets

if __name__ == "__main__":  
    if(len(sys.argv) != 2):
        print("Uso: python3 generar_dict.py <ruta_archivo>")
        sys.exit(1)
    # 1. Comprobar existencia del archivo
    archivo = Path(sys.argv[1])
    if not archivo.is_file():
        print(f"El archivo {archivo} no existe.")
        sys.exit(1)
    # 2. Cargar diccionario desde archivo
    diccionario = cargar_diccionario_txt(archivo)
    # 3. Guardar el diccionario en formato pickle en ruta ./dict/<nombre_archivo>.pkl
    nombre_archivo = archivo.stem  # Nombre del archivo sin extensión
    ruta_dict = Path(f"./dict/{nombre_archivo}.pkl")
    ruta_dict.parent.mkdir(parents=True, exist_ok=True)  # Crear directorio si no existe
    guardar_diccionario_pickle(diccionario, ruta_dict)
