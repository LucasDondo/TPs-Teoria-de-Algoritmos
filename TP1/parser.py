def get_datasets(file_path):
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