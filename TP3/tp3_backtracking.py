from collections import deque


def clustering_diametro_min(grafo, k):
    vertices = grafo.obtener_vertices()
    vertices.sort(key=lambda v: -len(grafo.adyacentes(v)))
    # Inicializar mejor con una asignación válida: round-robin
    mejor = [[] for _ in range(k)]
    for i, v in enumerate(vertices):
        mejor[i % k].append(v)

    diam_mejor = max(distancia_maxima(cluster, grafo) for cluster in mejor)

    mejor = clustering_bt(
        grafo, vertices, 0, k, mejor, [[] for _ in range(k)], 0, 0, diam_mejor
    )
    diametro = max(distancia_maxima(cluster, grafo) for cluster in mejor)
    return mejor, diametro


def clustering_bt(
    grafo, vertices, i, k, mejor, parcial, usados, diam_parcial, diam_mejor
):
    if i == len(vertices):
        if usados < k or hay_cluster_vacio(parcial):
            return mejor
        if diam_parcial < diam_mejor:
            return [c.copy() for c in parcial]
        return mejor

    if diam_parcial >= diam_mejor:
        return mejor

    v = vertices[i]
    for j in range(min(usados + 1, k)):  # solo uso clusters hasta el j-ésimo creado
        parcial[j].append(v)
        nuevo_usados = usados if j < usados else usados + 1
        diam_j = distancia_maxima(parcial[j], grafo)
        nuevo_diam_parcial = max(diam_parcial, diam_j)

        if nuevo_diam_parcial < diam_mejor:
            candidato = clustering_bt(
                grafo,
                vertices,
                i + 1,
                k,
                mejor,
                parcial,
                nuevo_usados,
                nuevo_diam_parcial,
                diam_mejor,
            )
            diam_candidato = max(
                distancia_maxima(cluster, grafo) for cluster in candidato
            )
            if diam_candidato < diam_mejor:
                mejor = candidato
                diam_mejor = diam_candidato

        parcial[j].pop()
    return mejor


def hay_cluster_vacio(clusters):
    return any(len(c) == 0 for c in clusters)


def bfs_grafo(grafo, origen):
    """BFS desde un vértice en el grafo, devuelve diccionario de distancias."""
    distancias = {origen: 0}
    visitados = set([origen])
    cola = deque([origen])

    while cola:
        actual = cola.popleft()
        for vecino in grafo.adyacentes(actual):
            if vecino not in visitados:
                distancias[vecino] = distancias[actual] + 1
                visitados.add(vecino)
                cola.append(vecino)
    return distancias


def distancia_maxima(cluster, grafo):
    max_dist = 0
    for v in cluster:
        distancias = bfs_grafo(grafo, v)
        for w in cluster:
            if v != w:
                if w not in distancias:
                    return float("inf")
                max_dist = max(max_dist, distancias[w])
    return max_dist
