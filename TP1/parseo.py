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