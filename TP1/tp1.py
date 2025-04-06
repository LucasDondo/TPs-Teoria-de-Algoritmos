from heapq import heappush, heappop

T, E = 0, 1


def encontrar_sospechoso(I, S):
    """
    Asigna cada timpestrap del sospechoso de `S` al intervalo que mejor se ajusta de `I`.

    **Args:**
        - `I` (List[Tuple[int, int]]): Lista de intervalos (t_i, e_i)
        - `S` (List[int]): Lista de timpestraps del sospechoso

    **Precondiciones:**
        - `I` y `S` tienen igual cantidad de elementos.
        - `S` está ordenado de menor a mayor.

    **Retorno:**
        - bool: `True` si se pudo asignar cada timpestrap a un intervalo, `False` en caso contrario.
    """
    # Ordena intervalos por límite inferior (t_i - e_i)
    I_sorted = sorted(I, key=lambda x: x[0] - x[1])  # O(n log n)

    asignaciones = {}
    i = 0  # Índice para intervalos

    heap = []  # Heap minimal de intervalos por límite superior [(t + e, t, e), ...]
    for s in S:  # O(n)
        # Añade al heap todos los intervalos que pueden cubrir s
        while i < len(I_sorted):
            t, e = I_sorted[i]
            lim_inf, lim_sup = t - e, t + e
            if lim_inf > s:
                break
            # Guarda intervalos que pueden cubrir s
            heappush(heap, (lim_sup, t, e))  # O(log n)
            i += 1

        # Si no hay intervalos que cubran s, devuelve False
        if not heap:
            print("No es el sospechoso correcto")
            return False

        # Asigna el intervalo con menor límite superior
        _, t, e = heappop(heap)  # O(log n)
        asignaciones[s] = t, e

    for s, te in asignaciones.items():
        print(f"{s} --> {te[T]} ± {te[E]}")
    return True
