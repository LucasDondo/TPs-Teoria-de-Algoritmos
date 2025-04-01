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

    **Postcondiciones:**
        Tuple[bool, str]:
            - bool: `True` si se pudo asignar cada timpestrap a un intervalo, `False` en caso contrario.
            - str: Asignaciones de timpestraps a intervalos en formato `s --> t ± e\\n`
    """
    # Ordena intervalos por límite inferior (t_i - e_i)
    I_sorted = sorted(I, key=lambda x: x[0] - x[1]) # O(n log n)
    
    heap = [] # Heap minimal de intervalos por límite superior [(t + e, t, e), ...]
    asignaciones = ""
    i = 0  # Índice para intervalos
    
    for s in S: # O(n)
        # Añade al heap todos los intervalos que pueden cubrir s
        while i < len(I_sorted): # O(1) amortizado (i < n)
            t, e = I_sorted[i]
            lim_inf, lim_sup = t - e, t + e
            if lim_inf > s: break
            # Guarda intervalos que pueden cubrir s
            heappush(heap, (lim_sup, t, e)) # O(log n)
            i += 1
        
        # Descarta intervalos que no pueden cubrir s
        while heap and heap[0][0] < s: # O(1) amortizado
            heappop(heap) # O(log n)
        
        if not heap: return False, ""
        
        # Asigna el intervalo con menor límite superior
        _, t, e = heappop(heap)
        asignaciones += f"{s} --> {t} ± {e}\n"
    
    return True, asignaciones