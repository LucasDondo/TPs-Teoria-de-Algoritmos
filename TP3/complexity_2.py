"""
complexity.py  (versión 4)
==========================

— Instancias G(n,p)   (Graph_n{n}_p{p}_s{seed}.txt)
— Lista de valores k  (--ks 2 3 4 …)
— Dibuja:
      • línea fina por cada combinación (k,p)
      • línea negra gruesa = promedio global
      • línea punteada     = fórmula teórica TT(n) con C ajustado

El ajuste está fijado a la complejidad teórica:

    Backtracking         T(n) = C · n² · kⁿ
    Programación lineal  TT(n) = C · n³

Sólo se estima el factor C (ln C) por cuadrados mínimos.
"""

from __future__ import annotations
import argparse, os, re
from collections import defaultdict
from typing import Callable, Dict, List, Tuple

import numpy as np
import matplotlib.pyplot as plt

# ---------- utilidades de medición -----------------------------------
import util
from util import time_algorithm

# ---------------------------------------------------------------------
#   Ajustes con exponente fijado
# ---------------------------------------------------------------------
def ajustar_backtracking(xs: np.ndarray, ys: np.ndarray, ks: np.ndarray):
    """
    Minimiza ∑(ln T − [ln C + 2 ln n + n ln k])²   respecto a ln C.
    xs: array n          (tamaños)
    ys: array T          (tiempos)
    ks: array k          (valor de k usado en esa medición)
    Devuelve función T̂(n,k),  ln Ĉ.
    """
    assert len(xs) == len(ys) == len(ks)
    z = 2*np.log(xs) + xs*np.log(ks)            # parte fija
    lnC_hat = float(np.mean(np.log(ys) - z))    # óptimo MSE con 1 parámetro
    fit = lambda n,k: np.exp(lnC_hat + 2*np.log(n) + n*np.log(k))
    return fit, lnC_hat

def ajustar_pl(xs: np.ndarray, ys: np.ndarray):
    """
    Minimiza ∑(ln T − [ln C + 3 ln n])²   respecto a ln C.
    """
    z = 3*np.log(xs)
    lnC_hat = float(np.mean(np.log(ys) - z))
    fit = lambda n: np.exp(lnC_hat + 3*np.log(n))
    return fit, lnC_hat

# ---------------------------------------------------------------------
#   Algoritmos con su función de ajuste teórico
# ---------------------------------------------------------------------
from tp3_backtracking import clustering_diametro_min as cluster_bt
from tp3_backtracking import clustering_diametro_min as cluster_lp

#  nombre,  función resolución,  función ajuste
ALGORITHMS: List[Tuple[str, Callable, Callable]] = [
    ("Backtracking",        cluster_bt, ajustar_backtracking),
    ("Programación lineal", cluster_lp, ajustar_pl),
]

# ---------- parseo de nombres G(n,p) ---------------------------------
NAME_RE = re.compile(r"^Graph_n(\d+)_p([0-9.]+)_s(\d+)\.txt$", re.I)

def parse_name(fname: str):
    m = NAME_RE.match(fname)
    if not m: return None
    return dict(n=int(m.group(1)), p=float(m.group(2)), seed=int(m.group(3)))

# ---------- lectura de aristas --------------------------------------
from parser import leer_grafo
def read_edges(path: str):
    return leer_grafo(path)

# ---------- medir una corrida ---------------------------------------
def medir(func: Callable, edges, n_graph: int, k: int):
    def args(_): return [edges, k]
    tiempos = time_algorithm(func, sizes=[n_graph], get_args=args)
    return tiempos[n_graph]

# =====================================================================
def main():
    pa = argparse.ArgumentParser()
    pa.add_argument("--sets", required=True, help="Carpeta con .txt")
    pa.add_argument("--ks",  nargs="+", type=int, required=True,
                    help="Valores de k (lista)")
    pa.add_argument("--runs", type=int, default=3)
    pa.add_argument("--out",  default="graficos")
    args = pa.parse_args()

    util.RUNS_PER_SIZE = args.runs
    os.makedirs(args.out, exist_ok=True)

    # -------- instancias ---------------------------------------------
    files = {os.path.join(args.sets,f):parse_name(f)
             for f in os.listdir(args.sets) if parse_name(f)}
    if not files: raise SystemExit("No hay archivos con formato Graph_n*_p*_s*.txt")

    # ============================ bucle ===============================
    for name, solver, adjust in ALGORITHMS:
        print(f"\n {name}")
        datos: Dict[Tuple[int,float], Dict[int,List[float]]] = defaultdict(lambda: defaultdict(list))

        for path, meta in files.items():
            edges = read_edges(path)
            for k in args.ks:
                for _ in range(args.runs):
                    t = medir(solver, edges, meta["n"], k)
                    datos[(k, meta["p"])][meta["n"]].append(t)

        # ---------- gráfico ------------------------------------------
        fig, ax = plt.subplots(figsize=(9,6))
        colores = plt.cm.tab10.colors

        all_n, all_t, all_k = [], [], []

        for idx, ((k,p), tabla) in enumerate(sorted(datos.items())):
            xs = np.array(sorted(tabla))
            ys = np.array([np.mean(tabla[n]) for n in xs])
            color = colores[idx%len(colores)]
            ax.plot(xs, ys, marker="o", ms=3, lw=.8, color=color,
                    label=f"k={k} p={p:.2f}")
            # acumula para promedio global
            for n,v in zip(xs,ys):
                all_n.append(n); all_t.append(v); all_k.append(k)

        # ---- promedio global ----
        glob: Dict[int,List[float]] = defaultdict(list)
        for n,t in zip(all_n, all_t):
            glob[n].append(t)
        xs_g = np.array(sorted(glob))
        ys_g = np.array([np.mean(glob[n]) for n in xs_g])
        ax.plot(xs_g, ys_g, "k-", lw=2.5, label="Promedio global")

        # ---- ajuste teórico ----
        if name.startswith("Back"):
            ks_arr = np.array(all_k)
            fit, lnC = adjust(np.array(all_n), np.array(all_t), ks_arr)
            xfit = np.linspace(xs_g[0], xs_g[-1], 400)
            k_ref = args.ks[0]          # solo para rotular
            yfit = [fit(n, k_ref) for n in xfit]
            ecu = f"C·n²·kⁿ  (ln C={lnC:.1f})"
        else:
            fit, lnC = adjust(xs_g, ys_g)
            xfit = np.linspace(xs_g[0], xs_g[-1], 400)
            yfit = fit(xfit)
            ecu = f"C·n³  (ln C={lnC:.1f})"

        ax.plot(xfit, yfit, "k--", lw=2, label=f"Ajuste {ecu}")
        print(f"   ln C = {lnC:.3f}")

        ax.set_title(name)
        ax.set_xlabel("n (nodos)")
        ax.set_ylabel("Tiempo promedio (s)")
        ax.set_yscale("log")
        ax.grid(True, ls="--", alpha=.3)
        ax.legend(fontsize=8, ncol=2)
        fig.tight_layout()
        fig.savefig(os.path.join(args.out, f"{name.replace(' ','_')}.png"),
                    dpi=150)
        plt.close(fig)
        print("-> gráfico actualizado")

    print("\n Listo.")

if __name__ == "__main__":
    main()