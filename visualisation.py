from igraph import Graph, plot
import random

def visualiser(graphe, partition, nom_fichier="graph.png", layout="auto"):
    
    sommets = list(graphe.sommets)
    id_map = {}
    for i in range(len(sommets)):
        id_map[sommets[i]] = i

    aretes = []
    for u in graphe.sommets:
        for v in graphe.voisins(u):
            if id_map[u] < id_map[v]:  # éviter les doublons
                aretes.append((id_map[u], id_map[v]))

    g = Graph()
    g.add_vertices(len(sommets))
    g.add_edges(aretes)

    couleurs_communautes = {}
    for sommet in partition:
        comm = partition[sommet]
        if comm not in couleurs_communautes:
            r = random.randint(100, 255)
            g_ = random.randint(100, 255)
            b = random.randint(100, 255)
            couleurs_communautes[comm] = f"#{r:02x}{g_:02x}{b:02x}" #conversion en hexadécimal
            
    couleurs_sommets = []
    labels = []
    for sommet in sommets:
        comm = partition[sommet]
        couleur = couleurs_communautes[comm]
        couleurs_sommets.append(couleur)
        labels.append(str(sommet))
    
    g.vs["label"] = labels
    g.vs["color"] = couleurs_sommets
    if layout == "auto":
        layout_utilise = g.layout("fr")
    else:
        layout_utilise = g.layout(layout)
        
    plot(g, nom_fichier, layout=layout_utilise, bbox=(800, 600), margin=50)