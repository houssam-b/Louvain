from modularite import modularite,gain_modularite
from collections import defaultdict
from graphe import Graphe
import random
    
def initialiser_communautes(graphe):
    communaute = {}
    for sommet in graphe.sommets:
        communaute[sommet] = sommet  # chaque sommet est sa propre communaute
    return communaute

def calculer_poids_communautes(graphe, partition):
    poids = defaultdict(int)
    for u in graphe.sommets:
        c = partition[u]
        poids[c] += sum(graphe.adj[u].values())  # somme pondérée des arêtes
    return poids

def phase1(graphe):
    """
    Phase 1 de l'algorithme de Louvain avec calcul incrémental du gain de modularité.
    """
    partition = initialiser_communautes(graphe)
    m = graphe.poids_total()  # somme des poids des arêtes

    if m == 0:
        return partition

    degres = {s: graphe.degre_pondere(s) for s in graphe.sommets}
    poids_communautes = calculer_poids_communautes(graphe, partition)

    amelioration = True
    
    while amelioration:
        amelioration = False
        sommets = list(graphe.sommets)
        random.shuffle(sommets)

        for sommet in sommets:
            comm_actuelle = partition[sommet]
            degre_sommet = degres[sommet]

            # Retirer le sommet temporairement
            partition[sommet] = None
            poids_communautes[comm_actuelle] -= degre_sommet

            # Connexions pondérées du sommet vers chaque communauté voisine
            connexions = defaultdict(float)
            for voisin, poids in graphe.adjacent(sommet):
                comm_voisin = partition[voisin]
                if comm_voisin is not None:
                    connexions[comm_voisin] += poids
        

            meilleur_commu = comm_actuelle
            meilleur_gain = 0.0

            for comm_candidate, k_i_in in connexions.items():
                sum_tot = poids_communautes[comm_candidate]
                gain = gain_modularite(k_i_in, degre_sommet, sum_tot, m)
                if gain > meilleur_gain:
                    meilleur_gain = gain
                    meilleur_commu = comm_candidate

            # Réintégrer le sommet dans la meilleure communauté
            partition[sommet] = meilleur_commu
            poids_communautes[meilleur_commu] += degre_sommet

            if meilleur_commu != comm_actuelle:
                amelioration = True

    return partition


#  Phase 2 :
def phase2(graphe, partition):
    """
    Phase 2 ultra-optimisée avec caching et traitement direct
    """
    # Créer un nouveau graphe
    nouveau_graphe = Graphe(oriente=graphe.oriente)
    
    # Renumérisation optimisée des communautés
    communautes_id = {}
    id_counter = 0
    
    for sommet, communaute in partition.items():
        if communaute not in communautes_id:
            communautes_id[communaute] = id_counter
            nouveau_graphe.ajouter_sommet(id_counter)
            id_counter += 1
    
    # Cache des poids entre communautés
    poids_aretes = defaultdict(lambda: defaultdict(int))
    
    
    # Un seul passage sur toutes les arêtes
    for u in graphe.sommets:
        comm_u_id = communautes_id[partition[u]]
        
        for v in graphe.voisins(u):
            comm_v_id = communautes_id[partition[v]]
           # poids_aretes[comm_u_id][comm_v_id] += 1 # nombre d'arêtes
            poids = graphe.adj[u][v] 
            poids_aretes[comm_u_id][comm_v_id] += poids # somme des poids entre commu

    
    # Ajouter les arêtes au nouveau graphe
    for comm_u_id, voisins in poids_aretes.items():
        for comm_v_id, poids in voisins.items():
          #  nouveau_graphe.ajouter_arete(comm_u_id, comm_v_id)
            if comm_u_id != comm_v_id or not graphe.oriente:
                # Ajouter l'arête avec le poids total
                nouveau_graphe.ajouter_arete(comm_u_id, comm_v_id, poids)
                # Si le graphe est non orienté, ajouter l'arête dans l'autre sens
                
    
    return nouveau_graphe

def louvain_complet(graphe):
    """
    Algorithme de Louvain ultra-optimisé
    """
    # Partition initiale
    partition_finale = initialiser_communautes(graphe)
    
    # Traquer le niveau de hiérarchie et le graphe actuel
    niveau = 0
    graphe_actuel = graphe
    amelioration = True
    
    # Structure pour maintenir les mappings des communautés entre les niveaux
    mappings = []
    valeur_modularite = modularite(graphe_actuel, partition_finale)
    while amelioration:
       # print(f"Niveau {niveau} de la hiérarchie")
        
        # Phase 1
        nouvelle_partition = phase1(graphe_actuel)
        
        # Vérifier s'il y a eu amélioration
        nouvelle_modularite = modularite(graphe_actuel, nouvelle_partition)

        if nouvelle_modularite - valeur_modularite > 0.000001:
            amelioration = True
            valeur_modularite = nouvelle_modularite
        else:
            amelioration = False
            break

        
       
        # Stocker le mapping pour ce niveau
        mappings.append(nouvelle_partition)
        
        # Phase 2
        nouveau_graphe = phase2(graphe_actuel, nouvelle_partition)
        
        # Si pas de réduction, arrêter
        if nouveau_graphe.nombre_sommets() >= graphe_actuel.nombre_sommets():
            break
        
        # Passer au niveau suivant
        graphe_actuel = nouveau_graphe
        niveau += 1
    
    # Reconstruire la partition finale
    for sommet in graphe.sommets:
        communaute = sommet
        for mapping in mappings:
            if communaute in mapping:
                communaute = mapping[communaute]
        partition_finale[sommet] = communaute
    
    return partition_finale