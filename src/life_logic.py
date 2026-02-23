# life_logic.py

def prochaine_generation(cellules_vivantes):
    """
    cellules_vivantes : set[(ligne, colonne)]
    retourne : nouveau set[(ligne, colonne)]
    """
    compteur_voisins = {}

    # Compter les voisins UNIQUEMENT autour des cellules vivantes
    for (ligne, colonne) in cellules_vivantes:
        for dl in (-1, 0, 1):
            for dc in (-1, 0, 1):
                if dl == 0 and dc == 0:
                    continue
                pos = (ligne + dl, colonne + dc)
                compteur_voisins[pos] = compteur_voisins.get(pos, 0) + 1

    nouvelle_generation = set()

    for cellule, nb_voisins in compteur_voisins.items():
        if nb_voisins == 3 or (nb_voisins == 2 and cellule in cellules_vivantes):
            nouvelle_generation.add(cellule)

    return nouvelle_generation