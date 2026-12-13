import json
import saisie
import csv

chargement = []
try:
    with open("radar.json", encoding="utf-8") as fichier_json:
        chargement = json.load(fichier_json)
except FileNotFoundError:
    print("Fichier introuvable")
except json.decoder.JSONDecodeError:
    print("Fichier abîmé")

en_tete = ["Phrase", "Attendu", "Obtenu", "Résultat"]
with open('radar.csv', 'w', encoding="utf-8", newline="") as fichier_csv:
    writer = csv.writer(fichier_csv, delimiter=',')
    writer.writerow(en_tete)    
    resultat = []
    for cas in chargement:
        entree = {}
        dic_rep = saisie.analyser(cas["phrase"], "2026-12-07")
        if dic_rep is not None:
            entree = saisie.vers_entree(dic_rep)
            ok = True
            for cle in cas["attendu"]:
                if entree[cle] != cas["attendu"][cle]:
                    ok = False
        else:
            ok = False
            entree = "Pas de réponse"
        if ok is True:
            resultat.append(1)
            writer.writerow([cas["phrase"], cas["attendu"], entree, "réussi"])    
        else:
            writer.writerow([cas["phrase"], cas["attendu"], entree, "raté"])   
            resultat.append(0)
reussi = 0
for res in resultat:
    if res == 1:
        reussi = reussi + 1 
pourcentage = (reussi / len(resultat)) * 100
print(f"{reussi}/{len(resultat)}. Il y a eu {pourcentage} % de réussite")

 
    