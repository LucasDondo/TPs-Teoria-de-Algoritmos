from grafo import Grafo
import csv


def leer_grafo(path_csv):
    """
    Lee un grafo no dirigido y no pesado desde un CSV.
    El CSV debe tener dos columnas, donde cada fila representa una arista.
    Crea y devuelve un objeto Grafo.
    """
    grafo = Grafo(es_dirigido=False)

    with open(path_csv, encoding="utf8") as f:
        reader = csv.reader(f)
        for fila in reader:
            if len(fila) < 2:
                continue
            v, w = fila[0], fila[1]
            if v not in grafo.vertices:
                grafo.agregar_vertice(v)
            if w not in grafo.vertices:
                grafo.agregar_vertice(w)
            grafo.agregar_arista(v, w)
    return grafo


def get_g_weight(g: Grafo):
    weight, visited = 0, set()
    for v in g:
        for w in g.adyacentes(v):
            if w in visited:
                continue
            weight += g.peso_arista(v, w)
    return weight


# Returns the weight of the (existent/unexistent) edge `(v, u)` as if the graph was represented in an adjacency matrix.
def get_edge_weight(g: Grafo, v, u):
    if g.estan_unidos(v, u):
        return g.peso_arista(v, u)
    return 0


def get_v_strength(g: Grafo, v):
    strength = 0
    for w in g.adyacentes(v):
        strength += g.peso_arista(v, w)
    return strength


def kronecker(a, b, clusters):
    for cluster in clusters:
        if a in cluster and b in cluster:
            return 1
        if a in cluster or b in cluster:
            return 0


def get_modularity(g: Grafo, clusters):
    m, sum = get_g_weight(g), 0
    for v in g:
        for u in g:

            sum += (
                get_edge_weight(g, v, u)
                - (get_v_strength(g, v) * get_v_strength(g, u)) / (2 * m)
            ) * kronecker(v, u, clusters)
    return sum / (2 * m)
