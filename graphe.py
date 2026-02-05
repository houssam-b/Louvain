from collections import defaultdict

class Graphe:
    def __init__(self, oriente=False):
        self.oriente = oriente  # Indique si le graphe est orienté ou non
        self.sommets = set()  # Ensemble de sommets
        self.adj = defaultdict(dict)  # voisin:poids
        self.degres = defaultdict(int)  # Degré pondéré (somme des poids des arêtes)

    def ajouter_sommet(self, sommet):
        self.sommets.add(sommet)

    def ajouter_arete(self, u, v, poids=1):
        self.ajouter_sommet(u)
        self.ajouter_sommet(v)

        self.adj[u][v] = self.adj[u].get(v, 0) + poids
        self.degres[u] += poids

        if not self.oriente:
            self.adj[v][u] = self.adj[v].get(u, 0) + poids
            self.degres[v] += poids

    def voisins(self, sommet):
        return set(self.adj[sommet].keys())

    def adjacent(self, u):
        return self.adj[u].items()

    def poids_arete(self, u, v):
        return self.adj[u].get(v, 0)

    def degre_non_pondere(self, sommet):
        return len(self.adj[sommet])

    def degre_pondere(self, sommet):
        return sum(self.adj[sommet].values())

    def nombre_sommets(self):
        return len(self.sommets)

    def nombre_aretes(self):
        compteur = 0
        for u in self.adj:
            compteur += len(self.adj[u])
        return compteur if self.oriente else compteur // 2

    def iter_sommets(self):
        return iter(self.sommets)

    def iter_aretes(self):
        traitees = set()
        for u in self.adj:
            for v in self.adj[u]:
                if self.oriente or (v, u) not in traitees:
                    yield (u, v)
                    traitees.add((u, v))

    def tous_les_degres(self):
        return {sommet: self.degre_pondere(sommet) for sommet in self.sommets}

    def poids_total(self):
        total = sum(sum(voisins.values()) for voisins in self.adj.values())
        return total if self.oriente else total / 2

    def __str__(self):
        return f"Graphe(oriente={self.oriente}, sommets={len(self.sommets)}, arêtes={self.nombre_aretes()})"
