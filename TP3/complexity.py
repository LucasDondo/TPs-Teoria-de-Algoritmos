"""
Análisis de complejidad de algoritmos de clustering

Uso
---
    python3 complexity.py --sets ./sets/ --runs 3

Opciones:
    --sets   Carpeta con los CSV de grafos
    --runs   Nº de ejecuciones por instancia (default 3)
    --out    Carpeta de salida para los PNG (default graficos)
"""

from __future__ import annotations
from pathlib import Path
import argparse
import re
from collections import defaultdict
from typing import Dict

import numpy as np
import matplotlib.pyplot as plt
import matplotlib as mpl
import math

import complexity_util
from complexity_util import time_algorithm
from utils import leer_grafo


# ─────────────────────────── modelos de ajuste ───────────────────────────────
def ajuste_k_exp(n: np.ndarray, t: np.ndarray, k: int):
    """Ajuste T(n)=C·kⁿ  ⇒  ln C = mean(ln T − n ln k)."""
    lnC = float(np.mean(np.log(t) - n * np.log(k)))
    C = np.exp(lnC)
    return (lambda x: C * (k**x), f"{C:.2g}·{k}ⁿ")


def ajuste_cubico(n: np.ndarray, t: np.ndarray):
    """Ajuste T(n)=C·n³"""
    lnC = float(np.mean(np.log(t) - 3 * np.log(n)))
    C = np.exp(lnC)
    return (lambda x: C * x**3, f"{C:.2g}·n³")


def ajuste_n_log_n(n, t, eps=1e-6):
    n = np.asarray(n, dtype=float)
    t = np.asarray(t, dtype=float)

    # Máscara: tiempos medibles y n > 1  (para que ln ln n sea finito)
    mask = (t > eps) & (n > 1.0)
    if mask.sum() < 2:                # evita promediar 0 ó 1 punto
        return (lambda x: np.full_like(x, np.nan, dtype=float),
                "n/d")

    lnC = np.mean(np.log(t[mask])
                  - np.log(n[mask])
                  - np.log(np.log(n[mask])))
    C = math.exp(lnC)

    return (lambda x, C=C: C * x * np.log(x),
            f"{C:.3g}·n·log(n)")


# ────────────────────────── carga de algoritmos ──────────────────────────────
#from tp3_fuerza_bruta import clustering_diametro_min_fuerza_bruta as alg_fb
#from tp3_pl import clustering_diametro_maximo_pl as alg_pl
from tp3_louvain import louvain as alg_louvain

ALGORITHMS = [
#    ("Backtracking", alg_fb, ajuste_k_exp),
#    ("Programación lineal", alg_pl, ajuste_cubico),
    ("Louvain", alg_louvain, ajuste_n_log_n),
]

# ────────────────────────── parseo de nombres de archivo ─────────────────────
PAT = re.compile(r"Graph_n(\d+)_k(\d+)_in([0-9.]+)_out([0-9.]+)_s(\d+)\.csv", re.I)


def meta(fname: str):
    m = PAT.match(fname)
    if not m:
        return None
    return dict(
        n=int(m.group(1)),
        k=int(m.group(2)),
        pin=float(m.group(3)),
        pout=float(m.group(4)),
        seed=int(m.group(5)),
    )


