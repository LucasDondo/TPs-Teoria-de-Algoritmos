from utils import cargar_diccionario_json, PALABRAS_FRECUENTES

def chequeo_basico(dic):  
    must = PALABRAS_FRECUENTES
    faltan = set()
    for w in must:
        if len(w) not in dic or w not in dic[len(w)]:
            faltan.add(w)
    if faltan:
        print(f"Faltan palabras frecuentes: {faltan}")
    else:
        print("Chequeo básico: OK")

if __name__ == "__main__":  
    # Cargar diccionario desde archivo de texto  
    diccionario = cargar_diccionario_json("dict.json")
    # Realizar chequeo básico
    chequeo_basico(diccionario)