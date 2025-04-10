import sys
from custom_utils import get_sets
from heapq import heappush, heappop

T, E, LIM_SUP = 0, 1, 0


def es_la_rata(intervalos, timestamps, print_out=True):
    """
    Argumentos:
    - `intervalos` una lista de intervalos temporales en los que se hizo una transacción sospechosa, dados por `(t, e)`, donde `t` es el timestamp y `e` el margen de error.
    - `timestamps` una lista de los los timestamps `t` en que el sospechoso hizo una transacción.
    - `print_out` un booleano que indica si se debe imprimir la salida.

    Retorna `True` si el sospechoso es en efecto la rata, `False` en caso contrario.
    - Es la rata si cada timestamp se puede relacionar con una transacción sospechosa de `intervalos` (usando un timeframe distinto por cada timestamp).
    - No es la rata si no ocurre lo anterior.
    """
    # Ordena `intervalos` por límite inferior:
    intervalos = sorted(intervalos, key=lambda x: x[T] - x[E])  # O(n log n)

    asignaciones = {}
    candidatos = []  # Heap minimal de intervalos por límite superior.
    i = 0  # Índice para recorrer `intervalos`.

    for timestamp in timestamps:  # O(n)
        # Añade al heap todos los intervalos que podrían ser asignados a `timestamp`:
        while i < len(intervalos):
            intervalo = intervalos[i]
            lim_inf, lim_sup = intervalo[T] - intervalo[E], intervalo[T] + intervalo[E]

            if lim_inf > timestamp:
                break

            heappush(candidatos, (lim_sup, intervalo))  # O(log n)
            i += 1

        # Si no hay ningún candidato posible o el candidato no es compatible...
        if not candidatos or candidatos[0][LIM_SUP] < timestamp:
            if print_out:
                print("No es el sospechoso")
            return False

        # Asigna a `timestamp` el candidato con menor límite superior:
        _, intervalo = heappop(candidatos)  # O(log n)
        asignaciones[timestamp] = intervalo

    if print_out:
        for timestamp, intervalo in asignaciones.items():
            print(f"{timestamp} --> {intervalo[T]} ± {intervalo[E]}")
    return True


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Comando a ejecutar: `python3 tp1.py ruta/a/entrada.txt`")
        sys.exit(1)
    intervalos, timestamps = get_sets(sys.argv[1])
    es_la_rata(intervalos, timestamps)
