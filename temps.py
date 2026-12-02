from datetime import datetime, date, timedelta

def debut(entree):
    return entree["debut"]

def occurrences(entree, premier_jour, dernier_jour):
    """
    donne les jours où une entrée a lieu dans une période. Commence par le cas sans récurrence.
    Paramètres : une entrée, le premier jour, et le dernier jour
    Renvoie une liste de date
    """
    occurrences = []
    if entree.get("recurrence") is None:
        if entree["debut"][:10] >= premier_jour and entree["debut"][:10] <= dernier_jour:
            occurrences.append(entree["debut"][:10])
        return occurrences
    if entree["recurrence"] == "mensuelle":
        difference_an = int(dernier_jour[:4]) - int(premier_jour[:4])
        difference_mois = int(dernier_jour[5:7]) - int(premier_jour[5:7]) + 12*difference_an
        mois_en_cours = int(premier_jour[5:7])
        annee_en_cours = int(premier_jour[:4])
        for i in range(difference_mois+1):
            jour_en_cours = int(entree["debut"][8:10])
            while True:
                try:
                    jour = f"{annee_en_cours}-" + f"{mois_en_cours:02d}-" + f"{jour_en_cours:02d}"
                    datetime.strptime(jour, "%Y-%m-%d")
                    break
                except ValueError:
                    jour_en_cours = jour_en_cours - 1
            mois_en_cours = mois_en_cours + 1
            if mois_en_cours == 13:
                mois_en_cours = 1
                annee_en_cours = annee_en_cours + 1
            if jour >= premier_jour and jour <= dernier_jour and jour >= entree["debut"][:10]:
                occurrences.append(jour)
    return occurrences

def chevauchement(agenda, jour):
    """
    Elle repère les entrées d'une même personne qui se chevauchent. Les entrées sans heure ou sans durée ne sont pas concernées.
    Paramètre : l'agenda et le jour en question
    """
    chev = False
    planning = []
    for entree in agenda:
        heure = entree["debut"][10:]
        for date_entree in occurrences(entree, jour, jour):
            entree_c = entree.copy()
            entree_c["debut"] = date_entree + heure
            if len(entree_c["debut"]) == 16 and entree_c["duree_min"] is not None:
                planning.append(entree_c)
    for entree in planning:
        entree["heure_debut"] = datetime.strptime(entree["debut"],"%Y-%m-%d %H:%M")
        duree = timedelta(minutes=entree["duree_min"])
        entree["heure_fin"] = entree["heure_debut"] + duree
        print(entree)
    for i in range(len(planning)):
        for j in range(i+1, len(planning)):
            if  planning[j]["heure_debut"] < planning[i]["heure_debut"] < planning[j]["heure_fin"] or planning[j]["heure_debut"] < planning[i]["heure_fin"] < planning[j]["heure_fin"]:
                chev = True
            if  planning[i]["heure_debut"] < planning[j]["heure_debut"] < planning[i]["heure_fin"] or planning[i]["heure_debut"] < planning[j]["heure_fin"] < planning[i]["heure_fin"]:
                chev = True
            if planning[j]["heure_debut"] == planning[i]["heure_debut"] and planning[j]["heure_fin"] == planning[i]["heure_fin"]:
                chev = True
    return chev