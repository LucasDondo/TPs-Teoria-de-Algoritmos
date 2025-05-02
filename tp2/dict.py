from pathlib import Path  
dic = {l.strip().lower() for l in Path("0_palabras_todas.txt").read_text(encoding="utf8").splitlines()}  
for w in ["a", "las", "al", "as"]:  
    print(w, w in dic)  

def chequeo_basico(dic: set[str]):  
    must = {"a", "y", "o", "las", "los", "al", "del", "el", "en"}  
    faltan = sorted(w for w in must if w not in dic)  
    if faltan:  
        print("Estas palabras no están en el diccionario:", ", ".join(faltan))  
    else:  
        print("Diccionario OK (todas las palabras frecuentes presentes)")  

chequeo_basico(dic)