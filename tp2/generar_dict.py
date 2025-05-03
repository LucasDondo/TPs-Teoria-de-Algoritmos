import json  
from pathlib import Path  
from collections import defaultdict  
from utils import cargar_diccionario_txt, PALABRAS_FRECUENTES

def guardar_diccionario_json(diccionario: set, ruta: str | Path) -> None:  
    by_len = defaultdict(set)  
    for w in diccionario:  
        by_len[len(w)].add(w)

    # Agregar palabras frecuentes al diccionario (parche)
    for w in PALABRAS_FRECUENTES:
        by_len[len(w)].add(w)

    with open(ruta, 'w', encoding='utf8') as f:  
        # Convertir defaultdict a dict antes de serializar  
        json.dump({k: list(v) for k, v in by_len.items()}, f, ensure_ascii=False, indent=2)  

def main():  
    # Cargar diccionario desde archivo de texto  
    diccionario = cargar_diccionario_txt("0_palabras_todas.txt")  
    # Guardarlo en formato JSON  
    nombre_archivo = "dict.json"
    guardar_diccionario_json(diccionario, nombre_archivo)
    print(f"Diccionario guardado en {nombre_archivo}")

if __name__ == "__main__":  
    main()