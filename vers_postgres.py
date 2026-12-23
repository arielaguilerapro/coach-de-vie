import sys
import os
import psycopg
import json
import temps
import agenda
from dotenv import load_dotenv

def rend_ressources(entree):
    argent = None
    energie = None
    for ress in entree["ressources"]:
        if ress["nom"] == "argent":
            argent = ress["quantite"]
        if ress["nom"] == "énergie":
            energie = ress["quantite"]
    return argent, energie
        
def recup_agenda(liste_agenda):
    liste_complete = []
    liste_tuple = []
    for entree in liste_agenda:
        heure = entree["debut"][10:]
        for date_entree in temps.occurrences(entree, entree["debut"][:10], "2027-12-31"):
            entree_c = entree.copy()
            entree_c["debut"] = date_entree + heure
            liste_complete.append(entree_c)
    for entree in liste_complete:
        jour = entree["debut"][:10]
        heure = entree["debut"][11:]
        if heure == "":
            heure = None
        titre = entree["titre"]
        ty = entree["type"]
        duree_min = entree["duree_min"]
        pour_qui = entree["pour_qui"]
        recurrence = entree["recurrence"]
        argent, energie = rend_ressources(entree)
        liste_tuple.append((jour, heure, titre, ty, duree_min, pour_qui, recurrence, argent, energie))
    return liste_tuple


liste_agenda = agenda.charger("donnees/agenda.json")

if liste_agenda == [] or liste_agenda is None:
    sys.exit("Aucun agenda n'a été envoyé vers postgres")

if load_dotenv() is False:
    sys.exit("Fichier .env introuvable")

mdp = os.getenv("POSTGRES_PASSWORD")
if mdp is None:
    sys.exit("Mot de passe postgres introuvable dans le fichier .env")
try:
    with psycopg.connect(host="localhost", port=5432, dbname="coach", user="coach", password=mdp) as conn:
        conn.execute("DELETE FROM agenda")
        liste_tuple = recup_agenda(liste_agenda)
        for tup in liste_tuple:
            conn.execute("INSERT INTO agenda VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)",tup)
        retour = conn.execute("SELECT * FROM agenda").fetchall()
        print(f"Voici la table qui a été envoyé à la base de donnée SQL Postgres: {retour}")
        print(f"Elle contient {len(liste_tuple)} lignes")
except psycopg.OperationalError as err:
    print(f"Impossible de se connecter à Postgres : {err}")