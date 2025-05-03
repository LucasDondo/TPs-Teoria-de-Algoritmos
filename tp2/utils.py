import json
import pickle
from pathlib import Path  
from typing import Dict, Set

PALABRAS_FRECUENTES = {  
    "a", "y", "o", "e",       # conjunciones/​preposiciones 1‑letra  
    "el", "la", "los", "las",  
    "un", "una", "unos", "unas",  
    "al", "del",              # contracciones  
} 

# ------------------------------------------------------------------ #
# util: leer diccionario .txt (una palabra por línea)
# ------------------------------------------------------------------ #
def cargar_diccionario_txt(ruta: str | Path, minus: bool = True) -> Set[str]:
    ruta = Path(ruta).expanduser()
    with ruta.open(encoding="utf8") as f:
        diccionario = {l.strip().lower() if minus else l.strip() for l in f if l.strip()} 
        diccionario.update(PALABRAS_FRECUENTES) # parche
        return diccionario

# ------------------------------------------------------------------ #
# util: leer mensaje .txt (una línea)
# ------------------------------------------------------------------ #

def leer_mensaje_txt(ruta: str | Path, minusculas: bool = True) -> str:  
    """  
    Devuelve el contenido del archivo como una sola línea, sin espacios.  

    • Se eliminan saltos de línea, tabs y espacios intermedios.  
    • Si `minusculas` es True (default) se normaliza a minúsculas.  
    """  
    ruta = Path(ruta).expanduser()  
    texto = ruta.read_text(encoding="utf8")   
    sin_espacios = "".join(ch for ch in texto if not ch.isspace())  
    return sin_espacios.lower() if minusculas else sin_espacios


def cargar_diccionario_json(path: str | Path) -> Dict[int, Set[str]]:  
    with open(path, 'r', encoding='utf8') as f:  
        by_len = json.load(f)  
        # Convertir las listas a sets para uso posterior  
        return {int(k): set(v) for k, v in by_len.items()}


def cargar_diccionario_pickle(ruta: str | Path):  
    with open(ruta, 'rb') as f:  
        return pickle.load(f)  # Cargar el dict con sets