# ──────────────────────────────────── main ───────────────────────────────────
def main():
    pa = argparse.ArgumentParser()
    pa.add_argument(
        "--sets", required=True, help="Directorio con archivos CSV de instancias"
    )
    pa.add_argument(
        "--runs", type=int, default=3, help="Repeticiones por instancia (default 3)"
    )
    pa.add_argument(
        "--out",
        default="graficos",
        help="Directorio de salida para PNG (default graficos)",
    )
    args = pa.parse_args()

    complexity_util.RUNS_PER_SIZE = args.runs
    out_dir = Path(args.out)
    out_dir.mkdir(exist_ok=True, parents=True)

    instancias = [(f, meta(f.name)) for f in Path(args.sets).iterdir() if meta(f.name)]
    if not instancias:
        raise SystemExit("No se encontraron archivos válidos en --sets.")

    # ─── Tomamos los tiempos una sola vez y guardamos ───────────────────────
    datos_alg: Dict[str, Dict] = {}
    global_min, global_max = float("inf"), 0.0

    for nombre, solver, _ in ALGORITHMS:
        print(f"Midiendo {nombre} ...")
        serie_k = defaultdict(lambda: defaultdict(lambda: defaultdict(list)))
        # serie_k[k][(pin,pout)][n] = [tiempos]

        for path, m in instancias:
            g = leer_grafo(path)
            for _ in range(args.runs):
                t = time_algorithm(
                    solver, sizes=[m["n"]], get_args=lambda _: [g, m["k"]]
                )[m["n"]]
                serie_k[m["k"]][(m["pin"], m["pout"])][m["n"]].append(t)

        datos_alg[nombre] = serie_k
        all_t = [
            x
            for kk in serie_k.values()
            for pp in kk.values()
            for lst in pp.values()
            for x in lst
        ]
        global_min, global_max = min(global_min, *all_t), max(global_max, *all_t)

    y_lo, y_hi = global_min * 0.9, global_max * 1.1
    base_colors = mpl.rcParams["axes.prop_cycle"].by_key()["color"]

    # ─── Graficamos ─────────────────────────────────────────────────────────
    for (nombre, _, ajustar), base_c in zip(ALGORITHMS, base_colors):
        print(f"Graficando {nombre} ...")
        fig, ax = plt.subplots(figsize=(9, 5))
        serie_k = datos_alg[nombre]

        # Para que la banda más ancha quede debajo,
        # calculamos sigma máx por k y ordenamos desc.
        k_order = sorted(
            serie_k.keys(), key=lambda k: _sigma_max(serie_k[k]), reverse=True
        )

        legend_handles, legend_labels = [], []
        color_iter = iter(base_colors)

        for k_val in k_order:
            por_par = serie_k[k_val]
            col = next(color_iter)

            # Curvas individuales
            for (pin, pout), sr in por_par.items():
                ns = np.array(sorted(sr))
                ts = np.array([np.mean(sr[n]) for n in ns])
                ax.plot(ns, ts, lw=1.0, color=col, alpha=0.18, zorder=1)

            # Promedio + σ
            todos_n = sorted({n for sr in por_par.values() for n in sr})
            proms, stds = [], []
            for n in todos_n:
                vals = [np.mean(sr[n]) for sr in por_par.values() if n in sr]
                proms.append(np.mean(vals))
                stds.append(np.std(vals, ddof=1))
            ns_arr = np.array(todos_n)
            proms = np.array(proms)
            stds = np.array(stds)

            # Banda ±σ
            fact = stds / proms
            ax.fill_between(
                ns_arr,
                proms / (1 + fact),  # borde inferior
                proms * (1 + fact),  # borde superior
                color=col,
                alpha=0.20,
                linewidth=0,
                zorder=2,
            )

            # Promedio
            (prom_line,) = ax.plot(ns_arr, proms, lw=2.6, color=col, zorder=3)
            legend_handles.append(prom_line)
            legend_labels.append(f"Promedio k={k_val}")

            # Ajuste
            if ajustar is ajuste_k_exp:
                fit, ley = ajustar(ns_arr, proms, k_val)
            else:
                fit, ley = ajustar(ns_arr, proms)
            xfit = np.linspace(ns_arr.min(), ns_arr.max(), 400)
            (adj_line,) = ax.plot(xfit, fit(xfit), ls="--", lw=2.0, color=col, zorder=4)
            legend_handles.append(adj_line)
            legend_labels.append(f"Ajuste k={k_val}: {ley}")

        ncols = len(serie_k)
        ax.legend(
            legend_handles,
            legend_labels,
            ncol=ncols,
            columnspacing=1.4,
            fontsize=7,
            framealpha=0.96,
            loc="upper left",
        )
        ax.set(title=nombre, xlabel="n (nodos)", ylabel="Tiempo (s)", ylim=(y_lo, y_hi))
        ax.grid(ls="--", alpha=0.3)
        ax.set_yscale("log")
        fig.tight_layout()
        fig.savefig(out_dir / f"{nombre.replace(' ','_')}.png", dpi=150)
        plt.close(fig)

    print("Gráficos guardados en", out_dir)


# ────────────────────────── helpers ───────────────────────────────────────────
def _sigma_max(k_dict):
    """Devuelve la σ máxima (sobre n) del conjunto de mediciones de un k."""
    sigmas = []
    for serie in k_dict.values():
        for n, lst in serie.items():
            sigmas.append(np.std(lst, ddof=1))
    return max(sigmas) if sigmas else 0.0


# ──────────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    main()
