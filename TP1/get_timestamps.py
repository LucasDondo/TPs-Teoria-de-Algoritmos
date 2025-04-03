def get_timestamps(file_path):
    timestamps_with_errors = []
    timestamps = []

    with open(file_path, 'r') as file:
        for line in file:
            line = line.strip()
            if ',' in line:
                x, y = line.split(',')
                timestamps_with_errors.append((int(x), int(y)))
            else:
                timestamps.append(int(line))

    return timestamps_with_errors, timestamps