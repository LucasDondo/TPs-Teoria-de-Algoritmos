def encontrar_sospechoso(timestamps, sospechosos):
    timestamps_ordenados = sorted(timestamps, key=lambda x:x[0] - x[1])

    #(60, 30)  40   -->  30 < 40 < 90

    print(timestamps_ordenados)
    for sospechoso in sospechosos:
        posibles_intervalos = []
        for timestamp in timestamps_ordenados:
            inicio, error = timestamp
            if inicio - error <= sospechoso <= inicio + error:
                posibles_intervalos.append(timestamp) 
        if not posibles_intervalos:
            print(f"Sospechoso {sospechoso} no lo puedo asignar.")
            continue

        mejor_intervalo = min(posibles_intervalos, key=lambda x: x[1])
        
        print(f"Sospechoso {sospechoso} lo asigno a {mejor_intervalo[0]} ± {mejor_intervalo[1]}")

   
    return True







timestamps = [
    (100, 30),  # timestamp 100, margen de error 30
    (200, 200),  # timestamp 200, margen de error 200
    (300, 60),  # timestamp 300, margen de error 60
    (400, 5),   # timestamp 400, margen de error 5
    (500, 23),  # timestamp 500, margen de error 23
    (600, 56),  # timestamp 600, margen de error 56
    (700, 70),  # timestamp 700, margen de error 70
    (800, 300),  # timestamp 800, margen de error 300
    (900, 54),  # timestamp 900, margen de error 54
    (1000, 10)   # timestamp 1000, margen de error 10
]

sospechosos = [125, 280, 320, 398, 509, 647, 730, 850, 980, 1000]



encontrar_sospechoso(timestamps, sospechosos)

