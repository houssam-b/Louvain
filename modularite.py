def modularite(graphe, partition):
    Q = 0.0
    m = graphe.poids_total()  # somme des poids des arêtes
    
    # Éviter division par zéro
    if m == 0:
        return 0.0
    
    for i in graphe.sommets:
        for j in graphe.voisins(i):
            if partition[i] == partition[j]:
            #    A_ij = 1
                A_ij = graphe.poids_arete(i, j) if graphe.oriente else graphe.poids_arete(i, j) / 2
                k_i = graphe.degre_pondere(i)
                k_j = graphe.degre_pondere(j)
                Q += A_ij - (k_i * k_j) / (2 * m)
    
    return Q / (2 * m)
def gain_modularite(k_i_in, degre_i, somme_totale_communaute, m):
    """
    Calcule le gain de modularité lors du déplacement d’un sommet vers une autre communauté.
    Version simplifiée.
    """
    return (k_i_in / (2*m)) - (somme_totale_communaute * degre_i) / ((2 * m)**2)
