"""
Algoritmos y modelos:
  • Fuerza bruta        T = C · n^β · kⁿ
  • Programación lineal T = C · n³
Cada tupla (k, pin, pout) genera su propia línea y su propio ajuste.
"""

from __future__ import annotations
from pathlib import Path
import argparse, re
from collections import defaultdict
from typing import Callable, Dict, Tuple

import numpy as np
import matplotlib.pyplot as plt

import util
from util import time_algorithm
from parser import leer_grafo

# ─────────────────────────────────────────────────────────────
# Ajustes
# ─────────────────────────────────────────────────────────────
def ajuste_exponencial(n: np.ndarray, t: np.ndarray, k: int):
    z = n * np.log(k)
    y = np.log(t) - z
    β, γ = np.linalg.lstsq(
        np.column_stack([np.log(n), np.ones_like(n)]), y, rcond=None
    )[0]
    fit = lambda x: np.exp(γ + β * np.log(x) + x * np.log(k))
    ley = f"{np.exp(γ):.2g}·n^{β:.1f}·{k}ⁿ"
    return fit, ley

def ajuste_cubico(n: np.ndarray, t: np.ndarray):
    lnC = float(np.mean(np.log(t) - 3 * np.log(n)))
    C   = np.exp(lnC)
    fit = lambda x: C * x**3
    ley = f"{C:.2g}·n³"
    return fit, ley

# ─────────────────────────────────────────────────────────────
# Carga algoritmos
# ─────────────────────────────────────────────────────────────
from tp3_fuerza_bruta import clustering_diametro_min_fuerza_bruta as alg_fb
from tp3_pl           import clustering_diametro_maximo_pulp      as alg_pl

ALGORITHMS: list[Tuple[str, Callable, Callable]] = [
    ("Fuerza bruta",        alg_fb, ajuste_exponencial),
    ("Programación lineal", alg_pl, ajuste_cubico),
]

# ─────────────────────────────────────────────────────────────
# Patrón de nombre
# Graph_n{n}_k{k}_in{pin}_out{pout}_s{seed}.csv
# ─────────────────────────────────────────────────────────────
PAT = re.compile(
    r"Graph_n(\d+)_k(\d+)_in([0-9.]+)_out([0-9.]+)_s(\d+)\.csv", re.I
)

def meta(fname: str):
    m = PAT.match(fname)
    if not m:
        return None
    return dict(
        n   = int(m.group(1)),
        k   = int(m.group(2)),
        pin = float(m.group(3)),
        pout= float(m.group(4)),
    )

# ─────────────────────────────────────────────────────────────
def main() -> None:
    pa = argparse.ArgumentParser()
    pa.add_argument("--sets", required=True, help="carpeta con CSV")
    pa.add_argument("--runs",type=int, default=3, help="repeticiones")
    pa.add_argument("--out", default="graficos")
    args = pa.parse_args()

    util.RUNS_PER_SIZE = args.runs
    out_dir = Path(args.out); out_dir.mkdir(exist_ok=True)

    # ─── descubrir instancias ───────────────────────────────────────
    instancias = [
        (f, meta(f.name))
        for f in Path(args.sets).iterdir()
        if meta(f.name)
    ]
    if not instancias:
        raise SystemExit("No se encontraron archivos válidos.")

    # ────────────────────────────────────────────────────────────────
    for name, solver, ajustar in ALGORITHMS:
        print(f"\nTesteando  {name}")
        # tiempos[(k,pin,pout)][n] -> list[float]
        tiempos: Dict[Tuple[int,float,float], Dict[int, list[float]]] = defaultdict(
            lambda: defaultdict(list)
        )

        # medición ---------------------------------------------------
        for path, m in instancias:
            grafo = leer_grafo(path)
            key = (m["k"], m["pin"], m["pout"])
            for _ in range(args.runs):
                t = time_algorithm(
                        solver,
                        sizes=[m["n"]],
                        get_args=lambda _: [grafo, m["k"]]
                    )[m["n"]]
                tiempos[key][m["n"]].append(t)

        # gráfico ----------------------------------------------------
        fig, ax = plt.subplots(figsize=(8, 5))

        for (k_val, pin, pout), datos in sorted(tiempos.items()):
            ns = np.array(sorted(datos))
            ts = np.array([np.mean(datos[n]) for n in ns])

            if ajustar is ajuste_exponencial:
                fit, ley = ajustar(ns, ts, k_val)
            else:
                fit, ley = ajustar(ns, ts)

            label_curve = f"k={k_val} pin={pin} pout={pout}"
            ax.plot(ns, ts, marker="o", lw=.9, label=label_curve)
            xfit = np.linspace(ns[0], ns[-1], 400)
            ax.plot(xfit, fit(xfit), "--", lw=2, color=ax.lines[-1].get_color(),
                    label=f"ajuste {ley}")

        ax.set(title=name,
               xlabel="n (nodos)", ylabel="Tiempo (s)", yscale="log")
        ax.grid(ls="--", alpha=.3)
        ax.legend(fontsize=7, ncol=2)
        fig.tight_layout()
        fig.savefig(out_dir / f"{name.replace(' ','_')}.png", dpi=150)
        plt.close(fig)
        print("Gráfico creado")

    print("\nGráficos disponibles en", out_dir)

if __name__ == "__main__":
    main()