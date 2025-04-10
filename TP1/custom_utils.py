import numpy as np
import random


def custom_sets_generator(n, si_asignable, indice_solapamiento):
    """
     Genera intervalos y timestamps con solapamiento controlado.

    Args:
        n (int): Número de intervalos/timestamps.
        si_asignable (bool): True si todos los timestamps deben ser asignables.
        indice_solapamiento (float): 0 (sin solapamiento) a 1 (solapamiento máximo).

    Returns:
        Tuple[List[Tuple[int, int]], List[int]]: (intervalos, timestamps)
    """
    # Validación
    if n < 1:
        return [], []
    indice = max(0, min(1, indice_solapamiento))

    # Parámetros autoajustables
    RANGO = int(np.log(n) * 1000)  # Rango de los centros (logarítmico)
    MARGEN_BASE = 20 + (150 * indice)  # Margen base (crece con indice)
    CLUSTERS = max(3, int(n**0.33))  # Nº clusters (crece suavemente con n)

    # Distribución de centros
    if indice < 0.2:
        centros = np.linspace(0, RANGO * 0.9, n, dtype=int)
    else:
        cluster_centers = np.linspace(0, RANGO, CLUSTERS)
        centros = [
            int(
                np.clip(
                    random.gauss(
                        random.choice(cluster_centers), RANGO / (CLUSTERS * 3)
                    ),
                    0,
                    RANGO,
                )
            )
            for _ in range(n)
        ]

    # Márgenes dinámicos
    margenes = [max(1, int(MARGEN_BASE * random.uniform(0.8, 1.3))) for _ in range(n)]
    intervalos = list(zip(centros, margenes))

    # 2. Generación de timestamps
    S = []
    if si_asignable:
        # Asignación DIRECTA: 1 timestamp por intervalo
        S = [random.randint(t - e, t + e) for t, e in intervalos]
    else:
        # Modo aleatorio (90% dentro, 10% fuera)
        for _ in range(n):
            if random.random() < 0.9:
                t, e = random.choice(intervalos)
                S.append(random.randint(t - e, t + e))
            else:
                S.append(
                    random.choice(
                        [
                            random.randint(-1000, 0),
                            random.randint(RANGO + 1, RANGO + 1000),
                        ]
                    )
                )

    return intervalos, sorted(S)


def get_sets(archivo):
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