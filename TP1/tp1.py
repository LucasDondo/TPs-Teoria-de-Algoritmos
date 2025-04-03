from heapq import heappush, heappop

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
        - Tuple[bool, str]:
            - bool: `True` si se pudo asignar cada timpestrap a un intervalo, `False` en caso contrario.
            - str: Asignaciones de timpestraps a intervalos en formato `s --> t ± e\\n`
    """
    # Ordena intervalos por límite inferior (t_i - e_i)
    I_sorted = sorted(I, key=lambda x: x[0] - x[1]) # O(n log n)
    
    asignaciones = ""
    i = 0  # Índice para intervalos
    
    heap = [] # Heap minimal de intervalos por límite superior [(t + e, t, e), ...]
    for s in S: # O(n)
        # Añade al heap todos los intervalos que pueden cubrir s
        while i < len(I_sorted):
            t, e = I_sorted[i]
            lim_inf, lim_sup = t - e, t + e
            if lim_inf > s: break
            # Guarda intervalos que pueden cubrir s
            heappush(heap, (lim_sup, t, e)) # O(log n)
            i += 1

        # Si no hay intervalos que cubran s, retorna False
        if not heap: return False, ""
        
        # Asigna el intervalo con menor límite superior
        _, t, e = heappop(heap) # O(log n)
        asignaciones += f"{s} --> {t} ± {e}\n"
    
    return True, asignaciones

"""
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
"""