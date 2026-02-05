from graphe import Graphe
from louvain import louvain_complet
import time
from visualisation import visualiser

def charger_fichier_graphe(nom_fichier, oriente=False):
    graphe = Graphe(oriente=oriente)
    with open(nom_fichier, 'r') as fichier:
        for ligne in fichier:
            elements = ligne.strip().split()
            if len(elements) >= 2:
                u, v = map(int, elements[:2])
                poids = float(elements[2]) if len(elements) == 3 else 1.0
                graphe.ajouter_arete(u, v, poids)
               
    return graphe

def afficher_communautes(communautes):
    """Affiche les communautés des sommets."""
    for sommet, communaute in communautes.items():
        print(f"Sommet {sommet} appartient à la communauté {communaute}")




if __name__ == "__main__":
    #nom_fichier = input("Entrez le nom du fichier _.txt : ")
    nom_fichier = 'graphes/celene1.txt' 
    deb = time.time()
    #graphe = charger_fichier_graphe(nom_fichier, oriente=False)
    graphe = charger_fichier_graphe(nom_fichier, oriente=True)

    partition = louvain_complet(graphe)
    print(f"Nombre de sommets : {graphe.nombre_sommets()}")
    print(f"Nombre total d’arêtes : {graphe.nombre_aretes()}")
    
    visualiser(graphe, partition, "test.png")
  
    print("Partition des communautés :")
    afficher_communautes(partition)
    nb_communautes_avant = len(graphe.sommets)
    nb_communautes_apres = len(set(partition.values()))
    print(f"Communautés avant : {nb_communautes_avant}, après : {nb_communautes_apres}")
    fin = time.time()
    print(f"Temps d'exécution : {fin - deb:.4f} secondes")  # Phase 1 : 19 min pour le fichier first_hierarchical_level_unweighted_undirected.txt
                                                            # Phase 2 : 12 sec pour les trois fichiers de teste
                                                            # Optimisation ~3sec mais la minimisation de commu n'est pas moindre 
                                                            