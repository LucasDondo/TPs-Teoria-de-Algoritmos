import sys
from decimal import Decimal
from grafo import Grafo
from utils import leer_grafo


def get_g_weight(g: Grafo):
    weight, visited = 0, set()
    for v in g:
        for w in g.adyacentes(v):
            if w in visited:
                continue
            weight += g.peso_arista(v, w)
    return weight


# Move `v` to `w`'s cluster.
def move_v(v, w, clusters, cluster_of):
    cluster_of[v].remove(v)
    if not cluster_of[v]:  # If empty:
        clusters.remove(cluster_of[v])

    cluster_of[v] = cluster_of[w]
    cluster_of[w].add(v)


def revert(v, og_v_cluster, clusters, cluster_of):
    cluster_of[v].remove(v)
    if not og_v_cluster:
        og_v_cluster = set()
        clusters.append(og_v_cluster)
    cluster_of[v] = og_v_cluster
    cluster_of[v].add(v)


def get_singleton_clusters(g: Grafo):
    clusters = [{v} for v in g]

    cluster_of = {}
    for cluster in clusters:
        for v in cluster:
            cluster_of[v] = cluster

    return clusters, cluster_of


def get_cluster_weight(g, cluster):
    weight = 0
    for v in cluster:
        for w in g.adyacentes(v):
            if w in cluster:
                # `+ g.peso_arista(v, w)` instead of `+ 1` because it leads to better modularity:
                weight += g.peso_arista(v, w)
    return weight


# Unpacks frozen sets.
def flatten(clusters):
    for cluster in clusters:
        items_to_flatten = True

        while items_to_flatten:
            items_to_flatten = set()
            for item in cluster:
                if type(item) == frozenset:
                    items_to_flatten.add(item)

            for item in items_to_flatten:
                cluster.remove(item)
                for sub_item in item:
                    cluster.add(sub_item)

    return clusters


class Louvain:
    def __init__(self, g: Grafo):
        self.m = Decimal(get_g_weight(g))

    def get_cluster_mod(self, g: Grafo, cluster):
        sum_in, sum_tot = Decimal(0), Decimal(0)
        for v in cluster:
            for w in g.adyacentes(v):
                if w in cluster:
                    sum_in += Decimal(g.peso_arista(v, w))
                sum_tot += Decimal(g.peso_arista(v, w))

        return Decimal(
            sum_in / (Decimal(2) * self.m)
            - (sum_tot / (Decimal(2) * self.m)) ** Decimal(2)
        )

    def get_mod_delta(
        self, g, init_v_cluster_mod, init_w_cluster_mod, v_cluster, w_cluster
    ):
        return Decimal(
            (self.get_cluster_mod(g, v_cluster) + self.get_cluster_mod(g, w_cluster))
            - (init_v_cluster_mod + init_w_cluster_mod)
        )

    def improve_v(self, g: Grafo, v, clusters, cluster_of):
        best_delta, best_cluster_is_of = 0, v
        init_v_cluster, init_v_cluster_mod = cluster_of[v], self.get_cluster_mod(
            g, cluster_of[v]
        )

        checked_clusters = [cluster_of[v]]  # Can I check this in a more efficient way?
        for w in g.adyacentes(v):
            if cluster_of[w] in checked_clusters:
                continue
            checked_clusters.append(cluster_of[w])

            init_w_cluster_mod = self.get_cluster_mod(g, cluster_of[w])
            move_v(v, w, clusters, cluster_of)

            delta = self.get_mod_delta(
                g, init_v_cluster_mod, init_w_cluster_mod, init_v_cluster, cluster_of[w]
            )
            if best_delta < delta:
                best_delta = delta
                best_cluster_is_of = w

        if best_cluster_is_of == v:
            revert(v, init_v_cluster, clusters, cluster_of)
            return False
        move_v(v, best_cluster_is_of, clusters, cluster_of)
        return True

    def improve_vertexes(self, g: Grafo, clusters, cluster_of, k):
        improved = True
        while improved:
            improved = False

            for v in g:
                if len(clusters) == k and len(cluster_of[v]) == 1:
                    continue  # Avoid going under `k` clusters.

                improved = self.improve_v(g, v, clusters, cluster_of)

    def add_aggregated_edge(self, new_g: Grafo, v_cluster, w_cluster):
        if not new_g.estan_unidos(v_cluster, w_cluster):
            new_g.agregar_arista(v_cluster, w_cluster, 1)
        else:
            prev_weight = new_g.peso_arista(v_cluster, w_cluster)
            new_g.borrar_arista(v_cluster, w_cluster)
            # `+ 1` instead of `+ g.peso_arista(v, w)` because it leads to better modularity:
            new_g.agregar_arista(v_cluster, w_cluster, prev_weight + 1)

    def get_aggregated_g(self, g: Grafo, clusters, cluster_of):
        new_g = Grafo()
        for cluster in clusters:
            if cluster:
                new_g.agregar_vertice(frozenset(cluster))
                new_g.agregar_arista(
                    frozenset(cluster),
                    frozenset(cluster),
                    get_cluster_weight(g, cluster),
                )

        visited = set()
        for v in g:
            visited.add(v)
            for w in g.adyacentes(v):
                if w in visited:
                    continue

                if cluster_of[v] != cluster_of[w]:
                    self.add_aggregated_edge(
                        new_g, frozenset(cluster_of[v]), frozenset(cluster_of[w])
                    )

        return new_g

    # Could it's code be simplified?
    def louvain(self, g: Grafo, k):
        clusters, cluster_of = get_singleton_clusters(g)
        while len(clusters) > k:
            self.improve_vertexes(g, clusters, cluster_of, k)
            if len(clusters) > k:
                g = self.get_aggregated_g(g, clusters, cluster_of)
                clusters, cluster_of = get_singleton_clusters(g)

        return flatten(clusters)


def louvain(g: Grafo, k):
    return Louvain(g).louvain(g, k)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Uso: python tp3_louvain.py <archivo_grafo> <k>")
        sys.exit(1)

    archivo_grafo = sys.argv[1]
    k = int(sys.argv[2])

    grafo = leer_grafo(archivo_grafo)

    clusters = louvain(grafo, k)

    print(f"Clusters encontrados (k={k}):")
    for i, cluster in enumerate(clusters):
        print(f"Cluster {i + 1}: {cluster}")
    # print(f"Diámetro mínimo: {diametro}")
