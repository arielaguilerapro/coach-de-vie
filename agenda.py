import json
import os
from datetime import datetime, date, timedelta
import temps, ressources

def sauvegarder(agenda, chemin):
    """
    Utilise json
    Ecrit le dictionnaire agenda dans un fichier json grâce à son chemin
    """
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    with open(chemin, "w", encoding="utf-8") as fichier_json:
        json.dump(agenda, fichier_json)

def charger(chemin):
    """
    Utilise json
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

def ajouter_entree(agenda, titre, type_entree, debut, pour_qui, ressources=None, duree_min=None, recurrence=None):
    """
    Permet d'ajouter une entrée à l'agenda
    Paramètres : l'agenda, le titre de l'entrée, le type d'entrée, la date et l'heure du début, pour qui, les ressources nécessaires, la durée de l'entrée et sa récurrence.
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

    
def afficher_journee(agenda, jour):
    """
    Affiche les entrées d'un jour, triées par heure
    Paramètres : l'agenda et le jour demandé
    Ne retourne rien
    """
    planning = []
    for entree in agenda:
        heure = entree["debut"][10:]
        for date_entree in temps.occurrences(entree, jour, jour):
            entree_c = entree.copy()
            entree_c["debut"] = date_entree + heure
            planning.append(entree_c)

    planning.sort(key=temps.debut)
    print(planning)

def afficher_semaine(agenda, premier_jour, dernier_jour):
    """
    Affiche chaque jour qui a des entrées, dans l'ordre
    Paramètre: l'agenda, le premier jour, le dernier jour
    """
    print(f"Semaine du {premier_jour} au {dernier_jour}")
    semaine = []
    jour = ""
    personne = []
    for entree in agenda:
        heure = entree["debut"][10:]
        for date_entree in temps.occurrences(entree, premier_jour, dernier_jour):
            entree_c = entree.copy()
            entree_c["debut"] = date_entree + heure
            semaine.append(entree_c)
    semaine.sort(key=temps.debut)
    for entree in semaine:
        if(entree["debut"][:10] != jour):
            jour = entree["debut"][:10]
            personne = []
            print(f"- {jour}")
        if entree["pour_qui"] not in personne:
            personne.append(entree["pour_qui"])
            if ressources.est_trop_chargee(semaine, jour, entree["pour_qui"]) is True:
                print(f"La journée est trop chargée pour {entree["pour_qui"]} !")
        print(f"{entree['debut'][10:]} {entree['titre']} ({entree['type']}, {entree['pour_qui']})", end=" ")
        for ress in entree["ressources"]:
            print(f"{ress['nom']} {ress['quantite']}", end=" ")
        print()

   
if __name__ == "__main__":
    agenda = charger("donnees/agenda.json")

    if agenda is not None:
        afficher_semaine(agenda, "2026-11-23", "2026-11-29")
        sauvegarder(agenda, "donnees/agenda.json")