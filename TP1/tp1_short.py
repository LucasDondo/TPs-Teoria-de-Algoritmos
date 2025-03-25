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

def encontrar_sospechoso(transacciones_sospechosas, transacciones_del_sospechoso):
    transacciones_sospechosas = sorted(transacciones_sospechosas, key=lambda x: x[1])
    asignaciones = set()

    salida = dict()
    for transaccion_del_sospechoso in transacciones_del_sospechoso:
        salida[transaccion_del_sospechoso] = ""

    for transaccion_sospechosa in transacciones_sospechosas:
        transaccion_sospechosa_inicio = (
            transaccion_sospechosa[0] - transaccion_sospechosa[1]
        )
        transaccion_sospechosa_fin = (
            transaccion_sospechosa[0] + transaccion_sospechosa[1]
        )

        hay_relacion = False
        for transaccion_del_sospechoso in transacciones_del_sospechoso:
            if (
                transaccion_sospechosa_inicio <= transaccion_del_sospechoso
                and transaccion_del_sospechoso <= transaccion_sospechosa_fin
                and transaccion_del_sospechoso not in asignaciones
            ):
                salida[transaccion_del_sospechoso] = f"{transaccion_del_sospechoso} --> {transaccion_sospechosa[0]} ± {transaccion_sospechosa[1]}\n"
                hay_relacion = True
                asignaciones.add(transaccion_del_sospechoso)
                break

        if not hay_relacion:
            return False, "".join(salida.values())
    
    return True, "".join(salida.values())

testear_archivos(["./tests/in/50-es.txt"])