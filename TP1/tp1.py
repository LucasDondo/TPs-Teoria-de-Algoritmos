import sys
from heapq import heappush, heappop

T, E, LIM_SUP = 0, 1, 0


def get_timestamps(file_path):
    timestamps_with_errors = []
    timestamps = []

    with open(file_path, "r") as file:
        for line in file:
            line = line.strip()
            if "," in line:
                x, y = line.split(",")
                timestamps_with_errors.append((int(x), int(y)))
            else:
                timestamps.append(int(line))

    return timestamps_with_errors, timestamps


def encontrar_sospechoso(I, S):
    """
    Asigna cada timpestamp del sospechoso de `S` al intervalo que mejor se ajusta de `I`.

    **Args:**
        - `I` (List[Tuple[int, int]]): lista de intervalos `(timestamp, error)`
        - `S` (List[int]): lista de timpestraps del sospechoso

    **Precondiciones:**
        - `I` y `S` tienen igual cantidad de elementos.
        - `S` está ordenado de menor a mayor.

    **Retorno:**
        - bool: `True` si se pudo asignar cada timpestamp a un intervalo, `False` en caso contrario.
    """
    # Ordena intervalos por límite inferior:
    I = sorted(I, key=lambda x: x[T] - x[E])  # O(n log n)

    asignaciones = {}
    # Heap minimal de intervalos por límite superior [(t + e, t, e), ...]:
    candidatos = []
    # Índice para recorrer I:
    i = 0

    for s in S:  # O(n)
        # Añade al heap todos los intervalos que podrían ser asignados a `s`:
        while i < len(I):
            t, e = I[i]
            lim_inf, lim_sup = t - e, t + e

            if lim_inf > s:
                break

            heappush(candidatos, (lim_sup, t, e))  # O(log n)
            i += 1

        # Si no hay ningún candidato posible o el mejor candidato no es compatible...
        if not candidatos or candidatos[0][LIM_SUP] < s:
            print("No es el sospechoso.")
            return False

        # Asigna a `s` el candidato con menor límite superior:
        _, t, e = heappop(candidatos)  # O(log n)
        asignaciones[s] = t, e

    for s, (t, e) in asignaciones.items():
        print(f"{s} --> {t} ± {e}")
    return True


if __name__ == "__main__":
    timestamps_with_errors, timestamps = get_timestamps(sys.argv[1])
    encontrar_sospechoso(timestamps_with_errors, timestamps)
