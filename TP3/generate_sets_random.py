"""
gen_random_sets.py
==================

Genera instancias aleatorias G(n, p) (modelo Erdős–Rényi sin dirección,
sin pesos) y las escribe en texto plano:

    u v
    u v
    ...

Formato de nombre:
    Graph_n{n}_p{p:.2f}_s{seed}.txt

Deja libre la interpretación de clusters: el algoritmo que las consuma
decidirá cuántos grupos `k` formar y con qué restricciones.

Uso
----
    python gen_random_sets.py --n 20 24 28 --p 0.5 --samples 5 --out datos
"""

from __future__ import annotations
import argparse
import os
import random
from itertools import combinations

def gen_graph(n: int, p: float, rng: random.Random):
    """Devuelve lista de aristas (u, v) con u < v."""
    edges = [ (u, v) for u, v in combinations(range(n), 2) if rng.random() < p ]
    return edges

def write_edges(edges, path):
    with open(path, "w", encoding="utf8") as f:
        for u, v in edges:
            f.write(f"{u},{v}\n")

def main():
    pa = argparse.ArgumentParser()
    pa.add_argument("--n", nargs="+", type=int, required=True,
                    help="Tamaños de grafo (se pueden poner varios)")
    pa.add_argument("--p", type=float, required=True,
                    help="Probabilidad de arista (0 < p < 1)")
    pa.add_argument("--samples", type=int, default=1,
                    help="Muestras por tamaño")
    pa.add_argument("--out", default="datos_random",
                    help="Carpeta de salida")
    pa.add_argument("--seed", type=int, default=None,
                    help="Semilla base (si se omite, sistema)")
    args = pa.parse_args()

    rng_master = random.Random(args.seed)
    os.makedirs(args.out, exist_ok=True)

    for n in args.n:
        for _ in range(args.samples):
            seed = rng_master.randint(0, 2**31 - 1)
            rng  = random.Random(seed)
            edges = gen_graph(n, args.p, rng)
            fname = f"Graph_n{n}_p{args.p:.2f}_s{seed}.txt"
            write_edges(edges, os.path.join(args.out, fname))
            print("✔", fname, f"({len(edges)} edges)")

if __name__ == "__main__":
    main()