PESO_PREDETERMINADO = 1


class Grafo:
    """Una representación de un grafo con diccionarios de diccionarios."""

    def __init__(self, vertices=None, dirigido=False, pesado=False):
        """Inicialización de atributos principales."""
        self.vertices = {}
        self.tipos = {}
        self.grados = {}
        self.dirigido = dirigido
        self.pesado = pesado

        if vertices:
            for v in vertices:
                self.agregar_vertice(v)

    def agregar_vertice(self, v, tipo):
        """Agrega el vértice `v` al grafo `self`."""
        self.vertices[v] = {}
        self.tipos[v] = tipo
        self.grados[v] = 0

    def obtener_tipo(self, v):
        if v not in self.vertices or v not in self.tipos:
            return

        return self.tipos[v]

    def obtener_grado(self, v):
        if v not in self.vertices or v not in self.grados:
            return

        return self.grados[v]

    def agregar_arista(self, v, w, peso=PESO_PREDETERMINADO):
        """Agrega la arista de peso `peso` entre `v` y `w`."""
        # Por si mandan algún peso como argumento pero el grafo es no pesado.
        if not self.pesado:
            peso = PESO_PREDETERMINADO

        self.vertices[v][w] = peso
        self.grados[v] += 1
        if not self.dirigido:
            self.vertices[w][v] = peso
            self.grados[w] += 1

    def peso_arista(self, v, w):
        """Devuelve el peso de la arista que va de `v` a `w`."""
        if not self.pesado:
            return None
        return self.vertices[v][w]

    def estan_unidos(self, v, w):
        """Devuelve `True` o `False` según si `w` es adyacente a `v` o no."""
        if v not in self.vertices or w not in self.vertices:
            return False

        return w in self.vertices[v]

    def adyacentes(self, v):
        """Devuelve una lista/dict_keys de los adyacentes a `v`."""
        return self.vertices[v].keys()

    def obtener_vertices(self):
        """Devuelve una lista/dict_keys con los vértices del grafo."""
        return self.vertices.keys()
