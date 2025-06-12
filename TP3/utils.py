from grafo import Grafo


def kronecker(a, b, clusters):
    for cluster in clusters:
        if a in cluster and b in cluster:
            return 1
        if a in cluster or b in cluster:
            return 0


# Doesn't support weighted graphs (yet?).
def get_modularity(g: Grafo, clusters):
    sum = 0
    for a in g:
        for b in g:
            sum += (
                1 - (len(g.adyacentes(a)) * len(g.adyacentes(b))) / (2 * len(g))
            ) * kronecker(a, b, clusters)
    return sum / (2 * len(g))
