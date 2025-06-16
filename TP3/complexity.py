"""
complexity.py
=============

Mide los tiempos de:

    • Backtracking            (tp3_backtracking.py)
    • Programación lineal     (tp3_lineal.py)

y ajusta el promedio global con el modelo teórico completo

        ln T(n) = α·n + β·ln n + γ     ⟹   T(n) = e^γ · e^{α n} · n^β

que corresponde a la complejidad Θ(kⁿ · n²) cuando
    α ≈ ln k    y    β ≈ 2.

El ajuste se realiza mediante cuadrados mínimos con `numpy.linalg.lstsq`.
Los parámetros α, β y γ se imprimen y la curva ajustada se
sobre-impone en el gráfico.

Uso
----
    python complexity.py --sets carpets --k 3 --runs 5
"""

from __future__ import annotations
import os
import re
import argparse
from collections import defaultdict
from typing import Callable, Tuple

import numpy as np
import matplotlib.pyplot as plt

# -------------- utilidades de medición -------------------------------
import util
from util import time_algorithm

# -------------- algoritmos a evaluar ---------------------------------
from tp3_backtracking import clustering_diametro_min as cluster_bt
from tp3_backtracking       import clustering_diametro_min as cluster_lp

# ------------ ajuste ln T = α·n + β·ln n + γ --------------------------
def ajustar_abc(xs: np.ndarray, ys: np.ndarray) -> Tuple[Callable, float, float, float, float]:
    """
    Ajusta ln ys = α·xs + β·ln xs + γ  por mínimos cuadrados.
    Devuelve:
        fit_fn(n)     – función ajustada en espacio original
        α, β, γ       – parámetros
        rss           – suma de cuadrados de los residuos
    """
    mask = (ys > 0) & (xs > 1)       # ln n requiere n > 1
    xs, ys = xs[mask], ys[mask]

    X = np.column_stack([xs, np.log(xs), np.ones_like(xs)])
    ln_y = np.log(ys)

    θ, *_ = np.linalg.lstsq(X, ln_y, rcond=None)
    α, β, γ = θ
    resid = np.sum((ln_y - X @ θ) ** 2)

    fit_fn = lambda n: np.exp(α * n + β * np.log(n) + γ)
    return fit_fn, float(α), float(β), float(γ), float(resid)

# -------------- lista de algoritmos ----------------------------------
ALGORITHMS = [
    ("Backtracking",        cluster_bt),
    ("Programación lineal", cluster_lp),
]

# -------------- patrón de nombres de archivo -------------------------
NAME_RE = re.compile(
    r"^Graph_n(\d+)_k(\d+)_in([0-9.]+)_out([0-9.]+)_s(\d+)\.csv$", re.I
)

def parse_name(fname: str):
    m = NAME_RE.match(fname)
    if not m:
        return None
    return dict(
        n=int(m.group(1)),
        k=int(m.group(2)),
        p_in=float(m.group(3)),
        p_out=float(m.group(4)),
        seed=int(m.group(5)),
    )

# -------------- lectura de aristas -----------------------------------
from parser import leer_grafo
def read_edges(path: str):
    grafo = leer_grafo(path)
    return grafo

# -------------- medir un archivo -------------------------------------
def medir_archivo(func, edges, n_graph: int, k_param: int):
    def get_args(_):
        return [edges, k_param]
    tiempos = time_algorithm(func, sizes=[n_graph], get_args=get_args)
    return tiempos[n_graph]

# =====================================================================
def main():
    pa = argparse.ArgumentParser()
    pa.add_argument("--sets", required=True, help="Carpeta con .txt")
    pa.add_argument("--k", type=int, default=3)
    pa.add_argument("--runs", type=int, default=5)
    pa.add_argument("--out", default="resultados")
    args = pa.parse_args()

    util.RUNS_PER_SIZE = args.runs
    os.makedirs(args.out, exist_ok=True)

    # ---------- descubrir archivos -----------------------------------
    files = {}
    for fname in os.listdir(args.sets):
        info = parse_name(fname)
        if info:
            files[os.path.join(args.sets, fname)] = info
    if not files:
        raise SystemExit("No se encontraron archivos .txt válidos.")

    # ================= bucle de algoritmos ============================
    for alg_name, alg_fn in ALGORITHMS:
        print(f"\nAjustando {alg_name} …")
        datos = defaultdict(lambda: defaultdict(list))

        for path, info in files.items():
            edges = read_edges(path)
            t = medir_archivo(alg_fn, edges, info["n"], args.k)
            key = (info["k"], info["p_in"], info["p_out"])
            datos[key][info["n"]].append(t)

        # --------- promedio global por n -----------------------------
        por_n = defaultdict(list)
        for tabla in datos.values():
            for n, lst in tabla.items():
                por_n[n] += lst
        xs_g = np.array(sorted(por_n))
        ys_g = np.array([np.mean(por_n[n]) for n in xs_g])

        # --------- ajuste -------------------------------------------
        fit_fn, α, β, γ, rss = ajustar_abc(xs_g, ys_g)
        print(f"   α = {α:.3f}   β = {β:.3f}   γ = {γ:.3f}   RSS = {rss:.3e}")

        # --------- gráfico ------------------------------------------
        fig, ax = plt.subplots(figsize=(9, 6))

        for key, tabla in datos.items():
            xs = sorted(tabla)
            medias = np.array([np.mean(tabla[n]) for n in xs])
            desv   = np.array([np.std(tabla[n])  for n in xs])
            label  = f"k={key[0]} pin={key[1]} pout={key[2]}"
            ax.plot(xs, medias, lw=.9, label=label)
            ax.fill_between(xs, medias-desv, medias+desv, alpha=.15)

        ax.plot(xs_g, ys_g, lw=3, color="black", label="Promedio global")

        if len(xs_g) >= 2:
            xfit = np.linspace(xs_g[0], xs_g[-1], 400)
            ecuacion = (
                f"exp({α:.2f}·n + {β:.1f}·ln n + {γ:.1f})"
            )
            ax.plot(xfit, fit_fn(xfit), "k--", lw=2, label=f"ajuste {ecuacion}")

        ax.set_title(alg_name)
        ax.set_xlabel("n (nodos)")
        ax.set_ylabel("Tiempo promedio (s)")
        ax.set_yscale("log")
        ax.grid(True, ls="--", alpha=.3)
        ax.legend(fontsize=7, ncols=2)
        fig.tight_layout()
        fig.savefig(os.path.join(args.out, f"{alg_name}.png"), dpi=150)

    print("\nGráficos guardados en", args.out)
    plt.show()

if __name__ == "__main__":
    main()