def process_file(file_path):
    list_xy = []
    list_x = []

    with open(file_path, 'r') as file:
        for line in file:
            line = line.strip()
            if ',' in line:
                # Split the line at the comma and convert to tuple
                x, y = line.split(',')
                list_xy.append((int(x), int(y)))
            else:
                list_x.append(int(line))

    return list_xy, list_x

if __name__ == "__main__":
    for i in [5, 10, 50, 100, 500, 1000, 5000]:
        filename = f"./casos-de-prueba/{i}-es.txt"
        list_xy, list_x = process_file(filename)
        print(f"\n{filename}:")
        print(f"\n{list_xy},\n{list_x}")

        filename = f"./casos-de-prueba/{i}-no-es.txt"
        list_xy, list_x = process_file(filename)
        print(f"\n{filename}:")
        print(f"\n{list_xy},\n{list_x}")