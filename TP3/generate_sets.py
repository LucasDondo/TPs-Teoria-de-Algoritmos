"""
Generador de grafos en CSV basado en el modelo Planted Partition. 

Uso:
  python3 generate_sets.py \
    --nodes 50,100 \
    --clusters 1,4 \
    --p-in 0.1,0.5 \
    --p-out 0.1,0.05 \
    --out ./sets \
    --seed 42
"""

import os
import csv
import argparse
import random

def generate_planted_partition(n, k, p_in, p_out, seed=None):
    """Genera aristas según modelo Planted Partition (con k clusters)."""
    if seed is not None:
        random.seed(seed)
    base = n // k
    rem = n % k
    clusters = []
    start = 0
    for i in range(k):
        size = base + (1 if i < rem else 0)
        clusters.append(list(range(start, start + size)))
        start += size

    edges = []
    for u in range(n):
        for v in range(u+1, n):
            # mismo cluster?
            same = any(u in c and v in c for c in clusters)
            prob = p_in if same else p_out
            if random.random() < prob:
                edges.append((u, v))
    return edges

def write_csv(edges, path):
    """Escribe lista de aristas en archivo CSV (sin encabezado)."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', newline='', encoding='utf8') as f:
        writer = csv.writer(f)
        for u, v in edges:
            writer.writerow([u, v])

def parse_list(s, cast):
    return [cast(x) for x in s.split(',') if x.strip()]

def main():
    p = argparse.ArgumentParser(description="Generador de grafos usando modelo Planted Partition")
    p.add_argument('--nodes',     required=True,  help='Lista de n separados por comas')
    p.add_argument('--clusters',  default='1',    help='Lista de k separados por comas (default=1)')
    p.add_argument('--p-in',      required=True,  help='Lista de p_in separados por comas')
    p.add_argument('--p-out',     required=False, help='Lista de p_out separados por comas (default=p_in)')
    p.add_argument('--out',       required=True,  help='Directorio destino')
    p.add_argument('--seed', type=int, default=0, help='Semilla base para reproducibilidad')
    args = p.parse_args()

    ns      = parse_list(args.nodes, int)
    ks      = parse_list(args.clusters, int)
    p_ins   = parse_list(args.p_in, float)
    p_outs  = parse_list(args.p_out, float) if args.p_out else p_ins
    seed0   = args.seed

    for n in ns:
        for k in ks:
            for p_in in p_ins:
                for p_out in p_outs:
                    seed0 += 1
                    edges = generate_planted_partition(n, k, p_in, p_out, seed=seed0)
                    fname = f"Graph_n{n}_k{k}_in{p_in:.2f}_out{p_out:.2f}_s{seed0}.csv"
                    path  = os.path.join(args.out, fname)
                    write_csv(edges, path)
                    print(f"Grafo generado con n={n} k={k} p_in={p_in:.2f} p_out={p_out:.2f} -> {path}")

if __name__ == '__main__':
    main()