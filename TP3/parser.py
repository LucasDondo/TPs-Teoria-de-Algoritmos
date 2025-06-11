import csv
from grafo import Grafo

def leer_grafo(path_csv):
    """
    Lee un grafo no dirigido y no pesado desde un CSV.
    El CSV debe tener dos columnas, donde cada fila representa una arista.
    Crea y devuelve un objeto Grafo.
    """
    grafo = Grafo(es_dirigido=False)
    
    with open(path_csv, encoding='utf8') as f:
        reader = csv.reader(f)
        for fila in reader:
            if len(fila) < 2:
                continue
            v, w = fila[0], fila[1]
            if v not in grafo.vertices:
                grafo.agregar_vertice(v)
            if w not in grafo.vertices:
                grafo.agregar_vertice(w)
            grafo.agregar_arista(v, w)
    return grafo