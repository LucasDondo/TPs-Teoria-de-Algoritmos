import sys
from utils import leer_grafo, precomputar_todas_las_distancias, distancia_maxima


def clustering_diametro_min(grafo, k):
    vertices = grafo.obtener_vertices()
    vertices.sort(key=lambda v: -len(grafo.adyacentes(v)))

    dist = precomputar_todas_las_distancias(grafo)

    mejor = [[] for _ in range(k)]
    for i, v in enumerate(vertices):
        mejor[i % k].append(v)

    diam_mejor = max(distancia_maxima(cluster, dist) for cluster in mejor)

    mejor, diametro = clustering_bt(
        grafo, vertices, 0, k, mejor, [[] for _ in range(k)], 0, diam_mejor, dist
    )
    return mejor, diametro


def clustering_bt(
    grafo, vertices, i, k, mejor, parcial, diam_parcial, diam_mejor, dist
):
    if i == len(vertices):
        if diam_parcial < diam_mejor:
            return [c.copy() for c in parcial], diam_parcial
        return mejor, diam_mejor

    if diam_parcial >= diam_mejor:
        return mejor, diam_mejor

    v = vertices[i]
    posibles_clusters = (
        [i] if i < k else range(k)
    )  # Permitimos asignar a cualquier cluster

    for j in posibles_clusters:
        parcial[j].append(v)
        diam_j = distancia_maxima(parcial[j], dist)
        nuevo_diam_parcial = max(diam_parcial, diam_j)

        if nuevo_diam_parcial < diam_mejor:
            candidato, diam_candidato = clustering_bt(
                grafo,
                vertices,
                i + 1,
                k,
                mejor,
                parcial,
                nuevo_diam_parcial,
                diam_mejor,
                dist,
            )
            if diam_candidato < diam_mejor:
                mejor = candidato
                diam_mejor = diam_candidato

        parcial[j].pop()

    return mejor, diam_mejor


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Uso: python tp3_backtracking.py <archivo_grafo> <k>")
        sys.exit(1)

    archivo_grafo = sys.argv[1]
    k = int(sys.argv[2])

    grafo = leer_grafo(archivo_grafo)
    clusters, diametro = clustering_diametro_min(grafo, k)

    print(f"Clusters encontrados (k={k}):")
    for i, cluster in enumerate(clusters):
        print(f"Cluster {i + 1}: {cluster}")
    print(f"Diámetro mínimo: {diametro}")
