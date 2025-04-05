START, END = 0, 1


def encontrar_sospechoso(timestamps_with_errors, timestamps):
    timestamps_with_errors.sort(key=lambda x: (x[START] - x[END], x[START] + x[END]))
    timeframes = [(mid - error, mid + error) for mid, error in timestamps_with_errors]

    i = 0
    for timestamp in timestamps:
        while i < len(timeframes):
            if timestamp < timeframes[i][START]:
                return False
            i += 1
            break

    return True
