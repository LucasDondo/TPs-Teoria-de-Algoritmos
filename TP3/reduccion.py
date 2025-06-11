# El problema de Separación en R Cliques (SRC) se enuncia de la siguiente manera: Dado un grafo y un valor entero R, ¿se pueden separar todos los vértices del grafo en a lo sumo R cliques? (cada clique puede tener una cantidad diferente de vértices). De una forma más formal, se puede enunciar así: ¿existen conjuntos S1, S2, ..., Sk, subconjuntos disjuntos del conjunto de vértices V, tal que la unión de todos estos conjuntos sea V, que el número de conjuntos k sea menor o igual que R, y que cada subgrafo correspondiente a cada conjunto sea un clique (subgrafo completo)?

##Queremos hacer la siguiente reduccion para demostrar que Clustering por bajo diámetro es NP-Completo.


# SRC <=p CL
# Resolver SRC con una caja resolverdora de CL.
