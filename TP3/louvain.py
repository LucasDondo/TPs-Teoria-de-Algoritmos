import copy
from grafo import Grafo
from utils import get_modularity


def get_cluster_i(v, clusters):
    for i in range(len(clusters)):
        if v in clusters[i]:
            return i


def remove(v, cluster_i, clusters):
    clusters[cluster_i].discard(v)
    if not clusters[cluster_i]:
        clusters.pop(cluster_i)
    return clusters


def get_best_alt(g: Grafo, v, clusters, curr_mod):
    # `get_cluster_i` is called before the call to this function. Might consider receiving the value by arg.
    curr_v_cluster_i = get_cluster_i(v, clusters)
    clusters = remove(v, curr_v_cluster_i, clusters)

    best_mod, best_v_cluster_i = curr_mod, curr_v_cluster_i
    checked_clusters_i = {curr_v_cluster_i}
    for w in g.adyacentes(v):
        w_cluster_i = get_cluster_i(w, clusters)
        if w_cluster_i in checked_clusters_i:
            continue
        checked_clusters_i.add(w_cluster_i)

        clusters[w_cluster_i].add(v)
        alt_mod = get_modularity(g, clusters)
        if alt_mod > best_mod:
            best_mod = alt_mod
            best_v_cluster_i = w_cluster_i
        clusters[w_cluster_i].remove(v)

    return curr_v_cluster_i, best_v_cluster_i, best_mod


def move(g: Grafo, clusters, k):
    prev_mod, curr_mod = -1, get_modularity(g, clusters)
    while curr_mod > prev_mod:
        prev_mod = curr_mod
        for v in g:
            if len(clusters[get_cluster_i(v, clusters)]) == 1:
                if len(clusters) == k:
                    continue  # Avoid going under `k` clusters.

            curr_cluster_i, alt_cluster_i, alt_mod = get_best_alt(
                g, v, copy.deepcopy(clusters), curr_mod
            )
            # No lo estoy haciendo con el delta… Would this be ok?
            if curr_mod < alt_mod:
                clusters = remove(v, curr_cluster_i, clusters)
                clusters[alt_cluster_i].add(v)
                curr_mod = alt_mod

    return clusters


def get_singleton_clusters(g: Grafo):
    return [{v} for v in g]


def add_aggregated_edge(new_g: Grafo, v_cluster, w_cluster):
    if not new_g.estan_unidos(v_cluster, w_cluster):
        new_g.agregar_arista(v_cluster, w_cluster, 1)
    else:
        prev_weight = new_g.peso_arista(v_cluster, w_cluster)
        new_g.borrar_arista(v_cluster, w_cluster)
        new_g.agregar_arista(v_cluster, w_cluster, prev_weight + 1)


def get_aggregated_g(g: Grafo, clusters):
    new_g = Grafo()
    for cluster in clusters:
        new_g.agregar_vertice(frozenset(cluster))

    visited = set()
    for v in g:
        visited.add(v)
        for w in g.adyacentes(v):
            if w in visited:
                continue

            v_cluster_i, w_cluster_i = get_cluster_i(v, clusters), get_cluster_i(
                w, clusters
            )
            if v_cluster_i != w_cluster_i:
                add_aggregated_edge(
                    new_g,
                    frozenset(clusters[v_cluster_i]),
                    frozenset(clusters[w_cluster_i]),
                )

    return new_g


def flatten(clusters):
    for cluster in clusters:
        changed = True
        while changed:
            changed = False
            flattenize = set()
            for item in cluster:
                if type(item) == frozenset:
                    flattenize.add(item)
            for item in flattenize:
                cluster.remove(item)
                changed = True
                for sub_item in item:
                    cluster.add(sub_item)
    return clusters


# Could it's code be simplified?
def louvain(g: Grafo, k):
    clusters = get_singleton_clusters(g)
    while len(clusters) > k:
        clusters = move(g, clusters, k)
        if len(clusters) > k:
            g = get_aggregated_g(g, clusters)
            clusters = get_singleton_clusters(g)

    return flatten(clusters)
