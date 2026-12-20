import os
import requests
import json
from dotenv import load_dotenv
from datetime import datetime

NOM_MODELE = "gemini-3.5-flash-lite"
ADRESSE_GEMINI = "https://generativelanguage.googleapis.com/v1beta/interactions"

def nom_du_jour(jour):

    jr = datetime.strptime(jour,"%Y-%m-%d")
    semaine = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]
    return semaine[jr.weekday()]

def vers_entree(champs):

    if champs["heure"] != "aucune":
        debut = f"{champs['jour']} {champs['heure']}"
    else:
        debut = champs["jour"]
    if champs["duree_min"] != 0:
        duree_min = champs["duree_min"]
    else:
        duree_min = None
    if champs["recurrence"] != "aucune":
        recurrence = champs["recurrence"]
    else:
        recurrence = None

    ressources = []
    ener = {"faible" : -2, "moyenne": -4, "forte": -6}

    if champs["montant"] != 0:
        montant = -champs["montant"]
        if champs["type"] == "revenu":
            montant = -montant
        ressources.append({"nom": "argent", "quantite": montant, "statut": "estimée"})
    if champs["energie"] != "aucune":
        ressources.append({"nom": "énergie", "quantite": ener[champs["energie"]], "statut": "estimée"})
    

    entree = {
    "titre": champs["titre"],
    "type": champs["type"],
    "debut": debut, 
    "duree_min": duree_min,
    "pour_qui": champs["pour_qui"],
    "recurrence" : recurrence,
    "ressources": ressources,
    }

    return entree

def analyser(phrase, jour):

    prompt = f"""Extrais les champs d'une phrase d'agenda de cette phrase : {phrase} ,
    date de référence: {nom_du_jour(jour)} {jour}, 
    tu dois suivre ces règles :
    Type : un rendez-vous se passe avec quelqu'un, à une heure (dentiste, cinéma, coiffeur) ; une tâche est à faire (courses, appel, démarche) ; une séance, c'est du sport ; une dépense est un paiement (facture, loyer) ; un revenu, de l'argent qui rentre (salaire).
    Jour : un jour de la semaine désigne le prochain, « jeudi » est le jeudi qui vient ; une date sans année, la prochaine fois qu'elle arrive.
    Pour qui : foyer pour les courses, les factures, le loyer, le salaire et les repas en famille ; un prénom quand la phrase en nomme un ; moi sinon.
    Énergie : faible pour un rendez-vous ; moyenne pour une séance de sport ordinaire ; forte pour un effort long ou physique (randonnée, déménagement) ; aucune pour le reste.
    Si la phrase ne le dit pas : jour = la date de référence, heure = « aucune », durée = 0, pour qui = moi, montant = 0, énergie et récurrence = « aucune ».
    """
    dic = {
    "model": NOM_MODELE,
    "input": prompt,
    "store": False,
    "response_format": {
        "type": "text",
        "mime_type": "application/json",
        "schema": {
        "type": "object",
        "properties": {
            "titre": {"type": "string", "description": "court, avec une majuscule : « Dentiste »"},
            "type": {"type": "string", "enum": ["rendez-vous", "tâche", "repas", "séance", "dépense", "revenu"]},
            "jour": {"type": "string", "description": "AAAA-MM-JJ"},
            "heure": {"type": "string", "description": "HH:MM sur 24 h (08:30), ou « aucune »"},
            "duree_min": {"type": "integer", "description": "des minutes, 0 plutôt qu'inventer"},
            "pour_qui": {"type": "string", "description": "moi, foyer ou un prénom"},
            "montant": {"type": "integer", "description": "des euros, sans signe, 0 plutôt qu'inventer"},
            "energie": {"type": "string", "enum": ["aucune", "faible", "moyenne", "forte"], "description": "aucune plutôt qu'inventer"},
            "recurrence": {"type": "string", "enum": ["aucune", "hebdomadaire", "mensuelle"], "description": "aucune plutôt qu'inventer"},
        },
        "required": ["titre", "type", "jour", "heure", "duree_min", "pour_qui", "montant", "energie", "recurrence"]
        }
    }
    }

    if load_dotenv() is True:
        if os.getenv("GEMINI_API_KEY") is not None:
            hea = {"x-goog-api-key": os.getenv("GEMINI_API_KEY")}
        else:
            print("Pas de clé API trouvé dans le fichier .env")
            return None
        try:
            r = requests.post(ADRESSE_GEMINI, headers=hea, json=dic, timeout=30)
            status = r.status_code
            if status != 200:
                if status == 401:
                    print("La clé API n'est pas valide")
                    return None
                elif status == 404:
                    print("Impossible d'accéder à la page du serveur, vérifiez le lien et le nom du modèle")
                    return None
                elif status == 429:
                    print("le quota gratuit du jour ou la limite de demande par minute, ou par jour est épuisé")
                    return None
                else:
                    print(f"Il y a eu une erreur {status}")
                    return None
            else:
                data = r.json()
                prix = (data['usage']['total_input_tokens']*0.30/1000000) + (data['usage']['total_output_tokens']*2.5/1000000) + (data["usage"].get("total_thought_tokens", 0)*2.5/1000000)
                print(f"Prix au tarif payant: {prix:.6f} $")
                reponse = None
                for step in data["steps"]:
                    if step["type"] == "model_output":
                        reponse = step["content"][0]["text"]
                if reponse is not None:
                    dict_rep = json.loads(reponse)
                    return dict_rep
                else: 
                    print("Pas de réponse de Gemini")
                    return None
        except requests.RequestException:
            print(f"Il y a eu une erreur réseau, vérifiez la connexion internet")
            return None
    else:
        print("Pas de fichier .env trouvé")
        return None