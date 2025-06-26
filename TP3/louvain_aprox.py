import numpy as np
import re, glob, os
import matplotlib.pyplot as plt
from tp3_louvain import louvain
from tp3_backtracking import clustering_diametro_min
from utils import leer_grafo, precomputar_todas_las_distancias, distancia_maxima

SETS_DIR, GRAPHS_DIR = "sets", "graficos"


def get_k(file_name):
    return int(re.search(r"_k(\d+)_", file_name).group(1))


def get_max_diameter(g, clusters):
    dist = precomputar_todas_las_distancias(g)
    max_diameter = 0

    for cluster in clusters:
        if len(cluster) > 1:
            cluster_diameter = distancia_maxima(cluster, dist)
            if cluster_diameter == float("inf"):
                return float("inf")
            max_diameter = max(max_diameter, cluster_diameter)

    return max_diameter


def compare_algorithms_on_file(file_path):
    g, k = leer_grafo(file_path), get_k(os.path.basename(file_path))

    louvain_max_diameter = get_max_diameter(g, louvain(g, k))
    _, bt_max_diameter = clustering_diametro_min(g, k)

    return louvain_max_diameter, bt_max_diameter


def get_max_err_graphs(file_results):
    """
    Find all files with the biggest difference between Louvain and BT algorithms.
    Returns a list of files and their details that have the maximum difference.
    """
    max_err, max_err_graphs = 0, []

    # Find the max err.
    for file_name, (louvain_diam, bt_diam) in file_results.items():
        if louvain_diam != float("inf") and bt_diam != float("inf"):
            err = abs(louvain_diam - bt_diam)
            if err > max_err:
                max_err = err

    # Collect all files w/ max err.
    for file_name, (louvain_diam, bt_diam) in file_results.items():
        if louvain_diam != float("inf") and bt_diam != float("inf"):
            err = abs(louvain_diam - bt_diam)
            if err == max_err:
                max_err_graphs.append(
                    {
                        "graph": {
                            "n": int(re.search(r"_n(\d+)_", file_name).group(1)),
                            "k": get_k(file_name),
                            "p_in": re.search(r"_in(\d+\.\d+)_", file_name)
                            .group(1)
                            .strip("0"),
                            "p_out": re.search(r"_out(\d+\.\d+)_", file_name)
                            .group(1)
                            .strip("0"),
                        },
                        "k": get_k(file_name),
                        "louvain": louvain_diam,
                        "bt": bt_diam,
                        "err": err,
                    }
                )

    return max_err_graphs


def gen_max_err_img(file_results):
    """
    Generate a bar chart w/ all graphs that lead to the maximum error.
    """
    max_err_files = get_max_err_graphs(file_results)
    _, ax = plt.subplots(figsize=(max(12, len(max_err_files) * 2), 8))
    ax.set_title(f'Error máximo: {int(max_err_files[0]["err"])}')

    x_pos = np.arange(len(max_err_files))
    width = 0.35

    louvain_values = [file_info["louvain"] for file_info in max_err_files]
    bt_values = [file_info["bt"] for file_info in max_err_files]

    bars1 = ax.bar(
        x_pos - width / 2,
        louvain_values,
        width,
        label="Louvain",
        color="blue",
        alpha=0.7,
    )
    bars2 = ax.bar(
        x_pos + width / 2,
        bt_values,
        width,
        label="BT",
        color="red",
        alpha=0.7,
    )

    # Add value labels on bars.
    for bar in bars1:
        height = bar.get_height()
        ax.text(
            bar.get_x() + bar.get_width() / 2.0,
            height + 0.01,
            f"{int(height)}",
            ha="center",
            va="bottom",
            fontsize=10,
            fontweight="bold",
        )
    for bar in bars2:
        height = bar.get_height()
        ax.text(
            bar.get_x() + bar.get_width() / 2.0,
            height + 0.01,
            f"{int(height)}",
            ha="center",
            va="bottom",
            fontsize=10,
            fontweight="bold",
        )

    # Annotation:
    for i, file_info in enumerate(max_err_files):
        louvain_val, bt_val = file_info["louvain"], file_info["bt"]

        # Arrow:
        ax.annotate(
            "",
            xy=(i - width / 2, louvain_val),
            xytext=(i + width / 2, bt_val),
            arrowprops=dict(arrowstyle="<->", color="orange", lw=1.5),
        )

        # Text:
        mid_height = (louvain_val + bt_val) / 2
        ax.text(
            i,
            mid_height,
            f'{int(file_info["err"])}',
            ha="center",
            va="center",
            fontsize=9,
            fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.2", facecolor="orange", alpha=0.8),
        )

    # Horizontal labels:
    ax.set_xlabel("Grafos en los que se alcanzó el mayor error")
    file_labels = [
        f"n: {file_info['graph']['n']}, k: {file_info['graph']['k']},\np_in: {file_info['graph']['p_in']},\np_out: {file_info['graph']['p_out']}"
        for file_info in max_err_files
    ]
    ax.set_xticks(x_pos)
    ax.set_xticklabels(file_labels, rotation=45, ha="right")

    # Vertical labels:
    ax.set_ylabel("Diámetro máximo (menos es mejor)")
    ax.yaxis.set_major_locator(plt.MaxNLocator(integer=True))

    ax.legend()
    ax.grid(True, alpha=0.3, axis="y")

    plt.tight_layout()
    plt.savefig(
        f"{GRAPHS_DIR}/Louvain vs. BT - Max error.png",
        dpi=300,
        bbox_inches="tight",
    )
    plt.close()


if __name__ == "__main__":
    file_results = {}
    for file_path in glob.glob(os.path.join(SETS_DIR, "*.csv")):
        file_name = os.path.basename(file_path)
        file_results[file_name] = compare_algorithms_on_file(file_path)
    gen_max_err_img(file_results)
