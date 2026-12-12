import json
import os
import sys
from datetime import datetime, date, timedelta
import temps, ressources, messagerie, saisie

COMMANDES_DISPONIBLES = "Commandes disponibles :\nagenda.py\nagenda.py aujourdhui\nagenda.py jour AAAA-MM-JJ\nagenda.py ajouter \"Une phrase exemple pour un ajout dans l'agenda\""


def sauvegarder(agenda, chemin):
    """
    Utilise json
    Ecrit le dictionnaire agenda dans un fichier json grâce à son chemin
    """
    dirname = os.path.dirname(chemin)
    if dirname != "":
        os.makedirs(dirname, exist_ok=True)
        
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
    Retourne True si l'entrée a été ajouté à l'agenda, False si il y a eu une erreur et aucun ajout.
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
            return False
    except ValueError:
        print(f"La date \"{debut}\" n'est pas valide, rien n'a été ajouté")
        return False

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
    return True

    
def afficher_journee(agenda, jour):
    """
    Affiche les entrées d'un jour, triées par heure, le reste à vivre en euros à ce jour, et l'énergie prévue pour moi en fin de journée
    Paramètres : l'agenda et le jour demandé
    Ne retourne rien
    """
    print(message_du_jour(agenda, jour))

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

def message_du_jour(agenda, jour):

    """
    Crée un str avec le message du jour : les entrées d'un jour, triées par heure, le reste à vivre en euros à ce jour, et l'énergie prévue pour moi en fin de journée
    Paramètres : l'agenda et le jour demandé
    Retourne message
    """

    message = f"Agenda du {jour}\n"
    planning = []

    for entree in agenda:
        heure = entree["debut"][10:]
        for date_entree in temps.occurrences(entree, jour, jour):
            entree_c = entree.copy()
            entree_c["debut"] = date_entree + heure
            planning.append(entree_c)
    planning.sort(key=temps.debut)
    if len(planning) > 0:
        for entree in planning:
            message += f"{entree['debut'][11:]} {entree['titre']} ({entree['pour_qui']})\n"
    else:
        message += f"Rien de prévu\n"

    argent = ressources.reste(agenda, "argent", jour, 420)
    message += f"Reste à vivre ce soir : {argent} €\n"
    energie = ressources.reste(agenda, "énergie", jour, 10, jour, "moi")
    if energie < 0:
        message += f"Énergie prévue pour moi : {energie} / 10\n"
        message += f"La journée est trop chargée !"
    else:
        message += f"Énergie prévue pour moi : {energie} / 10"
    
    return message
   
if __name__ == "__main__":

    agenda = charger("donnees/agenda.json")

    if agenda is not None:
        if len(sys.argv) == 1:
            afficher_semaine(agenda, "2026-11-23", "2026-11-29")
            sauvegarder(agenda, "donnees/agenda.json")
        elif len(sys.argv) == 2:
            if sys.argv[1] == "aujourdhui":
                auj = str(date.today())
                msg = message_du_jour(agenda, auj)
                if messagerie.envoyer(msg) is True:
                    print("Le message a été envoyé")
                else:
                    print("Echec dans l'envoi du message")
            else:
                print(COMMANDES_DISPONIBLES)
        elif len(sys.argv) == 3:
            if sys.argv[1] == "jour":
                jr = sys.argv[2]
                if len(jr) == 10:
                    try:   
                        datetime.strptime(jr,"%Y-%m-%d")
                    except ValueError:
                        print(f"La date \"{jr}\" n'est pas valide, rien n'a été ajouté")
                    else:      
                        msg = message_du_jour(agenda, jr)
                        if messagerie.envoyer(msg) is True:
                            print("Le message a été envoyé")
                        else:
                            print("Echec dans l'envoi du message")
                else:
                    print(f"La date \"{jr}\" n'est pas valide, rien n'a été ajouté")
            elif sys.argv[1] == "ajouter":
                nv_dic = saisie.analyser(sys.argv[2], str(date.today()))
                if nv_dic is not None:
                    nv_entree = saisie.vers_entree(nv_dic)
                    if ajouter_entree(agenda, nv_entree["titre"], nv_entree["type"], nv_entree["debut"], nv_entree["pour_qui"], nv_entree["ressources"], nv_entree["duree_min"], nv_entree["recurrence"]) is False:
                        print("Une erreur est survenue dans l'ajout dans l'agenda")
                    else:
                        sauvegarder(agenda, "donnees/agenda.json")
                        print(f"{nv_entree['debut']} {nv_entree['titre']} ({nv_entree['type']}, {nv_entree['pour_qui']})", end=" ")
                        for ress in nv_entree["ressources"]:
                            print(f"{ress['nom']} {ress['quantite']}", end=" ")
                        print()
                else:
                    print("Pas de réponse de Gemini : saisie à la main")
                    titre = input("Titre de l'entrée:")
                    type_entree = input("Type de l'entrée:")
                    debut = input("Date et heure de l'entrée AAAA-MM-JJ HH:MM ou AAAA-MM-JJ ")
                    pour_qui = input("Pour qui est cette entrée:")
                    if ajouter_entree(agenda, titre, type_entree, debut, pour_qui) is False:
                        print("Une erreur est survenue dans l'ajout dans l'agenda")
                    else:
                        sauvegarder(agenda, "donnees/agenda.json")
                        print(f"{debut} {titre} ({type_entree}, {pour_qui})")
                        
            else:
                print(COMMANDES_DISPONIBLES)
        else:
            print(COMMANDES_DISPONIBLES)
    else:
        print("Rien n'est fait, rien n'est envoyé")