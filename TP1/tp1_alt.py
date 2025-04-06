START, END = 0, 1


def encontrar_sospechoso(timestamps_with_errors, timestamps):
    asignaciones = {}
    timestamps_with_errors.sort(key=lambda x: (x[START] - x[END], x[START] + x[END]))
    timeframes = [(mid - error, mid + error) for mid, error in timestamps_with_errors]

    i = 0
    for timestamp in timestamps:
        while i < len(timeframes):
            if timestamp < timeframes[i][START]:
                print(f"No es el sospechoso correcto")
                return False
            asignaciones[timestamp] = timeframes[i]
            i += 1
            break

    for timestamp, timeframe in asignaciones.items():
        print(f"{timestamp} --> [{timeframe[START]}, {timeframe[END]}]")
    return True
