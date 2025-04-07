import os
import random


def generar_y_guardar_datos_solapamiento(
    n, es_sospechoso, nombre_archivo, alto_solapamiento=False
):
    """
    Genera intervalos y timestamps, y los guarda en un archivo de texto.

    Args:
        n (int): Cantidad de intervalos y timestamps.
        es_sospechoso (bool): Si True, todos los timestamps estarán dentro de algún intervalo.
        nombre_archivo (str): Nombre del archivo de salida (sin extensión).
        alto_solapamiento (bool): Si True, los intervalos estarán mayormente solapados.
    """
    intervalos = []
    sospechosos = []

    if n < 100:
        rango_t = (200, 1000)
        rango_e = (10, 100)
        extra = 50
    else:
        rango_t = (1000, 7000)
        rango_e = (50, 500)
        extra = 200

    # Definimos el grado de solapamiento según el parámetro booleano
    indice_solapamiento = 0.9 if alto_solapamiento else 0.0

    base = random.randint(*rango_t)
    prev_e = 0

    for _ in range(n):
        e = random.randint(*rango_e)

        if indice_solapamiento == 0.0:
            # No debe haber solapamiento
            t = base + prev_e + e + extra
            if t > rango_t[1]:  # Si se pasa del rango permitido, reiniciamos
                base = random.randint(*rango_t)
                t = base + prev_e + e + extra
        else:
            # Solapamiento controlado
            paso_max = (1.0 - indice_solapamiento) * (rango_t[1] - rango_t[0]) / n
            paso = int(paso_max)
            t = base + random.randint(0, max(paso, 1))

        base = t
        prev_e = e

        intervalos.append((t, e))

        if es_sospechoso:
            s = random.randint(t - e, t + e)
        else:
            fuera = random.choice([True, False])
            if fuera:
                s = t + e + random.randint(1, extra)
            else:
                s = t - e - random.randint(1, extra)
        sospechosos.append(s)

    sospechosos.sort()

    # Crear carpeta si no existe
    ruta = "Datos"
    if not os.path.exists(ruta):
        os.makedirs(ruta)

    path_completo = os.path.join(ruta, f"{nombre_archivo}.txt")
    with open(path_completo, "w") as f:
        for t, e in intervalos:
            f.write(f"{t},{e}\n")
        for s in sospechosos:
            f.write(f"{s}\n")

    print(f"Archivo guardado en: {path_completo}")


generar_y_guardar_datos_solapamiento(
    5000,
    es_sospechoso=True,
    alto_solapamiento=True,
    nombre_archivo="ej_sospechoso_solapado",
)
