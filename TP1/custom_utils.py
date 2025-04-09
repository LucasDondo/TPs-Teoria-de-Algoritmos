import numpy as np
import random


def custom_sets_generator(n, si_asignable, indice_solapamiento):
    """
    Genera intervalos y timestamps con solapamiento controlado de manera intuitiva.

    Args:
        n (int): Número de intervalos/timestamps.
        si_asignable (bool): True si todos los timestamps deben ser asignables.
        indice_solapamiento (float): 0 (sin solapamiento) a 1 (solapamiento máximo).

    Returns:
        Tuple[List[Tuple[int, int]], List[int]]: (intervalos, timestamps)
    """
    # Asegurar que el índice esté en [0, 1]
    indice_solapamiento = max(0, min(1, indice_solapamiento))

    # 1. Generar intervalos base secuenciales (sin solapamiento)
    t_base = np.linspace(0, n * 100, n, dtype=int)  # Centros equidistantes
    e_base = 5

    # 2. Modificar intervalos según el índice de solapamiento
    t_final = []
    e_final = []
    for i in range(n):
        # Perturbar el centro según el índice de solapamiento
        perturbacion = int((indice_solapamiento**2) * 500 * random.uniform(-1, 1))
        t_new = t_base[i] + perturbacion

        # Aumentar el margen según el índice de solapamiento
        e_new = e_base + int(indice_solapamiento * 200)

        t_final.append(t_new)
        e_final.append(e_new)

    # 3. Generar timestamps coherentes
    if si_asignable:
        S = [random.randint(t - e, t + e) for t, e in zip(t_final, e_final)]
    else:
        S = [random.randint(t - e, t + e) for t, e in zip(t_final, e_final)]
        # Forzar al menos un timestamp fuera de todos los intervalos
        S[0] = max(t + e for t, e in zip(t_final, e_final)) + 100

    # 4. Ordenar y retornar
    I = list(zip(t_final, e_final))
    S_sorted = sorted(S)

    return I, S_sorted


def get_sets(file_path):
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
