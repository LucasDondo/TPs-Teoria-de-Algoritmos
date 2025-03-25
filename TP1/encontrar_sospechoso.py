def encontrar_sospechoso(timestamps, sospechosos):
    timestamps_ordenados = sorted(timestamps, key=lambda x:x[0] - x[1])

    #(60, 30)  40   -->  30 < 40 < 90

    asignaciones = []
    i = 0
    for sospechoso in sospechosos:
        if sospechoso > (timestamps_ordenados[i][0] - timestamps_ordenados[i][1]) and sospechoso < (timestamps_ordenados[i][0] + timestamps_ordenados[i][1]):
            #print(f"{sospechoso} lo asigno a {timestamps_ordenados[i][0] - timestamps_ordenados[i][1]}-{(timestamps_ordenados[i][0] + timestamps_ordenados[i][1])}")
            print(f"{sospechoso} lo asigno a {timestamps_ordenados[i]}")
            i +=1
            continue
        else:
            print("No es la rata")
            return False
   
    return True



timestamps = [(908,66),(845,30),(728,97),(807,97),(624,40)]
sospechosos = [46,560,600,890,998]


encontrar_sospechoso(timestamps, sospechosos)



