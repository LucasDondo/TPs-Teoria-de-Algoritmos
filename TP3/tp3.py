import sys
from tp3_backtracking import clustering_diametro_min
from utils import leer_grafo


def main():
    if len(sys.argv) != 3:
        print("Uso: python3 tp3.py ruta/a/grafo.csv <K>")
        return

    archivo = sys.argv[1]
    k = int(sys.argv[2])

    grafo = leer_grafo(archivo)
    clusters, diametro = clustering_diametro_min(grafo, k)

    print("Asignación:")
    for i, cluster in enumerate(clusters):
        print(f"Cluster {i} : {list(cluster)}")
    print("Maxima distancia dentro del cluster:", diametro)


if __name__ == "__main__":
    main()
