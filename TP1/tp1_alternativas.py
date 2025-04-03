import os

DIR = "./tests/in/"

def leer_archivo(archivo):
    with open(archivo, 'r') as file:
        file.readline()
        n = int(file.readline())
        timestraps = []
        for _ in range(n):
            timestrap = file.readline().strip().split(",")
            timestrap = (int(timestrap[0]), int(timestrap[1]))
            timestraps.append(timestrap)
        sospechosos = []
        while True:
            linea = file.readline().strip()
            if not linea:
                break
            sospechosos.append(int(linea))
    return timestraps, sospechosos
        
    
def obtener_archivos():
    archivos = []
    for archivo in os.listdir(DIR):
        archivos.append(f"{DIR}/{archivo}")
    return archivos

def testear_archivos(archivos):
    for archivo in archivos:
        timestraps, sospechosos = leer_archivo(archivo)
        salida = encontrar_sospechoso(timestraps, sospechosos)[1]
        with open(archivo.replace("in", "out"), 'r') as file:
            salida_esperada = file.read()
        if salida == salida_esperada:
            print(f"\033[1mTest {archivo} exitoso\033[0m")
        else:
            print(f"\033[1mTest {archivo} fallido\033[0m")
            salida_esperada_lines = salida_esperada.splitlines()
            salida_lines = salida.splitlines()
            max_lines = max(len(salida_esperada_lines), len(salida_lines))
            print(f"{'Salida esperada':<30} {'Salida obtenida':<30}")
            print("-" * 60)
            for i in range(max_lines):
                linea_esperada = salida_esperada_lines[i] if i < len(salida_esperada_lines) else ""
                linea_obtenida = salida_lines[i] if i < len(salida_lines) else ""
                if linea_esperada != linea_obtenida:
                    print(f"\033[91m{linea_esperada:<30}\033[0m \033[92m{linea_obtenida:<30}\033[0m")  # Red for expected, green for obtained
                else:
                    print(f"{linea_esperada:<30} {linea_obtenida:<30}")

""" Alternativas
def encontrar_sospechoso(I, S):
    I_sorted = sorted(I, key=lambda x: x[0] - x[1])

    asignaciones = []
    for s in S:
        min_timestramp = (0, float('inf'))
        i = 0
        while i < len(I_sorted):
            t, e = I_sorted[i]
            lim_inf, lim_sup = t - e, t + e
            if lim_inf > s:
                break
            if lim_sup < min_timestramp[1]:
                min_timestramp = (t, e)
            i += 1
        if min_timestramp[1] == float('inf'):
            return False, ""
        t, e = min_timestramp
        asignaciones.append(f"{s} --> {t} ± {e}")
        I_sorted.remove(min_timestramp)
        
    return True, "\n".join(asignaciones)


def encontrar_sospechoso(timeframes, timestamps):
    timeframes = sorted(timeframes, key=lambda x: x[0] - x[1])

    i = 0
    asignaciones = []
    for timestamp in timestamps:
        while i < len(timeframes):
            t, e = timeframes[i]
            if timestamp < t - e:
                return False, ""
            asignaciones.append(f"{timestamp} --> {t} ± {e}")
            i += 1
            break

    return True, "\n".join(asignaciones)
"""

testear_archivos(["./tests/in/5000-es.txt"])