import sys
from heapq import heappush, heappop

T, E, LIM_SUP = 0, 1, 0


def get_timestamps(file_path):
    timeframes = []
    timestamps = []

    with open(file_path, "r") as file:
        for line in file:
            line = line.strip()
            if "," in line:
                x, y = line.split(",")
                timeframes.append((int(x), int(y)))
            else:
                timestamps.append(int(line))

    return timeframes, timestamps


def es_la_rata(timeframes, timestamps):
    """
    Siendo...
    - `timeframes` una lista de intervalos temporales en los que se hizo una transacción sospechosa, dados por `(t, e)`, donde `t` es el timestamp y `e` el margen de error.
    - `timestamps` una lista de los los timestamps `t` en que el sospechoso hizo una transacción.

    Retorna `True` si el sospechoso es en efecto la rata, `False` en caso contrario.
    - Es la rata si cada timestamp se puede relacionar con una transacción sospechosa de `timeframes` (usando un timeframe distinto por cada timestamp).
    - No es la rata si no ocurre lo anterior.
    """
    # Ordena `timeframes` por límite inferior:
    timeframes = sorted(timeframes, key=lambda x: x[T] - x[E])  # O(n log n)

    asignaciones = {}
    candidatos = []  # Heap minimal de timeframes por límite superior.
    i = 0  # Índice para recorrer `timeframes`.

    for timestamp in timestamps:  # O(n)
        # Añade al heap todos los timeframes que podrían ser asignados a `timestamp`:
        while i < len(timeframes):
            timeframe = timeframes[i]
            lim_inf, lim_sup = timeframe[T] - timeframe[E], timeframe[T] + timeframe[E]

            if lim_inf > timestamp:
                break

            heappush(candidatos, (lim_sup, timeframe))  # O(log n)
            i += 1

        # Si no hay ningún candidato posible o el candidato no es compatible...
        if not candidatos or candidatos[0][LIM_SUP] < timestamp:
            print("No es el sospechoso")
            return False

        # Asigna a `timestamp` el candidato con menor límite superior:
        _, timeframe = heappop(candidatos)  # O(log n)
        asignaciones[timestamp] = timeframe

    for timestamp, timeframe in asignaciones.items():
        print(f"{timestamp} --> {timeframe[T]} ± {timeframe[E]}")
    return True


if __name__ == "__main__":
    timestamps_with_errors, timestamps = get_timestamps(sys.argv[1])
    es_la_rata(timestamps_with_errors, timestamps)
