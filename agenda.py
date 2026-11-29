import json
from datetime import datetime, date, timedelta

def sauvegarder(agenda, chemin):
    with open(chemin, "w", encoding="utf-8") as fichier_json:
        json.dump(agenda, fichier_json)

def charger(chemin):
    """
    Permet de charger un agenda
    Paramètre : le chemin vers le fichier json qui contient l'agenda
    Retour : 
             La liste présente dans le fichier json
             SI le fichier est introuvable, renvoie une liste vide
             SI le fichier est abîmé, ne touche à rien, renvoie None

    """
    chargement = []
    try:
        with open(chemin, encoding="utf-8") as fichier_json:
            chargement = json.load(fichier_json)
            return chargement
    except FileNotFoundError:
        print("Fichier introuvable")
        return chargement
    except json.decoder.JSONDecodeError:
        print("Fichier abîmé")
        

def debut(entree):
    return entree["debut"]

def ajouter_entree(agenda, titre, type_entree, debut, pour_qui, recurrence=None, ressources=None, duree_min=None):
    """
    Permet d'ajouter une entrée à l'agenda
    Paramètres : l'agenda, le titre de l'entrée, le type d'entrée, la date et l'heure du début, pour qui, les ressources nécessaires et la durée de l'entrée
    Ne retourne rien.
    """
    if ressources is None:
        ressources = []
    try:
        if len(debut) == 10:
            datetime.strptime(debut,"%Y-%m-%d")
        elif len(debut) == 16:
            datetime.strptime(debut,"%Y-%m-%d %H:%M")
        else:
            print(f"La date \"{debut}\" n'est pas valide, rien n'a été ajouté")
            return
    except ValueError:
        print(f"La date \"{debut}\" n'est pas valide, rien n'a été ajouté")
        return

    entree = {
        "titre": titre,
        "type": type_entree,
        "debut": debut, 
        "duree_min": duree_min,
        "pour_qui": pour_qui,
        "recurrence" : recurrence,
        "ressources": ressources,
        }
    agenda.append(entree)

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
        else:
            return occurrences
    if entree["recurrence"] == "mensuelle":
        difference_an = int(dernier_jour[:4]) - int(premier_jour[:4])
        difference_mois = int(dernier_jour[5:7]) - int(premier_jour[5:7]) + 12*difference_an
        mois_en_cours = int(premier_jour[5:7])
        annee_en_cours = int(premier_jour[:4])
        for i in range(difference_mois+1):
            jour = f"{annee_en_cours}-" + f"{mois_en_cours:02d}" + entree["debut"][7:10]
            mois_en_cours = mois_en_cours + 1
            if mois_en_cours == 13:
                mois_en_cours = 1
                annee_en_cours = annee_en_cours + 1
            if jour >= premier_jour and jour <= dernier_jour and jour >= entree["debut"][:10]:
                occurrences.append(jour)
    return occurrences
    
def afficher_journee(agenda, jour):
    """
    Affiche les entrées d'un jour, triées par heure
    Paramètres : l'agenda et le jour demandé
    Ne retourne rien
    """
    planning = []
    for entree in agenda:
        if entree["debut"][:10] == jour:
            planning.append(entree)

    planning.sort(key=debut)
    print(planning)

def afficher_semaine(agenda, premier_jour, dernier_jour):
    """
    Affiche chaque jour qui a des entrées, dans l'ordre
    Paramètre: l'agenda, le premier jour, le dernier jour
    """
    print(f"Semaine du {premier_jour} au {dernier_jour}")
    semaine = []
    jour = ""
    for entree in agenda:
        heure = entree["debut"][10:]
        for date in occurrences(entree, premier_jour, dernier_jour):
            entree_c = entree.copy()
            entree_c["debut"] = date + heure
            semaine.append(entree_c)
    semaine.sort(key=debut)
    for entree in semaine:
        if(entree["debut"][:10] != jour):
            jour = entree["debut"][:10]
            print(f"- {jour}")
            if est_trop_chargee(semaine, jour) is True:
                print("La journée est trop chargée !")
        print(f"{entree['debut'][10:]} {entree['titre']} ({entree['type']}, {entree['pour_qui']})", end=" ")
        for ress in entree["ressources"]:
            print(f"{ress['nom']}  {ress['quantite']}")
            
def reste(agenda, ressource, date_limite, reserve_depart, date_depart=None):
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
        for date in occurrences(entree, date_debut, date_limite):
            if date <= date_limite:
                for ress in entree["ressources"]:
                    if ress["nom"] == ressource:
                        reserve += ress["quantite"]
    return reserve

def est_trop_chargee(agenda, jour):
    """
    Dit si une journée est trop chargé selon le niveau d'énergie, niveau de départ : 10, si ça passe en dessous de 0 c'est trop chargé.
    Paramètre : l'agenda, la journée
    Renvoie True si elle est trop chargée , et False sinon
    """
    chargee = False
    energie = reste(agenda, "énergie", jour, 10, jour)
    if energie < 0:
        chargee = True
    return chargee
            
            
    

agenda = charger("donnees/agenda.json")

afficher_semaine(agenda, "2026-11-23", "2026-11-29")

if agenda is not None:
    afficher_semaine(agenda, "2027-01-04", "2027-01-10")
    sauvegarder(agenda, "donnees/agenda.json")