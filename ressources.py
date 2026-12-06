import temps

def reste(agenda, ressource, date_limite, reserve_depart, date_depart=None, a_qui=None):
    """
    Renvoie ce qui reste d'une ressource à la fin de date_limite
    Paramètre : l'agenda, la ressource, la date limite et la réserve de départ
    Retourne : ce qu'il reste de la ressource à la date limite
    """
    reserve = reserve_depart
    for entree in agenda:
        if date_depart is not None:
            date_debut = date_depart
        else:
            date_debut = entree["debut"][:10]
        for date_entree in temps.occurrences(entree, date_debut, date_limite):
            for ress in entree["ressources"]:
                if a_qui is None:
                    if ress["nom"] == ressource:
                        reserve += ress["quantite"]
                else:
                    if ress["nom"] == ressource and entree["pour_qui"] == a_qui:
                        reserve += ress["quantite"]

    return reserve

def est_trop_chargee(agenda, jour, a_qui=None):
    """
    Dit si une journée est trop chargé selon le niveau d'énergie, niveau de départ : 10, si ça passe en dessous de 0 c'est trop chargé.
    Paramètre : l'agenda, la journée
    Renvoie True si elle est trop chargée , et False sinon
    """
    chargee = False
    energie = reste(agenda, "énergie", jour, 10, jour, a_qui)
    if energie < 0:
        chargee = True
    return chargee