## Mardi 24 novembre
- Début : 17 h 15 · Fin : 20h15
- J'ai perdu beaucoup de temps à me mettre en place
- Fait :
  - OpenClassrooms partie 3, chapitre 3 « Chargez des données avec Python », et son exercice P3C3 (test réussi)
  - JSON : dumps / loads, dump / load, encodage
  - Atelier « enregistrer et recharger » : sauvegarder fonctionne, charger est écrit
- Écarts par rapport au planning :
  - Première séance le soir après le travail : efficacité réduite
  - Le chapitre 3 s'appuie sur le chapitre 2 (web scraping), absent du planning : du temps perdu sur un passage
  - L'exercice du chapitre n'était pas compté dans le temps du cours
  - Bloc exceptions pas encore fait : deuxième moitié de la séance, demain soir
- Questions et points en suspens :
  - Où appeler charger au lancement, et que deviennent les 8 ajouter_entree ?
  - Ligne 8 : encodage manquant dans le open de charger
  - P3C3 : transform modifie et renvoie le tableau, style sort() ou sorted() ?

## Mercredi 25 novembre
- Début : 17 h 35 · Fin : 18 h 55
- Séance 1, partie B (1 h 30 prévue) : finie avec 10 min d'avance, utilisées pour les points en suspens
- Fait :
  - Test de relance : 8 entrées après deux lancements (déjà fait mardi soir)
  - Passerelle erreurs : open dans un try / except
  - Atelier « un chargement qui ne plante jamais » : charger renvoie la liste (fichier normal), une liste vide (fichier absent) ou None (fichier abîmé), et le script ne sauvegarde que si agenda n'est pas None
  - Contrôle de la séance 1 : les 3 tests passent (relancé deux fois : 8 entrées ; sans fichier : démarre vide ; fichier abîmé : un message, pas de plantage, fichier intact)
  - Les 8 ajouter_entree de démo retirés du code : les entrées sont dans donnees/agenda.json, avec une copie dans exemple_agenda.json à la racine
  - Docstring de charger
  - Passerelle dictionnaire : une fonction qui ajoute une clé à un dictionnaire reçu en paramètre
- Compris :
  - Une fonction qui arrive au bout sans return renvoie None
  - Une liste ou un dictionnaire modifié dans une fonction est aussi modifié à l'extérieur (objets « mutables ») ; donner une nouvelle valeur au paramètre, en revanche, ne se voit pas dehors
  - ^C dans le terminal = Ctrl+C : interrompt la ligne ou le programme en cours (sans sélection, ça ne copie pas)
- Réponses aux questions de mardi :
  - Charger au lancement et les 8 ajouter_entree : réglé
  - Encodage dans le open de charger : corrigé
  - P3C3 : transform modifie la liste reçue sur place (comme sort()) et la renvoie ; ce qu'elle renvoie est la même liste, pas une copie (contrairement à sorted())
- Temps réel (à peu près) : reprise 10 min · bloc erreurs 15 min · atelier 35 min · points en suspens et passerelle dictionnaire 15 min · commit et notes 5 min
- Écarts par rapport au planning :
  - Le code de l'atelier (try / except) était déjà écrit mardi soir : l'atelier a surtout servi à tester et à régler le cas du fichier abîmé
  - Les entrées de démo ne sont plus dans le code : à prendre en compte pour le jeu de test des séances 2 et 3
- Questions et points en suspens :
  - Ligne 14 : « Null » dans la docstring ; en Python, c'est None
  - Ligne 23 : le message dit « l'agenda a été créé » ; à ce moment-là, le fichier existe-t-il déjà ?
  - Où est passé l'appel à afficher_semaine ? Le script n'affiche plus rien
  - Ligne 95 : un espace de trop (17 au lieu de 16)
  - Hors planning : que se passe-t-il chez quelqu'un qui clone le dépôt, sans dossier donnees/ ? (la correction complète demande une notion pas encore vue)

## Jeudi 26 novembre
- Début : 18 h 30 environ · Fin :
- Séance 2, partie A (1 h 30 prévue), sur le PC du travail : une bonne partie du temps est partie dans l'installation
- Fait :
  - Installation sur le PC du travail : Python 3.15 (Python Install Manager, depuis le Microsoft Store), extension Python de VS Code, Git
  - Clone du dépôt OpenClassrooms : la première tentative a échoué, car l'adresse en /tree/main/P3 désigne une page du dépôt, pas le dépôt lui-même
  - OpenClassrooms partie 3, chapitre 1 « Importez des packages Python », et son exercice
  - Tutoriel 4.9.2 : les arguments nommés
  - Documentation de datetime, lue avec un guide pas à pas en deux étapes : les trois types (date, datetime, timedelta), puis strptime et les codes de format
  - Passerelle dates : les cinq lignes, prédiction puis lancement
- Réponses aux questions de mercredi :
  - Ligne 14, « Null » dans la docstring : déjà corrigé en None
  - Ligne 23 : au moment du print, le fichier n'existe pas encore (c'est sauvegarder qui le crée). Message corrigé en « Fichier introuvable »
  - Appel à afficher_semaine : remis, dans le if agenda is not None (avec un agenda None, afficher_semaine planterait)
  - Ligne 95 : espace de trop retiré
- Passerelle dates (prédiction → résultat) :
  - datetime.strptime("2027-02-31", "%Y-%m-%d") :
  - datetime.strptime("2026-11-25", "%Y-%m-%d %H:%M") :
  - datetime.strptime("2026-11-24 15:00", "%Y-%m-%d %H:%M").weekday() :
  - date(2026, 11, 24) + timedelta(days=7) :
  - datetime(2026, 11, 24, 15, 0) + timedelta(minutes=30) :
- Compris :
  - import datetime → il faut écrire datetime.datetime ; from datetime import datetime → datetime suffit
  - Un =0 dans une signature est une valeur par défaut : le paramètre est facultatif
  - Mieux vaut écrire le nom du paramètre, comme timedelta(days=7) : le code se relit beaucoup plus facilement
  - Un objet, ce sont des données et ce qu'on peut faire avec. La classe est le moule (datetime.datetime), l'objet est ce qui en sort
  - Python affiche un objet avec sa classe et ce qu'il contient, par exemple datetime.date(2026, 12, 25)
  - Une date moins une date donne un timedelta : c'est déjà programmé dans le module
  - %m le mois, %M les minutes ; %y l'année sur 2 chiffres, %Y sur 4 chiffres
  - strptime : le masque décrit la forme du texte, dans l'ordre qu'on veut. Ce que le masque ne demande pas prend une valeur par défaut (00:00, mois 01) ; ce qu'il demande doit être présent et au bon format, sinon ValueError
  - Python ne devine pas l'intention : %M à la place de %m donne une date fausse, sans erreur. Les résultats attendus du jeu de test servent à repérer ce genre d'erreur dans le masque
  - Le piège pour l'agenda : un seul masque ne peut pas accepter à la fois « jour seul » et « jour et heure »
- Temps réel (à peu près) :
- Écarts par rapport au planning :
  - Nouveau PC, sans Python ni Git : installation pendant la séance
  - La doc de datetime est difficile à lire sans aide : apprendre à lire une doc (carte des types, exemples en >>>, signatures, essais dans l'interpréteur)
  - Essais sur les arguments nommés sautés pour gagner du temps
  - Projet ramené par clé USB : il faut synchroniser les deux PC
- Questions et points en suspens :
  - afficher_semaine affiche toujours la semaine du 1er au 7 juin 2024 : choisir une semaine dont je connais le contenu
  - Après la ligne 1 de la passerelle, Python « s'en fout »-il vraiment des valeurs qu'il lit ?
  - Que se passe-t-il si le masque n'a pas l'année, ou pas le jour ? (essai à faire)
  - Essai à faire : timedelta(30)  # 30 minutes. Qui a raison, le commentaire ou le code ?
  - datetime(2026, 11, 24) et datetime.strptime(texte, masque) : qu'attend chacun entre ses parenthèses ?
  - Sans heure dans le texte, strptime renvoie-t-il un datetime.datetime ou un datetime.date ? (à vérifier avec type())
  - Synchroniser les deux PC par GitHub : git pull en début de séance, commit et git push en fin de séance
  - Hors planning : que se passe-t-il chez quelqu'un qui clone le dépôt, sans dossier donnees/ ? (toujours en suspens)

## Dimanche 29 novembre
- Début : 11 h 15 · Fin : 12 h 35 environ
- Séance 2, partie B (1 h 30 prévue) : finie en 1 h 20 environ ; la séance 3 suit l'après-midi
- Fait :
  - git pull en début de séance : le travail de jeudi, poussé depuis le PC du travail, est bien arrivé
  - Passerelle de réchauffage dans python -i agenda.py : type(agenda), agenda[0], agenda[0]["debut"], debut tout seul, et strptime avec un texte plus long que le masque
  - Atelier « refuser les dates impossibles » : ajouter_entree choisit le masque selon la longueur du début (10 : jour seul, 16 : jour et heure, sinon refus), dans un try / except ; une date refusée donne un message qui la cite, et rien n'est ajouté
  - Tests dans python -i, sur une liste à part (agenda_test) : 2027-02-31, 2027-02-29, 2026-11-24 25:00 et « demain » refusées ; 2028-02-29 et 2026-11-24 15:00 acceptées ; 2 entrées, bien affichées par afficher_semaine
  - Corrigé pendant les tests : %h au lieu de %H (ligne 45) ; l'entrée gardait le datetime au lieu du texte (ligne 56)
  - Passerelle récurrences : les quatre lignes, prédiction puis lancement
  - Contrôle de la séance 2 : le 31 février est refusé, sans plantage
- Réponses aux questions de jeudi :
  - afficher_semaine en juin 2024 : la période couvre maintenant les vraies entrées
  - Python « s'en fout »-il des valeurs ? Non : il vérifie que la date existe (31 février refusé). Il ne vérifie pas que le masque est celui qu'on voulait : le texte doit juste coller exactement au masque
  - datetime(2026, 11, 24) attend des nombres ; datetime.strptime attend deux textes, le texte à lire et le masque
  - Sans heure dans le texte, strptime renvoie quand même un datetime.datetime, à 00:00
  - Synchroniser les deux PC : git pull en début de séance, commit et git push en fin de séance. Ça marche
- Compris :
  - Liste : on repère un élément par son indice (sa position, à partir de 0) ; dictionnaire : par sa clé. agenda est une liste, chaque entrée est un dictionnaire
  - Trois debut dans le code : la clé "debut" (un texte), la fonction debut(entree), qui renvoie ce texte et sert de key à sort, et le paramètre debut de ajouter_entree
  - strptime : str-p-time, p pour parse (analyser). Une date impossible et un texte qui ne colle pas au masque donnent la même erreur, ValueError : un seul message générique suffit
  - if / elif / else : un seul else, toujours à la fin
  - return tout seul arrête la fonction : rien de ce qui suit ne s'exécute, et elle renvoie None. Pas besoin de copier-coller la construction de l'entrée
  - L'invite dit à qui on parle : PS C:\…> pour le terminal (commandes système), >>> pour Python. python agenda.py exécute le script puis s'arrête ; python -i agenda.py garde Python ouvert avec tout ce que le script a créé ; exit() ramène au terminal. Après une modification : enregistrer, exit(), relancer
  - Une liste doit exister avant d'être donnée à ajouter_entree : la fonction ajoute dedans, elle ne la crée pas
  - len() donne aussi la longueur d'un texte
  - f-string : un f devant le guillemet, et {variable} est remplacé par sa valeur. {5:02d} écrit l'entier sur deux chiffres, avec un zéro devant : pour les mois 01, 02, 03…
  - Des guillemets dans une chaîne entre doubles guillemets : apostrophes, « », ou \"
  - date.replace(month=…) change un champ de la date. date(2026, 1, 31).replace(month=2) donne une erreur : un loyer payé le 29, le 30 ou le 31 ne tombe pas tous les mois
- Temps réel (à peu près) : reprise et réchauffage 30 min · atelier 30 min · passerelle récurrences 10 min · commit et notes 10 min
- Écarts par rapport au planning :
  - Trois jours depuis la partie A : la reprise a pris 30 min au lieu de 5, avec une passerelle de réchauffage
  - Atelier fini en 30 min au lieu de 40, passerelle récurrences en 10 min au lieu de 15
  - Jeudi : séance trop décousue (installation du PC du travail, apprendre le git push en HTTPS), ses heures ne sont pas représentatives
- Questions et points en suspens :
  - Ligne 49 : le plan disait except ValueError. Quelles erreurs le except tout seul attrape-t-il ? Que verrait-on avec une faute de frappe dans un nom de variable, à l'intérieur du try ?
  - Lignes 43 et 45 : la variable moment sert-elle encore à quelque chose ?
  - Ligne 116 : afficher du 24 novembre au 16 décembre, c'est voulu ?
  - Loyer payé le 29, le 30 ou le 31 : le 1er du mois suivant, ou le dernier jour du mois ?
  - Facultatif : timedelta(30)  # 30 minutes, qui a raison, le commentaire ou le code ? Que se passe-t-il si le masque n'a pas l'année, ou pas le jour ?
  - Hors planning : que se passe-t-il chez quelqu'un qui clone le dépôt, sans dossier donnees/ ?

## Dimanche 29 novembre, après-midi et soir
- Début : 13 h 50 · Fin : 20 h 20
- Séance 3 (4 h prévues, en deux parties de 2 h) : faite d'une traite, avec une pause d'environ 45 min vers 16 h 20, puis prolongée le soir sur les points en suspens et les facultatifs. Restent le bilan de la semaine (dernière case : vérifier le dépôt sur GitHub) et la fin du bonus
- Fait :
  - Reprise des notes : except ValueError (passerelle de la faute de frappe), variable moment retirée
  - Clé "recurrence": "mensuelle" ajoutée à la main au loyer et au salaire, dans donnees/agenda.json
  - occurrences(entree, premier_jour, dernier_jour) : sans récurrence, mensuelle, passage d'année, rien avant le début de l'entrée
  - afficher_semaine s'appuie sur occurrences : une copie de l'entrée par jour, avec le jour et l'heure
  - reste s'appuie sur occurrences, chaque entrée partant de son propre début, avec un paramètre facultatif date_depart
  - Environnement virtuel .venv créé et activé (il a fallu autoriser les scripts dans PowerShell)
  - Passerelle énergie : get avec une valeur par défaut, nombre d'entrées par jour dans un dictionnaire
  - Atelier énergie : énergie du dentiste et deux entrées le 26 ; est_trop_chargee s'appuie sur reste (date de départ = le jour, réserve 10) ; afficher_semaine signale la journée trop chargée une seule fois, sous sa date
  - Jeu de test complet : 10 entrées après relance, dates impossibles refusées, 2028-02-29 acceptée, loyer le 5 de chaque mois, reste 1 626 / 2 354 / 1 704 €, énergie 4 le 24 et −1 le 26
  - Guillemets doubles dans agenda.py, sauf entre les accolades d'une f-string entre doubles
  - Publication : exemple_agenda.json mis à jour, commit « fin de la semaine 2 » et push
  - Le soir, points en suspens réglés : test redondant retiré dans reste, appel de afficher_semaine déplacé dans le if, variable date renommée en date_entree, recurrence placé à la fin de la signature de ajouter_entree (et dans sa docstring), un seul return dans le cas sans récurrence, toutes les ressources d'une entrée sur la même ligne
  - Clé recurrence présente dans toutes les entrées, à None pour une entrée unique : les 10 entrées ont les mêmes clés, dans le même ordre
  - Le 31 du mois : quand le jour n'existe pas, une entrée mensuelle tombe le dernier jour du mois (while True, try, except ValueError, on recule d'un jour). Testé : 31 janvier, 28 février, 31 mars, 30 avril 2027, et 29 février 2028
  - Essai du masque de strptime sans jour et sans année
  - afficher_journee s'appuie sur occurrences, avec une copie de l'entrée à la bonne date
  - Bonus chevauchements commencé : entrée « Appel banque » ajoutée (11 entrées), étape 1 (les entrées du jour avec une heure et une durée) et étape 2 (début et fin en datetime) faites ; reste l'étape 3, la comparaison
- Réponses aux questions de ce matin :
  - Ligne 49, except tout seul : il attrape toutes les erreurs, même une faute de frappe. Remplacé par except ValueError
  - moment ne servait plus : retiré
  - Ligne 116, du 24 novembre au 16 décembre : remplacé par les semaines de test
  - Loyer le 29, le 30 ou le 31 : le dernier jour du mois. Codé le soir
  - timedelta(30) : 30 jours. Le code a raison, le commentaire a tort (le premier argument, c'est days)
  - Dépôt cloné sans donnees/ : charger dit « Fichier introuvable », puis sauvegarder plante, car open en mode "w" crée le fichier mais pas le dossier. Correction en semaine 3
  - Masque sans jour : Python met le 1er du mois. Sans année, avec %d : Python 3.15 refuse (ValueError), alors que les versions d'avant prenaient 1900
- Compris :
  - Un except tout seul attrape aussi mes propres erreurs (une faute de frappe devient « date non valide ») : n'attraper que les erreurs attendues, except ValueError
  - d["clé"] plante si la clé manque (KeyError) ; d.get("clé") renvoie None, et d.get("clé", 0) renvoie 0
  - Le JSON n'accepte que les doubles guillemets. Dans le fichier, é est le é écrit en code par json.dump ; json.load le relit en é
  - range(n) fait n tours, i va de 0 à n-1 ; range(0) n'en fait aucun. Pour compter les mois touchés par une période : la différence + 1
  - Un texte ne se modifie pas morceau par morceau : on en fabrique un nouveau, avec une f-string ({mois:02d})
  - Les textes se comparent caractère par caractère : "2026-25-05" passe un filtre de dates
  - Avant de coder, me demander de quelles variables j'ai besoin et comment elles changent à chaque tour
  - Modifier l'entrée de l'agenda dans une fonction modifie l'agenda, donc le fichier à la sauvegarde : travailler sur une copie, avec entree.copy()
  - Des ajouter_entree laissés dans le script se rajoutent à chaque lancement
  - Réutiliser une fonction (reste) plutôt que réécrire la même boucle ; un paramètre facultatif (=None) ne casse pas les anciens appels
  - Test de non-régression : relancer les anciens tests après une modification
  - Le if du changement de date ne s'exécute qu'une fois par jour : c'est le bon endroit pour contrôler la journée
  - Environnement virtuel : un deuxième Python, propre au projet. L'activation dit au terminal lequel utiliser, deactivate ramène au Python de Windows
  - Guillemets : doubles partout, sauf entre les accolades d'une f-string entre doubles
  - L'ordre des clés d'un dictionnaire ne compte pas ; celui des paramètres, si : un appel sans noms les remplit dans l'ordre, donc un nouveau paramètre va à la fin
  - Un script peut planter à l'exécution sans erreur de syntaxe (ValueError, KeyError…)
  - print() tout seul fait un retour à la ligne ; end=" " reste sur la même ligne
  - Une boucle while True où rien ne change d'un tour à l'autre tourne à l'infini (Ctrl+C pour l'arrêter)
  - [7:10] prend aussi le tiret : int("-31") donne −31, un nombre négatif dont le signe moins faisait office de tiret
  - Deux datetime se comparent avec < et >, et on leur ajoute un timedelta : plus simple et plus sûr que de calculer les heures « à la main »
  - Avec from datetime import datetime, timedelta, on écrit timedelta(...), pas datetime.timedelta(...)
- Temps réel (à peu près) : reprise 10 min · occurrences 1 h 55 · afficher_semaine 40 min (en deux fois) · pause 45 min · reste 10 min · environnement virtuel 10 min · passerelle énergie 20 min · atelier énergie 40 min · jeu de test et publication 5 min · points en suspens et 31 du mois 50 min · facultatifs (masque, afficher_journee, chevauchements) 40 min
- Écarts par rapport au planning :
  - Atelier loyer prévu en 50 min : environ 2 h 45 avec afficher_semaine et reste. Ce qui a coûté : le passage d'année, le nombre de tours de range, le mois de départ
  - Pas de pause dans la première partie : fatigue vers 16 h 20, puis 45 min de pause
  - Données abîmées deux fois, puis réparées : les heures perdues en modifiant l'entrée de l'agenda au lieu d'une copie, puis des doublons avec des ajouter_entree laissés dans le script
  - Environnement virtuel plus rapide que prévu (10 min au lieu de 20), atelier énergie dans les temps
  - Début de séance : une dizaine de minutes de questions sur Claude (une conversation par séance, niveau d'effort)
  - Le soir : les points en suspens et le 31 du mois, prévus pour la semaine 3, faits en plus ; le bonus chevauchements commencé, arrêté à l'étape 3 par fatigue
- Questions et points en suspens :
  - chevauchement, étape 3 : comment comparer chaque paire d'entrées une seule fois, et à quelle condition deux entrées de la même personne se chevauchent-elles ? Que doit renvoyer la fonction ?
  - chevauchement, ligne 175 : à quoi servira la variable chev ?
  - Fin du script, lignes 194 et 195 : afficher_semaine est en commentaire, et chevauchement affiche des lignes de test. Que remettre en place avant le prochain commit ?
  - est_trop_chargee doit dire si la journée est trop chargée « pour une personne » : comment ne compter que l'énergie de cette personne, sachant que reste compte tout le monde ?
  - exemple_agenda.json est-il à jour (11 entrées, clés recurrence) avant le prochain push ?
  - Bonus pas encore fait : écrire le bilan du mois dans un fichier
  - Idée : une fonction qui n'ajoute une entrée qu'une seule fois, sans doublon
  - Hors planning : le dépôt cloné sans donnees/ (prévu en semaine 3)

## Mercredi 2 décembre
- Début : 18 h 00 (chevauchements commencés vers 17 h 40, avant la séance) · Fin : 20 h 05 environ
- Séance 1, parties A et B (2 × 1 h 30 prévues) : enchaînées, sans notes ni commit entre les deux, finies en 2 h environ
- Fait :
  - git pull en début de séance : déjà à jour
  - Chevauchements, étape 3 (facultatif) : chaque paire comparée une seule fois (j part de i + 1) ; condition complète, testée sur 12 cas : ordre inversé, un créneau dans l'autre, même début, même fin, créneaux identiques. Deux créneaux bout à bout ne se chevauchent pas (choix gardé : dans un agenda, on peut les coller)
  - Script remis d'aplomb : afficher_semaine de retour à la fin, appel de test de chevauchement retiré. Commit « debut de la semaine 3 »
  - exemple_agenda.json à jour : 11 entrées, avec l'Appel banque
  - Cours 6.1 et 6.1.1 : modules, __name__, sys.argv
  - Rangement : coach-de-vie, essais et le cours OpenClassrooms dans Documents\Informatique ; .venv supprimé puis recréé ; chemin mis à jour dans les instructions du projet
  - Passerelle modules, dans essais : outils.py et essai.py (__name__), sys.argv avec zéro, un et deux mots, imports croisés a.py / b.py
  - Atelier « découper en modules » : carte des appels (essais/appel.txt), puis trois fichiers : temps.py (debut, occurrences, chevauchement), ressources.py (reste, est_trop_chargee), agenda.py (fichiers, ajout, affichage, code principal sous if __name__ == "__main__"). Imports dans un seul sens : agenda → ressources → temps, et agenda → temps
  - Contrôle du découpage : avant.txt et apres.txt identiques ; python ressources.py et python temps.py n'affichent rien. Commit « modules faits »
  - Passerelle dossiers : os.path.exists, os.path.dirname, os.makedirs, exist_ok=True
  - Atelier « un clone neuf qui démarre » : sauvegarder crée le dossier de son chemin s'il manque. Commit et push, puis clone neuf : « Fichier introuvable », semaine vide, aucune erreur, donnees/agenda.json créé
- Réponses aux questions de dimanche soir :
  - Chevauchement, étape 3 : boucle des paires et condition faites ; chev est devenu la valeur renvoyée (True ou False). Restent la même personne et le détail de ce que la fonction renvoie
  - Fin du script : afficher_semaine remis, appel de test de chevauchement retiré
  - exemple_agenda.json : à jour, 11 entrées avec les clés recurrence
  - Dépôt cloné sans donnees/ : réglé, sauvegarder crée le dossier
  - Énergie par personne : prévue en séance 3. Bilan du mois et idée anti-doublon : toujours facultatifs
- Compris :
  - a < b < c veut dire a < b and b < c : on peut enchaîner les comparaisons
  - __name__ vaut "__main__" dans le fichier qu'on lance, et le nom du module dans un fichier importé. import exécute tout le fichier importé, de haut en bas : le code principal va sous if __name__ == "__main__":
  - sys.argv : la liste des mots tapés après python, nom du fichier compris, toujours des textes. Un script peut être appelé avec des paramètres
  - Sans mot après le nom du script, sys.argv[1] donne IndexError, pas None ; une liste n'a pas de get. Pour s'en protéger : mesurer d'abord avec len, ou try / except IndexError. Une condition sur None ne marche pas : l'erreur arrive à la lecture, avant la comparaison
  - Lire une case qui n'existe pas (liste[1], d["clé"]) fait une erreur ; demander poliment (d.get("clé")) renvoie None
  - PowerShell : l'apostrophe de aujourd'hui ouvre un texte jamais refermé, d'où les >> (commande pas finie) ; Ctrl+C pour sortir. D'où aujourdhui, sans apostrophe
  - Imports croisés : a.py importe b, qui importe a, qui redemande f à b ; b est à moitié lu, f n'existe pas encore : ImportError. Python ne boucle pas à l'infini, il ne relit pas un module en cours de chargement
  - « consider renaming … if it has the same name as a library you intended to import » : une supposition de Python, pas une règle. Ne pas appeler un fichier comme une bibliothèque (calendar, datetime, time, telegram)
  - Les imports se font entre fichiers, pas entre fonctions : une chaîne de fonctions sans retour peut faire un aller-retour entre deux fichiers. Mieux vaut une feuille : une boîte par fichier, des flèches entre les boîtes
  - Avec import temps, il faut écrire temps.occurrences. Un fichier n'importe un nom que si son propre code l'écrit : temps.py importe datetime, ressources.py non
  - Un module se nomme d'après ce qu'il contient : ressources = l'argent et l'énergie, pas une « ressourcerie » de fonctions
  - Le fichier qu'on lance affiche et coordonne, les modules calculent
  - os.path.exists teste un chemin, dossier ou fichier ; os.path.dirname travaille sur le texte du chemin, sans regarder le disque ; os.makedirs crée les dossiers, et exist_ok=True évite l'erreur s'ils existent déjà
  - C'est sauvegarder (open en mode "w") qui crée le fichier, mais pas le dossier ; charger, sans fichier, renvoie une liste vide
  - Un environnement virtuel ne se déplace pas : on le supprime et on le recrée
  - python agenda.py > avant.txt envoie l'affichage dans un fichier au lieu de l'écran
- Temps réel (à peu près) :
  - Partie A (18 h 00 – 19 h 04) : reprise 5 min · chevauchements et remise d'aplomb 22 min · cours 8 min · rangement 6 min · passerelle modules 21 min · exemple_agenda.json 2 min
  - Partie B (19 h 05 – 20 h 00) : atelier découper 37 min · passerelle dossiers 7 min · atelier clone neuf 11 min
- Écarts par rapport au planning :
  - Parties A et B enchaînées : pas de notes ni de commit en fin de partie A, pas de reprise en partie B
  - 2 h environ au lieu de 3 h ; cours plus court que prévu (8 min au lieu de 20)
  - Chevauchements (facultatif) faits en séance, en plus d'une vingtaine de minutes avant
  - Hors planning : rangement des dossiers, 6 min
  - Carte des appels : une flèche oubliée (reste → occurrences) ; premier plan de découpage avec un aller-retour entre deux fichiers
  - exemple_agenda.json oublié dans le premier commit
- Questions et points en suspens :
  - temps.py, ligne 57 : le print(entree) de chevauchement sert-il encore ?
  - chevauchement renvoie True ou False : comment saurais-tu quelles entrées se chevauchent ? Le planning attend « Dentiste et Appel banque » le 24
  - chevauchement promet « les entrées d'une même personne » : où vérifie-t-elle la personne ? Et sa docstring dit-elle ce qu'elle renvoie ?
  - chevauchement : trois if font tous chev = True ; un seul pourrait-il suffire ? Facultatif : quand deux créneaux ne se chevauchent-ils pas ?
  - sauvegarder : si chemin vaut juste "agenda.json", que donne os.path.dirname(chemin), et que fait alors os.makedirs ?
  - Docstring de sauvegarder : agenda est-il un dictionnaire ?
  - agenda.py et temps.py : chaque nom importé depuis datetime sert-il encore ?
  - ajouter_entree : son paramètre ressources porte le nom du module ressources ; que se passerait-il si elle voulait appeler ressources.reste ?
  - Les « Utilise json » des docstrings de sauvegarder et charger : à qui servent-ils ?
  - Séance 3 : l'énergie par personne. Facultatif : le bilan du mois, l'idée anti-doublon

## Samedi 5 décembre
- Début : 15 h 52 (mise en place), travail à partir de 16 h 06 · Fin : 19 h 05
- Séance 2 (3 h prévues, en deux parties de 1 h 30) : parties A et B séparées par une pause d'une dizaine de minutes. Notes écrites par Claude à ma demande
- Fait :
  - Pas de git pull : le dernier push venait de ce PC
  - Cours OpenClassrooms « Adoptez les API REST » : P1C2, P2C2 et P2C3
  - .venv vérifié : il est bien dans coach-de-vie (Python 3.15.2)
  - pip install requests python-dotenv, puis pip freeze : 6 paquets. requirements.txt à la racine, fait avec > (donc en UTF-16), réenregistré en UTF-8 par Claude. Commit « ajout de requirements.txt pour installation de requests et python-dotenv », avec les notes de mercredi
  - Cours Datanovia « Requêtes HTTP et API en Python avec requests », exercice compris (à confirmer)
  - Exemple api.example.com lancé : ConnectionError, l'adresse n'existe pas
  - Bot Telegram créé avec BotFather. /start envoyé à mon bot, deux fois, donc deux update_id. chat_id trouvé avec getUpdates
  - .env à la racine, avec TELEGRAM_JETON et TELEGRAM_CHAT_ID. git status ne le montre pas
  - Passerelle .env : os.getenv de USERNAME, de TELEGRAM_CHAT_ID (None) et avec « absente », puis load_dotenv : les variables de .env apparaissent, en texte (str)
  - Atelier : messagerie.py, avec envoyer(texte). load_dotenv, requests.get vers sendMessage avec params et timeout, puis data["ok"] décide. En cas d'échec, la description de Telegram s'affiche
  - raise_for_status retiré : avec un 400, il sautait à l'except avant que la description soit lue
  - Comparaison corrigée : data["ok"] is False, et non == "False"
  - Test 1 : True, message envoyé. Test 2, faux chat_id : False et la description de Telegram (à confirmer)
  - Bon chat_id remis dans .env, vérifié par un dernier test 1 : il fonctionne
  - Contrôles de fin : Ctrl+Maj+F sur le début du jeton, rien en dehors de .env ; git status montre messagerie.py et notes.md, pas .env
- Compris :
  - git pull ne sert à rien si le dernier push vient de ce PC. Le garder par réflexe quand j'alterne avec le PC du travail
  - (.venv) en début de ligne dit quel environnement est activé ; le chemin après PS dit dans quel dossier je suis. pip install va dans l'environnement activé, quel que soit le dossier ; git, python agenda.py et les fichiers créés dépendent du dossier
  - Un fichier hors du dépôt (dans Informatique) n'est pas vu par git et n'arrive jamais sur l'autre PC
  - pip freeze liste les paquets de l'environnement activé avec leur version (nom==version), sans pip lui-même
  - > crée le fichier, ou l'écrase, avec ce que la commande aurait affiché. Dans PowerShell, il écrit en UTF-16, que GitHub lit mal : un fichier à committer se crée dans VS Code
  - Deux pannes différentes. Le serveur répond avec une erreur (404, 400) : requests.get ne dit rien, le code est dans r.status_code, et r.json() donne la page d'erreur. Aucun serveur ne répond (adresse inconnue, pas de réseau) : requests.get lève ConnectionError tout seul
  - raise_for_status() lève une erreur si le code vaut 400 ou plus. except requests.RequestException as err attrape les deux pannes : il ne crée pas d'erreur, il les récupère
  - api.example.com est une adresse réservée aux exemples : personne n'y répond
  - Lenteur du premier essai : la recherche de l'adresse dans l'annuaire d'internet (DNS). Windows garde la réponse quelques minutes. Le timeout ne compte que l'attente d'un serveur muet, et il a sa propre exception
  - /start se dit à son propre bot. Chaque message reçu par le bot est une update, avec son numéro (update_id) ; le chat_id est celui de la conversation
  - git status ne montre que les fichiers nouveaux ou modifiés que git surveille : .env, ignoré, n'y apparaît pas. git status --ignored le montre
  - Variables d'environnement : une liste que Windows donne au programme (USERNAME = mon nom de session). os.getenv lit cette liste, pas le fichier .env
  - load_dotenv() lit .env et ajoute ses lignes à l'environnement du programme, le temps qu'il tourne. Elle renvoie True si elle a chargé quelque chose, et ne remplace pas une variable qui existe déjà. En python -i, elle cherche .env à partir du dossier où je l'ai lancé
  - Les variables d'environnement sont toujours du texte, comme les mots de sys.argv
  - python -i n'affiche rien quand la valeur vaut None. os.getenv("NOM", "absente") renvoie "absente" si la variable n'existe pas
  - load_dotenv sans parenthèses, c'est la fonction ; load_dotenv(), c'est ce qu'elle renvoie. Un appel dans un if est un vrai appel
  - params={...} : requests fabrique la partie de l'adresse après le ?
  - Un return dans le try fait sortir de la fonction : le else du try n'est jamais atteint
  - Telegram répond toujours avec ok (True ou False), et avec description quand c'est False : c'est data["ok"] qu'il faut vérifier, pas raise_for_status
  - Le false du JSON devient le booléen False en Python, pas le texte "False" : False == "False" vaut False
  - Après une modification de messagerie.py ou de .env : exit() et relancer python -i. Un module importé n'est pas relu, et load_dotenv ne remplace pas une variable déjà chargée
  - Les messages d'erreur de requests contiennent l'adresse complète, jeton compris : le masquer avant de partager une erreur
- Temps réel (à peu près) :
  - Mise en place (15 h 52 – 16 h 06) : 14 min
  - Partie A (16 h 06 – 17 h 29) : reprise 5 min · cours API OpenClassrooms 30 min · installation, pip freeze et requirements.txt 10 min · cours Datanovia 40 min
  - Pause (17 h 29 – 17 h 40 environ)
  - Partie B (17 h 40 environ – 19 h 05) : reprise, bot Telegram et .env 20 min · passerelle .env 16 min, traduction de la doc comprise · atelier premier message 47 min
- Écarts par rapport au planning :
  - 14 min de mise en place avant de commencer
  - requirements.txt fait avec >, malgré le planning : réparé. Commit groupé avec les notes de mercredi
  - Partie A finie à 17 h 29, 6 min avant l'heure prévue, sans commit (rien à committer) ni notes
  - Cours Datanovia : 40 min au lieu de 35
  - Passerelle HTTP : non faite (à confirmer)
  - Page python-dotenv en anglais trop difficile : traduite en français par Claude
  - Atelier premier message : 47 min au lieu de 25 (raise_for_status, puis "False" en texte). Une dizaine de minutes perdues sur des numéros de ligne périmés de Claude
  - Fin de l'atelier à 19 h 05, comme prévu ; contrôles de fin et commit faits ensuite, vers 19 h 25
- Questions et points en suspens :
  - Avant la séance 3 : messagerie.py et ces notes sont-ils bien sur GitHub (push) ?
  - messagerie.py, ligne 8 : id est déjà le nom d'une fonction de Python. Que risques-tu à l'écraser, et quel nom dirait mieux ce que contient la variable ?
  - messagerie.py, lignes 17 et 18 : err n'est jamais utilisé, et le f-string de la ligne 18 n'a pas d'accolades. Que voudrais-tu afficher en cas de panne réseau, sachant que err contient l'adresse avec le jeton ?
  - messagerie.py, ligne 13 : que se passerait-il si la réponse de Telegram n'avait pas de clé description ?
  - messagerie.py, ligne 6 : si .env existe mais que la ligne TELEGRAM_JETON manque, que vaut jeton, et que répondra Telegram ?
  - messagerie.py, ligne 6 : load_dotenv() renvoie déjà True ou False. Le « is True » est-il nécessaire ? (facultatif)
  - pip freeze : d'où viennent certifi, charset-normalizer, idna et urllib3, que je n'ai pas demandés ?
  - Avec une faute dans le jeton ou dans « sendMessage », Telegram renvoie-t-il encore la clé ok ? (à tester dans le navigateur)
  - Toujours ouvertes depuis mercredi : les questions du 2 décembre (chevauchement, sauvegarder avec "agenda.json", docstrings, imports de datetime, paramètre ressources de ajouter_entree)

## Dimanche 6 décembre
**L'essentiel** (à relire en premier)
- Objectif de la semaine atteint : `python agenda.py aujourdhui` envoie l'agenda du jour sur mon téléphone, et les trois pannes (réseau, jeton refusé, .env absent) donnent un message clair au lieu de planter
- Énergie par personne : reste a un paramètre facultatif a_qui (None = tout le monde). L'argent est commun et se reporte d'un jour à l'autre ; l'énergie est personnelle et repart à 10 chaque matin
- Pièges du jour : sys.argv compte le nom du fichier ; status_code est un nombre (401, pas "401") ; une variable ne doit pas porter le nom d'un outil de Python (date, id)
- À reprendre en semaine 4 : les trois questions « à reprendre » en bas de ces notes

- Début : 10 h 35 · Fin : 14 h 55 environ (à confirmer)
- Séance 3 (4 h prévues, en deux parties de 2 h) : partie A de 10 h 35 à 12 h 24, sans pause ; repas de 12 h 24 à 13 h 26 ; partie B à partir de 13 h 26. Notes écrites par Claude à ma demande
- Fait :
  - Reprise : notes de samedi relues
  - Passerelle textes et dates : \n, "\n".join(...), texte +=, len, date.today(), str(date.today()), strftime
  - Jeu de test : randonnée d'Alex ajoutée avec ajouter_entree (ligne donnée par Claude à ma demande), 12 entrées
  - Affichage décalé dans python -i : parade proposée, la variable PYTHON_BASIC_REPL (essayée ? à confirmer)
  - Atelier énergie par personne : reste ne garde que les entrées de a_qui quand une personne est donnée ; est_trop_chargee transmet la personne ; afficher_semaine vérifie chaque personne une seule fois par jour, avec une liste vidée à chaque nouveau jour et not in. Le 24 n'est plus signalé, le 26 l'est pour moi, reste donne toujours 1 626 € au 30 novembre. Commit « énergie par personne »
  - Atelier message du jour : message_du_jour(agenda, jour) renvoie le texte (date, entrées triées avec pour qui, reste à vivre en €, mon énergie sur 10, « journée trop chargée », « Rien de prévu ») ; afficher_journee se contente de l'afficher. Les cinq jours du tableau sont conformes. Commit « fin séance 3 partie 1 »
  - Atelier commande aujourdhui : sys.argv, date du jour avec str(date.today()), envoi avec messagerie.envoyer, message dans le terminal, ligne d'aide pour un autre mot. Message reçu sur mon téléphone
  - Facultatif fait : python agenda.py jour AAAA-MM-JJ, avec le contrôle de la taille d'abord, puis strptime dans un try / except / else
  - Passerelle erreurs réseau : wifi pas coupé, simulé avec une adresse inexistante (api.example.com) : ConnectionError, avec NameResolutionError dans le texte. Jeton abîmé dans python -i : 401, ok à False, « Unauthorized »
  - Atelier envoyer sans planter : id renommé identifiant ; messages en français selon la panne (400 : vérifier le chat ID ; 401 : jeton refusé ; réseau : vérifier la connexion ; .env absent). Trois tests : .env renommé, jeton changé, wifi coupé. Commit « envoyer sans planter »
  - Jeu de test : semaine, messages du jour, envoyer("Bonjour depuis Python") reçu, non-régression de la semaine 2 (1 626, 2 354 et 1 704 € ; 2027-02-31 refusée), python ressources.py muet. Une partie lancée par Claude
  - Publication : README.md réécrit par Claude d'après mon plan (installation, .env avec de fausses valeurs, commandes, jeu de test) ; exemple_agenda.json à jour avec Copy-Item (12 entrées)
- Réponses aux questions de samedi :
  - Push de samedi : fait, le 5 décembre à 19 h 30
  - id : renommé identifiant. Le piège s'est vu pour de vrai : renommé en i, la ligne suivante utilisait encore id, la fonction de Python, et Telegram a répondu « chat not found »
  - err : n'est plus affiché. Le message de panne réseau est en français et ne contient pas le jeton
  - pip freeze : certifi, charset-normalizer, idna et urllib3 sont les dépendances de requests, installées avec lui
  - Jeton faux : Telegram renvoie bien la clé ok (False), avec le code 401 et « Unauthorized »
  - Toujours ouvertes : le jeton à None si la ligne TELEGRAM_JETON manque, la clé description, le « is True » ; les questions du 2 décembre
- Compris :
  - "\n".join(liste) met \n entre les textes, pas après le dernier. Un \n compte pour un caractère dans len
  - python -i montre une valeur comme on l'écrit dans le code (guillemets, \n en toutes lettres) ; print l'affiche pour un humain
  - date.today() donne un objet date ; str(date.today()) donne "AAAA-MM-JJ", le format de mon agenda ; strftime fait l'inverse de strptime. %d, %m, %Y sont des codes de format ; .day, .month, .year sont des attributs
  - Un paramètre facultatif à None veut dire « pas de filtre », comme date_depart
  - pour_qui est une clé de l'entrée, pas de la ressource
  - L'astuce de la variable jour marche parce que la liste est triée par date : les entrées d'un même jour se suivent. Celles d'une même personne, non : il faut une liste des personnes déjà vérifiées
  - in teste si une valeur est dans une liste ; not in, l'inverse. « x in liste is False » s'enchaîne comme a < b < c et n'est jamais vrai
  - [10:] garde l'espace qui sert à reconstruire « date heure » ; [11:] est plus propre pour l'affichage
  - Une fonction qui renvoie (return) peut servir à afficher, à envoyer ou à tester ; une fonction qui affiche (print) renvoie None
  - sys.argv contient le nom du fichier : len vaut 1 sans mot, 2 avec un mot ; « python agenda.py jour 2026-11-24 » donne les indices 0, 1 et 2. Un print(sys.argv) provisoire montre la liste
  - return n'existe que dans une fonction : ailleurs, SyntaxError, et tout le fichier est refusé. Le else d'un try s'exécute quand aucune erreur n'a été levée
  - strptime accepte 2026-1-5 ; or mon agenda compare des dates écrites en texte. La taille 10 sert à refuser ces dates
  - Pas de réseau : requests lève une ConnectionError (la NameResolutionError de urllib3 est emballée dedans) ; except requests.RequestException attrape toutes les pannes réseau. Jeton refusé : Telegram répond, sans erreur Python : 401, ok à False
  - raise_for_status() transforme un 400 ou un 401 en erreur Python ; status_code est juste un nombre qu'on lit
  - Quand requests.get lève une erreur, r n'existe pas : l'erreur est dans err. Le texte de err contient l'adresse, donc le jeton : afficher mon propre message
  - load_dotenv cherche .env dans le dossier du script, puis dans les dossiers parents, jamais dans un dossier voisin
  - python -i : pour une ligne à la fois ; pour un essai de plusieurs lignes, un petit fichier
  - Pour tester : ce que je tape, ce que j'attends, ce que j'obtiens. python -i agenda.py pour appeler une fonction après le script
  - pip install -r requirements.txt installe la liste du fichier ; Copy-Item copie un fichier sans le piège UTF-16 du >
- Temps réel (à peu près) :
  - Partie A (10 h 35 – 12 h 24) : reprise 10 min · passerelle 10 min · énergie par personne 55 min, avec la randonnée et le bug du terminal · message du jour 30 min · finitions et commit 5 min
  - Repas (12 h 24 – 13 h 26)
  - Partie B (13 h 26 – 14 h 55 environ) : reprise 3 min · commande aujourdhui 12 min · facultatif jour 17 min · passerelle erreurs réseau 12 min · envoyer sans planter 13 min · jeu de test 5 min · publication 5 min · notes et bilan (à compléter)
- Écarts par rapport au planning :
  - Pas de pause en partie A : remplacée par le repas entre les deux parties
  - Énergie par personne : 55 min au lieu de 25 (comprendre argent commun et énergie personnelle, puis la liste des personnes dans afficher_semaine)
  - Plus rapide que prévu : message du jour 30 min au lieu de 45, commande aujourdhui 12 au lieu de 20, envoyer sans planter 13 au lieu de 25
  - Facultatif jour fait en séance
  - Passerelle : wifi pas coupé, simulé avec une adresse inexistante ; coupé pour le test de l'atelier
  - Faits par Claude à ma demande : la ligne ajouter_entree, le README, une partie du jeu de test
  - Fin vers 14 h 55 au lieu de 15 h 26 (à confirmer)
- Questions et points en suspens :
  - À reprendre en semaine 4 :
    - messagerie.py, ligne 7 : si .env existe mais que la ligne TELEGRAM_JETON manque, jeton vaut None. Que répond Telegram, ni 400 ni 401, et quel message vois-tu ?
    - agenda.py, ligne 145 : si charger renvoie None (fichier abîmé), que se passe-t-il avec aujourdhui ou jour ?
    - sauvegarder : si chemin vaut juste "agenda.json", que donne os.path.dirname(chemin), et que fait os.makedirs avec ce résultat ? (depuis le 2 décembre)
  - Ménage, facultatif :
    - agenda.py, ligne 135 : message_du_jour recalcule le seuil (< 0) au lieu d'appeler est_trop_chargee. Si le seuil change un jour, combien d'endroits modifier ?
    - message_du_jour n'a pas de docstring ; celles de reste et est_trop_chargee ne parlent pas de a_qui
    - agenda.py, lignes 154 et 170 : l'envoi est écrit deux fois, et la ligne d'aide trois fois (159, 177, 179). Une fonction ? L'aide pourrait aussi citer jour
    - agenda.py, lignes 167 et 175 : « rien n'a été ajouté » vient du copier-coller
    - agenda.py, ligne 128 : les entrées sans heure, comme le Loyer, commencent par un espace dans le message. Pourquoi ? Et la ligne 103 d'afficher_semaine pourrait-elle prendre [11:] ?
    - agenda.py, ligne 86 : la variable personne contient une liste. Quel nom le dirait ?
    - agenda.py, ligne 4 : timedelta sert-il encore ?
    - agenda.py, ligne 130, et messagerie.py, ligne 22 : des f-strings sans accolades. Le f sert-il ?
    - ressources.py, lignes 17 à 22 : les deux branches répètent la même addition. Une seule condition pourrait-elle suffire ?
    - ressources.py, ligne 26 : sans personne, est_trop_chargee compte l'énergie de tout le monde. A-t-elle encore un sens ?
    - messagerie.py, lignes 14 et 16 : deux if pour des cas qui s'excluent. Un elif ?
    - messagerie.py, ligne 13 : la description anglaise s'affiche encore avant ton message en français. Est-elle utile ?
    - messagerie.py, ligne 6 : le « is True » est-il nécessaire ? Et ligne 13 : que se passerait-il sans clé description ?
    - Du 2 décembre : chevauchement (étape 3, bonus), les docstrings de sauvegarder (« dictionnaire », « Utilise json »), le paramètre ressources d'ajouter_entree qui porte le nom du module

## Bilan de la semaine 3 · Quête 3 « Parler aux API »
**Objectif atteint** : le 6 décembre vers 13 h 40, `python agenda.py aujourdhui` a envoyé l'agenda du jour sur mon téléphone.

**Les cinq cases de la quête**
- ✅ Le code est rangé en modules, sans import circulaire, et python agenda.py affiche la même semaine qu'avant (mercredi)
- ✅ Un clone neuf du dépôt démarre sans planter (mercredi)
- ✅ python agenda.py aujourdhui envoie l'agenda du jour, le reste à vivre et mon énergie prévue (dimanche)
- ✅ Sans réseau, avec un jeton faux ou sans .env, un message clair au lieu d'un plantage (dimanche)
- ✅ Le jeton n'apparaît ni dans le code ni sur GitHub, et le README explique l'installation et le .env : README fait ; restent le push et git grep

Quand la dernière case est cochée, la quête 3 est validée : ma barre XP passe à 300.

**Ce que je sais faire maintenant**
- Ranger un programme en modules : un fichier qui lance et affiche, des modules qui calculent
- Lire les mots de la ligne de commande avec sys.argv
- Appeler une API avec requests et lire sa réponse JSON
- Garder un secret hors du code, dans .env, et hors de GitHub
- Distinguer deux pannes : le serveur ne répond pas (une exception) ou il répond non (ok à False, 401, 400)
- Construire un texte et le renvoyer, pour l'afficher ou l'envoyer

**Mon rythme**

| Séance | Prévu | Réel |
|---|---|---|
| Mercredi 2 décembre | 3 h | 2 h environ, parties A et B enchaînées |
| Samedi 5 décembre | 3 h | 3 h, plus 20 min de contrôles et de commit |
| Dimanche 6 décembre | 4 h | 3 h 20 environ, plus 1 h de repas entre les parties |
| **Semaine** | **10 h** | **8 h 30 environ** |

- Ce qui prend du temps : une logique nouvelle (l'énergie par personne, 55 min au lieu de 25 ; le premier message Telegram, 47 min au lieu de 25)
- Ce qui va vite : assembler des fonctions qui marchent déjà (message du jour, commande aujourdhui, pannes : toujours plus vite que prévu)
- Mes pièges récurrents, à surveiller pour le boss : les indices (sys.argv compte le nom du fichier, deux fois cette semaine) ; texte contre valeur ("False", "401") ; un nom qui en écrase un autre (date, id)

**Pour la semaine 4**
- Les trois questions « à reprendre » des notes de dimanche
- Au programme : Gemini Flash-Lite, qui transforme « dentiste jeudi 15 h » en entrée d'agenda, puis le boss 1 le 13 décembre : sans IA et en 45 minutes, un script qui appelle une API, lit le JSON, écrit un CSV et gère une erreur réseau

## Lundi 7 décembre
**L'essentiel** (à relire en premier)
- Les trois points en suspens de la semaine 3 sont réglés : jeton ou identifiant absent de .env, agenda abîmé, sauvegarder avec un chemin sans dossier
- L'agenda du jour part tout seul chaque matin : tâche « Agenda du matin » du Planificateur de tâches (Python de .venv, « Commencer dans » = le dossier coach-de-vie)
- Premier appel à Gemini depuis Python : 200, texte du modèle trouvé en descendant clé par clé dans la réponse, et une réponse en JSON imposé devient un dictionnaire avec json.loads
- Pièges du jour : "False" entre guillemets est un texte, False est un booléen ; un texte vide '' n'est pas None ; une liste se lit avec des indices (TypeError si on lui donne une clé) ; ne pas appeler une variable json
- À reprendre en séance 2 : les questions « Pour la séance 2 » en bas de ces notes

- Début : 10 h 04 · Fin : 12 h 25
- Séance 1 (3 h prévues, en deux parties de 1 h 30) : partie A de 10 h 04 à 11 h 08 ; partie B enchaînée de 11 h 07 à 12 h 16, sans pause ; commit et notes ensuite. Notes écrites par Claude à ma demande
- Fait :
  - Reprise : pas de git pull (même PC qu'hier) ; « L'essentiel » et « Compris » relus ; dernière case de la quête 3 cochée
  - Point 1, messagerie.py : sans la ligne TELEGRAM_JETON, jeton vaut None, la f-string écrit « None » dans l'adresse (botNone), et Telegram répond 404 « Not Found », ni 400 ni 401. Correction : un test is None juste après chaque os.getenv, pour le jeton et pour l'identifiant, avec un message qui dit ce qui manque dans .env et return False, avant tout appel à Telegram. Message ajouté pour le 404 : « Jeton API erroné »
  - Point 2, agenda.py : le test agenda is not None entoure maintenant toutes les commandes, y compris celle de la séance 2 ; sinon « Rien n'est fait, rien n'est envoyé ». Test avec le dernier ] effacé : « Fichier abîmé » puis mon message, et le fichier n'est pas réécrit. Jeu de test remis avec Copy-Item
  - Point 3, sauvegarder : os.path.dirname("agenda.json") donne '' et os.makedirs('') lève FileNotFoundError. Correction : makedirs seulement si le dossier n'est pas vide, et l'écriture dans tous les cas (premier essai : open dans le else, donc rien n'était écrit quand il y avait un dossier). Testé avec essai.json et dossier_essai/essai.json, puis supprimés
  - Tâche planifiée « Agenda du matin » : tous les jours, programme = le Python de .venv, arguments = agenda.py aujourdhui, « Commencer dans » = le dossier coach-de-vie, exécution dès que possible si l'heure est manquée. Test avec « Exécuter » : message reçu sur mon téléphone, et « L'opération a réussi. (0x0) »
  - Commit « premiere seance partie A semaine 4 » à 11 h 08
  - Cours « parler à un modèle » : la page de Google s'affiche en anglais chez moi, résumé en français par Claude dans la conversation
  - Clé Gemini créée dans AI Studio : elle commence par AQ. (nouveau format de Google ; les clés AIza sont refusées depuis septembre). Clé dans .env (GEMINI_API_KEY), essai_gemini.py dans .gitignore
  - Passerelle premier appel : 200 ; clés status, steps et usage, parmi d'autres ; steps est une liste de 2 étapes : thought (la réflexion, avec une signature chiffrée), puis model_output (la réponse) ; texte du modèle trouvé niveau par niveau ; usage : 7 jetons d'entrée (prédit : un peu plus de 6), 10 de sortie, 17 au total ; deux lancements, deux réponses différentes ; clé abîmée : 401, « API key not valid », et r.json() est alors une liste
  - Passerelle réponse en JSON : response_format dans le corps (type, mime_type, schema avec properties et required) ; le texte reçu est un str écrit au format JSON, json.loads en fait un dictionnaire. « jeudi » s'est retrouvé dans heure, et avec « dentiste jeudi », sans heure, heure vaut juste « jeudi »
- Réponses aux questions du 6 décembre :
  - Jeton à None si la ligne TELEGRAM_JETON manque : Telegram répond 404 (Not Found). Réglé, point 1
  - Agenda abîmé avec aujourdhui ou jour : ça plantait dans message_du_jour (la boucle sur None). Réglé, point 2
  - sauvegarder avec "agenda.json" : dirname donne '' et makedirs plante. Réglé, point 3
  - PYTHON_BASIC_REPL : essayée, ça marche, et c'est permanent
- Compris :
  - os.getenv renvoie None quand la variable n'existe pas ; une f-string transforme None en texte « None »
  - 404 : le serveur répond, mais la page demandée n'existe pas (un jeton qui n'a même pas la forme d'un jeton) ; 401 : le jeton a la bonne forme mais il est refusé ; ConnectionError : on n'atteint même pas le serveur
  - Mieux vaut prévoir une erreur avant qu'elle arrive (tester le jeton ou le dossier avant l'appel) que l'attraper après
  - os.path.dirname donne la partie dossier d'un chemin, sans le / final, et '' quand il n'y a pas de dossier ; os.makedirs crée le dossier, exist_ok=True évite l'erreur s'il existe déjà. Sous Windows, un chemin peut aussi s'écrire avec \
  - [] est une liste vide (des crochets) ; { } est un dictionnaire (des accolades). L'agenda est une liste d'entrées
  - python -i garde l'ancienne version du code tant qu'on ne le relance pas
  - Le chemin donnees/agenda.json est lu depuis le dossier courant. Sans « Commencer dans », charger ne trouve pas le fichier, renvoie [] et le message part quand même, avec « Rien de prévu » : un message faux, sans aucune erreur
  - Sous Linux, l'équivalent du Planificateur s'appelle cron : mêmes pièges (chemin complet de Python, dossier de départ), plus l'heure du serveur et le .env à copier à la main
  - Un LLM reçoit un texte et produit la suite la plus probable. Il compte en jetons : environ 4 caractères par jeton, et le prix dépend des jetons d'entrée et de sortie
  - POST envoie des données dans le corps de la requête (json=), GET demande seulement ; la clé part dans un en-tête (headers= reçoit un dictionnaire)
  - .keys() donne seulement les noms des clés ; on lit une valeur avec ["clé"]. Pour descendre dans une réponse : ["clé"] pour un dictionnaire, [indice] pour une liste. Faire un dessin aide, et python -i permet d'explorer sans rappeler l'API
  - Codes : 200, tout va bien ; à partir de 400, la demande pose problème ; à partir de 500, c'est le serveur
  - La forme de la réponse change en cas d'erreur (une liste au lieu d'un dictionnaire) : vérifier status_code avant de lire le contenu, et try / except pour les pannes réseau
  - Gemini ne répond pas deux fois pareil : tester ce qui doit rester stable (l'heure extraite) sur plusieurs essais, c'est le rôle du radar
  - Un champ absent de required est facultatif, comme un paramètre = None. Le schéma impose la forme, pas le sens
  - Ce qui arrive de l'extérieur (fichier, Internet) reste du texte tant qu'on ne l'interprète pas : json.load pour un fichier, r.json() pour une réponse, json.loads pour un texte
- Temps réel (à peu près) :
  - Partie A (10 h 04 – 11 h 08) : reprise 3 min · trois points 49 min (jeton 23, agenda abîmé 11, sauvegarder 15) · tâche planifiée 10 min · commit 2 min
  - Partie B (11 h 07 – 12 h 16, enchaînée sans pause) : cours 11 min · clé Gemini 4 min · premier appel 36 min · réponse en JSON 18 min · commit et notes ensuite
- Écarts par rapport au planning :
  - Trois points : 49 min au lieu de 30 ; tâche planifiée : 10 min au lieu de 25. La marge de la partie A a absorbé le retard
  - Pas de pause ni de reprise entre les parties A et B ; notes de la partie A reportées à la fin
  - Cours : 11 min au lieu de 25, avec le résumé en français de Claude au lieu de la page de Google
  - Clé Gemini : 4 min au lieu de 10 ; format AQ. au lieu de AIza (le planning n'était pas à jour)
  - Premier appel : 36 min au lieu de 20 (headers=, puis les niveaux imbriqués de la réponse)
  - Exemples du cours montrés par Claude à ma demande : la commande curl de Google, puis l'exemple de la recette, raccourci
  - Fin à 12 h 25 au lieu de 13 h 05 : 2 h 21 au lieu de 3 h, sans pause
  - Séance facultative prévue ce soir : valider mes acquis et nettoyer le code
- Questions et points en suspens :
  - Pour la séance 2 :
    - essai_gemini.py, ligne 25 : hea est un dictionnaire, il ne vaut jamais None. Que faudrait-il tester pour repérer une clé absente ?
    - essai_gemini.py, ligne 30 : si Gemini répond 401, ou si le réseau tombe, que se passe-t-il ? Où placer le test de status_code et le try / except dans saisie.py ?
    - essai_gemini.py, ligne 30 : le texte est-il toujours à l'indice 1 de steps ? Et si Gemini répondait un jour sans étape de réflexion ?
    - La consigne : comment imposer le format de l'heure, et que faire écrire quand l'heure manque ?
  - Nouveaux, facultatifs :
    - messagerie.py, lignes 8 et 12 : avec une ligne vide (TELEGRAM_JETON=), que vaut jeton ? None ou autre chose ? Quel message vois-tu ?
    - messagerie.py, ligne 33 : si .env existe mais que toutes ses lignes sont commentées, le message est-il juste ?
    - agenda.py, ligne 148 : si l'agenda est introuvable, que reçoit mon téléphone le matin ? Est-ce ce que je veux ?
    - agenda.py, ligne 12 : dirname porte le nom d'une fonction de os.path. Pourquoi est-ce sans danger ici, contrairement à date et id ?
    - agenda.py, ligne 10 : la docstring de sauvegarder parle d'un « dictionnaire ». Qu'est-ce que l'agenda, en vrai ?
  - Ménage, facultatif (liste du 6 décembre, numéros de ligne mis à jour le 7) :
    - agenda.py, ligne 138 : message_du_jour recalcule le seuil au lieu d'appeler est_trop_chargee. Si le seuil change, combien d'endroits modifier ?
    - ressources.py : les docstrings de reste et est_trop_chargee ne parlent pas de a_qui
    - agenda.py, lignes 158 et 174 : l'envoi est écrit deux fois, et la ligne d'aide trois fois (163, 181, 183). Une fonction ? L'aide pourrait aussi citer jour
    - agenda.py, lignes 171 et 179 : « rien n'a été ajouté », alors que jour n'ajoute rien
    - agenda.py, ligne 131 : pourquoi les entrées sans heure, comme le Loyer, commencent-elles par un espace ? La ligne 106 pourrait-elle prendre [11:] ?
    - agenda.py, ligne 89 : personne contient une liste. Quel nom le dirait ?
    - agenda.py, ligne 4 : timedelta sert-il encore ?
    - agenda.py, ligne 133, et messagerie.py, ligne 30 : des f-strings sans accolades. Le f sert-il ?
    - ressources.py, lignes 17 à 22 : les deux branches répètent la même addition. Une seule condition suffirait-elle ?
    - ressources.py, ligne 26 : sans personne, est_trop_chargee compte l'énergie de tout le monde. A-t-elle encore un sens ?
    - messagerie.py, lignes 20, 22 et 24 : trois if pour des cas qui s'excluent. Un elif ?
    - messagerie.py, ligne 19 : la description anglaise est-elle encore utile avant mon message en français ? Et que se passerait-il sans clé description ?
    - messagerie.py, lignes 6 et 18 : les « is True » et « is False » sont-ils nécessaires ?
    - Du 2 décembre : chevauchement (étape 3, bonus), « Utilise json » dans les docstrings, et le paramètre ressources d'ajouter_entree (ligne 41), qui porte le nom du module

## Samedi 12 décembre
**L'essentiel** (à relire en premier)
- saisie.py est né : analyser(phrase, jour) envoie une consigne et un schéma à Gemini, et renvoie les neuf champs, ou None en cas de panne ; vers_entree(champs) en fait une entrée d'agenda
- python agenda.py ajouter "…" ajoute l'entrée, la sauvegarde et l'affiche ; si Gemini ne répond pas, saisie à la main en quatre questions
- Chaque appel affiche son coût au tarif payant : environ 0,0003 $ par phrase, 0 € pour moi au niveau gratuit
- Pièges du jour : weekday() commence à 0 (lundi) ; une clé n'existe qu'une fois dans un dictionnaire ; ne pas appeler une variable type ; un texte vide '' n'est pas None ; input renvoie toujours un str ; "aucune" n'est pas None
- À reprendre : les questions « Pour plus tard » en bas de ces notes

- Début : 15 h 50 · Fin : 19 h 10 environ, notes et commit compris
- Séance 2 (3 h prévues, en deux parties de 1 h 30), commencée à 15 h 50 au lieu de 13 h 19 à cause d'un contretemps : partie A de 15 h 50 à 17 h 49 ; partie B enchaînée de 17 h 52 à 19 h 02, sans pause ; notes écrites par Claude à ma demande
- Fait :
  - Reprise : les deux commits du 7 n'étaient pas sur GitHub, git push fait. Pas de séance bonus jeudi (pas travaillé ce jour-là)
  - Cours « écrire une consigne » : les quatre points (instructions claires, contexte, exemples, format de sortie), résumés par Claude dans la conversation
  - saisie.py : NOM_MODELE et ADRESSE_GEMINI en haut du module ; tout le reste dans analyser(phrase, jour), pour qu'un import saisie n'appelle pas Gemini
  - Schéma : les neuf champs, tous dans required ; integer pour duree_min et montant ; enum pour type, energie et recurrence (pas pour pour_qui : un prénom ne se liste pas d'avance) ; des descriptions pour les formats (AAAA-MM-JJ, HH:MM, 0 plutôt qu'inventer)
  - Test sans date dans la consigne : jour inventé (2023-11-16), durée de 30 min inventée, énergie qui change d'un appel à l'autre
  - nom_du_jour(jour) : strptime, puis une liste de sept noms, avec weekday() comme indice
  - Consigne en f-string sur plusieurs lignes : la tâche, la date de référence avec son nom, la phrase, puis les règles (type, jour, pour qui, énergie, valeurs par défaut). Les trois phrases du tableau : 3 sur 3
  - Pannes dans analyser, chacune avec un message et return None : pas de .env, pas de clé, 401 (clé refusée), 404 (adresse ou nom du modèle), 429 (quota du jour), autre code (message avec le code), réseau coupé (try / except requests.RequestException), aucune étape model_output
  - Le texte de la réponse : une boucle cherche l'étape dont le type vaut model_output, au lieu de compter sur l'indice 1 de steps
  - vers_entree(champs) : debut (le jour seul, ou le jour et l'heure), 0 et « aucune » deviennent None, ressources (argent négatif sauf pour un revenu, puis énergie grâce au dictionnaire faible −2, moyenne −4, forte −6). Testé par Claude sur 5 phrases du radar : 5 sur 5
  - Commit « semaine 4 seance 2 partie A » à 17 h 49, poussé sur GitHub
  - Commande ajouter dans agenda.py (branche len(sys.argv) == 3) : analyser à la date du jour, vers_entree, ajouter_entree, sauvegarder, puis affichage de l'entrée. ajouter_entree renvoie maintenant True ou False. Test du coiffeur : 2027-03-20 10:00, moi, argent −25, énergie −2, sauvegardé. Jeu de test remis
  - Ligne d'aide : une seule variable, COMMANDES_DISPONIBLES, utilisée aux trois endroits, qui cite aussi jour et ajouter (guillemets échappés avec \")
  - Passerelle input : input renvoie un str ; int("80 €") lève une ValueError ; avec Entrée seule, on obtient '' (longueur 0), pas None
  - Repli : si analyser renvoie None, « Pas de réponse de Gemini : saisie à la main », quatre questions (titre, type, début, pour qui), puis ajouter_entree, sauvegarde et affichage. Testé par moi avec la clé en commentaire et une clé fausse ; réseau coupé et agenda abîmé testés par Claude sur une copie de mon code
  - Coût d'un appel, après chaque réponse 200 : jetons d'entrée × 0,30 $, plus jetons de sortie et de réflexion × 2,50 $, par million. Environ 0,30 $ pour 1 000 phrases
- Réponses aux questions du 7 décembre :
  - hea ne vaut jamais None : il faut tester os.getenv("GEMINI_API_KEY") avant de construire l'en-tête. Réglé
  - 401 ou réseau coupé : tester status_code avant r.json(), puisque le corps d'une erreur n'a pas la même forme, et un try / except autour de requests.post. Réglé
  - Le texte n'est pas forcément à l'indice 1 de steps : une boucle cherche l'étape model_output, où qu'elle soit. Réglé
  - Format de l'heure : la description du schéma (HH:MM sur 24 h, ou « aucune ») et les valeurs par défaut écrites dans la consigne. Réglé
- Compris :
  - Un modèle n'a ni horloge ni calendrier : la date du jour fait partie du contexte à lui donner. Sans elle, il prend une date qui ressemble à celles de ses textes d'entraînement
  - Les champs qui demandent un calcul (jour) ou un jugement (énergie) ratent plus souvent que ceux qu'on lit dans la phrase. Un succès ne prouve pas grand-chose : c'est le rôle du radar
  - import exécute tout le module : le code qui appelle Gemini doit être dans une fonction
  - required veut dire « Gemini doit toujours écrire ce champ », pas « obligatoire pour ajouter_entree ». Les valeurs par défaut sont décidées à un seul endroit, la consigne. Un enum ne permet que les valeurs que mon code sait traiter ; une description guide le modèle
  - Une clé n'existe qu'une fois dans un dictionnaire : la seconde écrase la première
  - weekday() donne 0 pour lundi et 6 pour dimanche : en Python, on compte presque toujours à partir de 0. Une liste ou un dictionnaire évite une cascade de if
  - Une fonction renvoie toujours quelque chose : sans return, c'est None. Écrire return None quand même, pour la clarté. Une paire True / False dit si une action a réussi
  - Seul 200 veut dire « réponse réussie ». Un réseau coupé ne donne aucun code : c'est l'except qui s'en charge. Un except sans nom d'erreur attrape tout, même les fautes de frappe, et les cache
  - python -i n'affiche rien quand une fonction renvoie None : print(...) pour le voir
  - Dans une chaîne, \" est un guillemet qui ne ferme pas la chaîne (on dit « échapper ») ; autre solution, entourer le texte de guillemets simples
  - print termine par un retour à la ligne ; end=" " le remplace par une espace ; un print() vide termine la ligne
  - git status ne montre que ce qui a changé ; git ls-files liste tous les fichiers suivis par git
  - Les input vont dans le fichier qu'on lance : radar.py utilisera saisie.py sans personne devant l'écran
  - Pour la récurrence, il faut None, pas « aucune » : occurrences teste is None, et une récurrence « aucune » ferait disparaître l'entrée de l'agenda
- Temps réel (à peu près) :
  - Partie A (15 h 50 – 17 h 49) : reprise 1 min · cours 6 min · saisie.py, consigne et schéma 1 h 25 (fonction 8, schéma 22, nom du jour 12, consigne 12, pannes 30) · champs à l'entrée 26 min · commit 3 min
  - Partie B (17 h 52 – 19 h 02, enchaînée sans pause) : commande ajouter 30 min (avec la ligne d'aide) · passerelle input 4 min · repli 24 min (avec les tests) · coût 11 min · notes et commit ensuite
- Écarts par rapport au planning :
  - Début à 15 h 50 au lieu de 13 h 19 ; pas de séance bonus jeudi
  - Atelier saisie.py : 1 h 25 au lieu de 45 min (le schéma, le nom du jour, et les pannes, qui reprenaient les questions du 7 décembre) ; champs à l'entrée : 26 min au lieu de 15
  - Partie A : 2 h au lieu de 1 h 30 ; partie B enchaînée sans pause, en 1 h 10 au lieu de 1 h 30
  - Commande ajouter : 30 min au lieu de 25 ; passerelle input : 4 min au lieu de 10 ; repli : 24 min au lieu de 25 ; coût : 11 min au lieu de 10
  - Facultatif non fait : le montant dans le repli
  - Total : 3 h 10 environ au lieu de 3 h, sans pause
- Questions et points en suspens :
  - Pour plus tard (rien d'obligatoire pour le boss) :
    - saisie.py, ligne 115 : si Gemini répond sans réflexion, la clé total_thought_tokens existe-t-elle toujours dans usage ? Que se passerait-il sinon ?
    - saisie.py, ligne 116 : que lit-on dans le terminal quand le coût s'affiche ? Sait-on que c'est un prix, et dans quelle monnaie ?
    - saisie.py, ligne 122 : si le texte de Gemini n'était pas du JSON valide, mon except l'attraperait-il ?
    - saisie.py, lignes 92 et 93 : combien de fois je lis la clé dans .env ? Et ligne 95, « trouvé » s'accorde avec quoi ?
    - agenda.py, ligne 199 : que se passe-t-il si je tape « rdv » comme type dans le repli ? Faut-il vérifier les six types ?
    - agenda.py, repli : le montant facultatif, avec Entrée pour passer, n'est pas fait
    - agenda.py, lignes 191 à 195 et 205 à 206 : la sauvegarde et l'affichage sont écrits deux fois. Une fonction ?
    - agenda.py : si je lance deux fois la même phrase, combien de dentistes ? Est-ce ce que je veux ?
    - temps.py, occurrences : « sport tous les mardis » ajouté par Gemini apparaîtra-t-il dans python agenda.py ?
  - La liste « Ménage, facultatif » du 7 décembre reste ouverte, sauf la ligne d'aide écrite trois fois, réglée aujourd'hui

## Dimanche 13 décembre
**L'essentiel** (à relire en premier)
- Boss 1 vaincu : communes.py (API Géo, les communes de Haute-Savoie de 10 000 habitants ou plus) rendu en 20 minutes sur 45, sans aucune aide, avec les quatre conditions remplies. Rang de Scripteur, fin du niveau 1
- Le radar est né : radar.py passe les 10 phrases de radar.json à analyser (date de référence 2026-12-07), compare l'entrée obtenue à l'attendu clé par clé, écrit radar.csv et affiche le taux : 10 / 10, deux fois
- CSV : csv.writer, puis writerow(une liste), et toujours newline="" dans le open ; un CSV ne contient que du texte
- Pièges du jour : writerow("texte") écrit une lettre par case ; un fichier ouvert en "w" ne se lit pas ; une boucle for sur un dictionnaire donne ses clés ; range(6) fait 6 tours, pas 7 ; une variable garde la valeur du tour de boucle précédent
- À reprendre : les questions « Pour la semaine 5 » en bas de ces notes

- Début : 16 h 10 · Fin : 19 h 35 environ, notes comprises
- Séance 3 (4 h prévues, en deux parties de 2 h coupées par un repas) : partie A de 16 h 10 à 18 h 06, avec 16 min de pause (sortie du chien) avant le boss ; partie B enchaînée de 18 h 07 à 19 h 20, sans repas. README complété et notes écrites par Claude à ma demande
- Fait :
  - Reprise : pas de git pull (même PC qu'hier, dernier commit déjà sur GitHub). Rappels : requests.RequestException (avec un s et un R majuscule) pour les pannes réseau, status_code pour les réponses d'erreur, et r.raise_for_status() retrouvé dans mes notes du 6 décembre
  - Passerelle CSV, dans essais : essai.csv avec un en-tête jour,titre et deux lignes. writerow("premiere ligne") a mis une virgule entre chaque lettre : il faut une liste, une case par élément. Lignes vides entre les lignes : réglé avec newline="". Avec le bouton Play, le fichier s'était créé dans Informatique. Le 45 relu avec csv.reader est un str. Pour relire : un deuxième with, en lecture, après le premier
  - Répétition du boss, meteo.py (Open-Meteo, 7 jours à Paris) : appel, status_code, except, en-tête et newline faits en une dizaine de minutes ; puis 20 min bloqué sur la boucle (un for sur data["daily"] donnait les clés). Fini avec l'aide de Claude après le chrono : for i in range(7), et la case i de chacune des trois listes. meteo.csv : 8 lignes, du 13 au 19 décembre
  - Boss 1, communes.py, dans Documents\Informatique\boss1 : départ à 17 h 42, « fini » à 17 h 54, puis relecture du sujet : le nombre de communes affiché manquait, compteur ajouté ; rendu à 18 h 02. Le script affiche « 13 communes ont été écrites dans le fichier communes.csv » ; communes.csv : l'en-tête et 13 lignes, sans ligne vide, dont Annecy,74000,132117 ; wifi coupé et 999 : un message clair, aucun plantage. Le dossier boss1 reste hors du dépôt (mon choix)
  - radar.json créé dans VS Code, à la racine du dépôt, avec le contenu du planning
  - radar.py : lit radar.json, appelle analyser puis vers_entree pour chaque cas, écrit radar.csv (phrase, attendu, obtenu, réussi ou raté) et affiche le taux dans le terminal
  - Un 503 de Gemini (serveur surchargé) a fait planter vers_entree(None) : un appel raté compte maintenant comme un cas raté, avec « Pas de réponse » dans la colonne Obtenu. Wifi coupé : 10 ratés, aucun plantage
  - Comparaison : d'abord en donnant le même titre aux deux dictionnaires, puis clé par clé sur l'attendu, avec un booléen ok qui passe à False dès qu'une valeur diffère ; le titre choisi par Gemini reste visible dans le CSV
  - Quota : 92 requêtes sur 500 pour la journée ; la limite par minute a été dépassée à un moment
  - README : clé Gemini dans l'exemple de .env ; puis, écrits par Claude à ma demande : la commande ajouter, le radar et la tâche planifiée
  - Commit « fin de la semaine 4 » à 19 h 19, poussé sur GitHub
- Le radar :
  - Premier taux : 10 / 10 (100 %), à 18 h 42
  - Taux d'après : 10 / 10 (100 %), à 19 h 08, avec la version finale de radar.py. Aucun cas raté, donc rien à corriger dans la consigne
- Réponses aux questions de samedi : aucune reprise aujourd'hui (rien d'obligatoire pour le boss), elles restent ouvertes
- Compris :
  - writerow attend une liste : chaque élément devient une case. Une chaîne seule est parcourue lettre par lettre, comme dans une boucle for
  - Avec csv, toujours newline="" dans le open : sinon, sous Windows, un retour à la ligne de trop crée une ligne vide
  - Un CSV ne contient que du texte : 45 relu devient "45", int() pour retrouver un nombre
  - Un chemin relatif comme 'essai.csv' part du dossier où se trouve le terminal, pas de celui du script ; le bouton Play lance depuis le dossier ouvert dans VS Code
  - Un fichier ouvert en "w" ne se lit pas : le rouvrir en lecture, après la fin du premier with
  - C'est la forme des données qui décide de la boucle : une liste de dictionnaires (l'agenda, les communes) se parcourt élément par élément ; un dictionnaire de listes parallèles (la météo) se parcourt par numéro de case, avec range
  - range(n) fait n tours, de 0 à n-1 : déjà noté le 29 novembre, retrouvé dans mes notes
  - Relire le sujet phrase par phrase avant de rendre : c'est comme ça que j'ai trouvé le compteur manquant
  - Une fonction qui renvoie None a rempli son contrat : c'est à celui qui l'appelle de décider ce que ça veut dire (repli à la main dans agenda.py, cas raté dans le radar)
  - Tester None avant d'appeler la fonction suivante plutôt qu'attraper l'erreur après : un except trop large cacherait aussi mes vraies fautes
  - Une variable garde sa valeur d'un tour de boucle à l'autre : sans remise à zéro, le CSV aurait affiché la réponse du cas précédent
  - entree["titre"] = … ajoute une clé à un dictionnaire qui existe déjà, mais ne crée pas le dictionnaire
  - Une variable est une étiquette, pas une boîte d'un type fixé : entree peut contenir un dictionnaire, puis un texte
  - Un verdict par cas : un booléen mis à True avant la boucle des clés, passé à False dès qu'une clé diffère, puis lu après la boucle
  - 503 : le serveur est surchargé, ce n'est pas mon code. 429 peut venir de la limite par minute, pas seulement du quota du jour
  - Gemini ne répond pas toujours pareil : rejouer le radar sert à voir si le score tient. Un radar grandit : chaque phrase qui pose problème dans la vraie vie y entre
  - git add peut se refaire sans risque, il range la version actuelle des fichiers ; le commit est une photo gardée dans l'historique. L'avertissement LF/CRLF est sans gravité
  - Tout le monde perd le fil au-delà de deux ou trois niveaux d'indentation : sortir l'intérieur dans une fonction au nom clair, des noms qui disent ce qu'ils contiennent, et le « sticky scroll » de VS Code
- Temps réel (à peu près) :
  - Partie A (16 h 10 – 18 h 06) : reprise 9 min · passerelle CSV 26 min · répétition 40 min (dont 10 après le chrono, avec l'aide de Claude) · pause 16 min · boss 20 min · vérification 4 min
  - Partie B (18 h 07 – 19 h 20, enchaînée sans repas) : radar 59 min (10 / 10 au bout de 35 min, puis le cas sans réponse et la comparaison clé par clé) · rejouer et quota 9 min · publication 5 min · README et notes par Claude ensuite
- Écarts par rapport au planning :
  - Début à 16 h 10, l'après-midi, au lieu du matin ; pas de repas entre les deux parties
  - Passerelle CSV : 26 min au lieu de 15 ; répétition : 40 min au lieu de 30
  - Boss : 20 min sur 45
  - Radar : 59 min au lieu de 50 ; améliorer la consigne : rien à corriger, 9 min au lieu de 15 ; publication : 5 min au lieu de 15
  - Pas de commit du boss : le dossier boss1 reste hors du dépôt. Facultatif non fait : des phrases plus difficiles dans le radar
  - Total : 2 h 55 de travail environ, plus 16 min de pause, au lieu de 4 h
- Questions et points en suspens :
  - Pour la semaine 5 (rien d'obligatoire) :
    - radar.py, lignes 9 à 12 : si radar.json est introuvable ou abîmé, le script continue. Que se passe-t-il ligne 41 quand resultat est vide ?
    - radar.py, lignes 19 à 36 : cinq niveaux d'indentation. Une fonction comparer(attendu, obtenu) qui renvoie True ou False rendrait-elle la boucle plus lisible ?
    - radar.py, ligne 20 : entree = {} sert-il encore, maintenant que les deux branches donnent une valeur à entree ?
    - radar.py, lignes 32, 36 et 37 à 40 : une liste de 1 et de 0, puis une boucle pour compter les 1. Un simple compteur aurait-il suffi ?
    - radar.py, ligne 31 : le « is True » est-il nécessaire ?
    - radar.py, ligne 42 : le planning demandait « 8 / 10 réussis (80 %) ». Comment afficher 80 plutôt que 80.0 ?
    - radar.py : les appels partent coup sur coup. Que se passe-t-il au-delà de la limite par minute, et comment espacer les appels ?
    - saisie.py, lignes 107 à 109 : un 429 affiche « le quota gratuit du jour est épuisé ». Est-ce juste quand c'est la limite par minute ?
    - radar.py : séparer les pannes des erreurs de compréhension, par exemple « 9 / 10, dont 1 sans réponse » ?
    - radar.json : des phrases plus difficiles (après-demain, dans 15 jours, deux rendez-vous dans une phrase, une faute de frappe, un jour sans heure)
    - boss1/communes.py, ligne 11 : « Erreur 404 » est écrit en dur. Si le serveur répond 500, que dit le message ?
    - boss1/communes.py, lignes 1 et 4 : os et json servent-ils ? Lignes 9 et 28 : des f-strings sans accolades, le f sert-il ?
    - boss1/communes.py, ligne 19 : population est-elle déjà un nombre dans le JSON ? Le int() sert-il ?
    - essais/meteo.py, ligne 19 : range(7) est écrit à la main. Où lire le nombre de jours dans la réponse ?
  - Les « Pour plus tard » de samedi et la liste « Ménage, facultatif » du 7 décembre restent ouverts

## Bilan de la semaine 4 · Quête 4 « Appeler un modèle »
**Objectif atteint** : une phrase comme « dentiste jeudi 15 h » devient une entrée de mon agenda grâce à Gemini, même quand Gemini ne répond pas ; le radar mesure sa fiabilité sur 10 phrases (10 / 10) ; l'agenda du jour arrive chaque matin sur mon téléphone.

**Les cinq cases de la quête**
- ✅ Les trois points à reprendre donnent un message clair au lieu de planter : jeton absent, agenda abîmé, chemin sans dossier (lundi)
- ✅ L'agenda du jour arrive chaque matin sur mon téléphone, sans que je lance rien (lundi)
- ✅ python agenda.py ajouter "…" ajoute la bonne entrée grâce à Gemini, et affiche le coût de l'appel (samedi)
- ✅ Sans clé, avec une clé refusée ou sans réseau, le script demande les champs un par un au lieu de planter (samedi)
- ✅ Le radar a passé ses 10 phrases, radar.csv et le taux de réussite sont notés, et la clé n'apparaît ni dans le code ni sur GitHub (dimanche ; aucune clé trouvée par Claude dans les fichiers suivis, git grep à confirmer)

La quête 4 est validée : ma barre passe à 400 XP.

**Boss 1 · Le script sans filet** : victoire le 13 décembre, en 20 minutes sur 45. 300 XP de plus : 700 XP, fin du niveau 1, rang de Scripteur.

**Ce que je sais faire maintenant**
- Appeler un modèle de langage avec requests : POST, clé dans un en-tête, corps en JSON
- Lui imposer une réponse en JSON avec un schéma, et la transformer en dictionnaire
- Écrire une consigne : la tâche, la date de référence, les règles, les valeurs par défaut
- Compter le coût d'un appel à partir des jetons
- Planifier une tâche sous Windows
- Écrire et relire un fichier CSV
- Mesurer la fiabilité d'un modèle avec un radar, au lieu de le juger sur deux essais
- Écrire seul, en 20 minutes, un script qui appelle une API, filtre le JSON, écrit un CSV et gère deux pannes

**Mon rythme**

| Séance | Prévu | Réel |
|---|---|---|
| Lundi 7 décembre | 3 h | 2 h 21, parties A et B enchaînées |
| Samedi 12 décembre | 3 h | 3 h 10 environ, parties A et B enchaînées |
| Dimanche 13 décembre | 4 h | 2 h 55 environ, plus 16 min de pause, sans repas entre les parties |
| **Semaine** | **10 h** | **8 h 25 environ** |

- Séance bonus du jeudi 10 décembre : pas faite
- Ce qui prend du temps : une logique nouvelle et la forme des données (saisie.py : 1 h 25 au lieu de 45 min ; la boucle de la météo : 20 min bloqué)
- Ce qui va vite : réutiliser ce que je sais déjà faire (le boss en 20 min, la tâche planifiée en 10, la publication en 5)
- Mes pièges, à surveiller : regarder la forme des données (liste ou dictionnaire) avant d'écrire une boucle ; le nombre de tours de range ; une variable qui garde la valeur du tour précédent ; relire le sujet avant de rendre
- Samedi, je craignais de trop dépendre du guidage : le boss, fait seul, montre que je sais faire sans aide. Pour la semaine 5 : plus de blocs en autonomie

**Pour la semaine 5**
- Les questions « Pour la semaine 5 » des notes de dimanche, les « Pour plus tard » de samedi et le ménage du 7 décembre
- Au programme, puisque le boss est vaincu : n8n et Postgres installés sur mon PC avec Docker, et le brief de 7 h assemblé à la main

## Mercredi 16 décembre
**L'essentiel** (à relire en premier ; écrit par Claude, à reprendre avec mes mots si je veux)
- Docker tourne sur mon PC : une seule commande, docker compose up -d, lance n8n, son runner Python et Postgres, décrits dans docker-compose.yml. Mon compte n8n est créé sur localhost:5678
- Les quatre mots de Docker : l'image est le jeu sur son disque (installé une fois, il ne change pas) ; le conteneur est une partie lancée (on l'arrête, on la supprime, le jeu reste) ; le volume est la carte mémoire (mes données survivent quand on recrée le conteneur) ; le port est un numéro de porte de mon PC (localhost:5678 mène à n8n)
- Ma table agenda existe dans Postgres, encore vide : neuf colonnes, une ligne par jour où une entrée a lieu. Sa recette est dans agenda.sql
- Un workflow, c'est une recette d'automatisation dans n8n : des étapes reliées, qui se déclenchent toutes seules. Mon brief du matin en sera un
- Pièges du jour : un fichier non enregistré (« empty compose file ») ; une requête SQL sans point-virgule (psql attend la suite, et l'invite passe de coach=# à coach-#) ; une colonne oubliée (type)
- À reprendre : les questions « Pour la séance 2 » en bas de ces notes

- Début : 13 h 47 · Fin : 15 h 53
- Séance 1 (3 h prévues, en deux parties de 1 h 30) : partie A de 13 h 47 à 15 h 01, pause de 4 min, partie B de 15 h 05 à 15 h 53. Notes écrites par Claude
- Fait :
  - Reprise : le README et les notes, modifiés après le commit de dimanche (le bilan de la semaine 4), commités et poussés (« Bilan semaine 4 »). git grep -F AQ. : seulement les deux lignes de notes.md qui parlent du format des clés, aucune clé
  - Docker Desktop installé, avec WSL 2 : virtualisation activée, 31 Go de mémoire. Exercice du chapitre « Installez Docker » : docker version affiche Client et Server
  - Lu en plus : « Découvrez la conteneurisation », le chapitre d'introduction du cours, que le planning avait sauté (à quoi sert Docker)
  - Passerelle nginx sur le port 8080 : docker ps, docker stop, docker ps -a, docker rm, docker images, puis docker rmi nginx
  - docker-compose.yml créé dans VS Code, avec le contenu du planning ; deux lignes ajoutées à .env (POSTGRES_PASSWORD et N8N_RUNNERS_AUTH_TOKEN, valeurs générées avec [guid]::NewGuid())
  - « empty compose file » au premier docker compose up -d : docker-compose.yml n'était pas enregistré (0 octet). Réglé avec Ctrl+S
  - .env enregistré dix secondes après docker-compose.yml : docker compose down -v, puis up -d, pour que Postgres prenne le bon mot de passe dès son premier démarrage
  - docker compose ps : postgres, n8n et runners, tous « Up ». Compte du propriétaire créé sur localhost:5678 ; l'écran « connecter un modèle » passé sans rien remplir
  - Commit « installation docker et n8n » à 15 h 01
  - Cours SQL sur sql.sh : SELECT, WHERE, ORDER BY, INSERT INTO, CREATE TABLE, DELETE, SUM, COUNT
  - Passerelle SQL dans psql : table essai (Courses -85, Salaire 1450, Cinéma NULL), puis WHERE, SUM, ORDER BY … NULLS FIRST et le point-virgule oublié. La table essai est gardée pour la séance 2
  - agenda.sql : CREATE TABLE agenda. La première version n'avait que huit colonnes, sans type : trouvé en comptant l'en-tête de SELECT * FROM agenda. Table supprimée avec DROP TABLE, puis recréée : \d agenda montre les neuf colonnes
  - Commit « ajout de agenda.sql » à 15 h 52, poussé sur GitHub avec celui de 15 h 01
- Compris :
  - Docker me donne des logiciels tout prêts (n8n, Postgres) sans des heures de réglages : une commande les lance, une autre les supprime sans laisser de trace. nginx n'était qu'un jouet pour essayer les commandes
  - docker ps ne montre que les conteneurs qui tournent ; docker ps -a (all, tous) montre aussi ceux qui sont arrêtés. stop arrête la partie, rm la supprime, rmi désinstalle le jeu
  - docker compose lit tout seul le fichier .env du même dossier, et remplace ${POSTGRES_PASSWORD} par sa valeur : aucun secret dans docker-compose.yml
  - POSTGRES_PASSWORD est le cadenas de ma base, pas un mot de passe pour télécharger (les images sont publiques). Postgres ne le lit qu'à son tout premier démarrage, puis il le garde
  - Trois mots de passe : celui de Postgres et le jeton du runner, dans .env, et celui de mon compte n8n, hors du dépôt
  - Les volumes postgres_data et n8n_data gardent ma base, mon compte n8n et mes workflows. docker compose down supprime les conteneurs, pas les volumes ; down -v supprime aussi les volumes, donc tout
  - Fermer la fenêtre de Docker Desktop ne l'arrête pas : il tourne en arrière-plan (la baleine près de l'horloge). « Quit Docker Desktop » arrête tout
  - INSERT INTO … VALUES (…), (…) insère plusieurs lignes d'un coup : une paire de parenthèses par ligne, les valeurs dans l'ordre des colonnes. Avec (titre, montant) après le nom de la table, je choisis les colonnes, et une colonne sautée reçoit NULL
  - \d agenda montre la fiche de la table, une ligne par colonne, pas son contenu ; SELECT * montre le contenu, avec les noms des colonnes en en-tête
  - DELETE vide les lignes d'une table ; DROP TABLE supprime la table elle-même
  - Quitter psql ne supprime rien : la table vit dans le volume
  - Des noms de colonnes sans accent ni espace, comme mes variables Python. type est un mot SQL « non réservé » : VS Code le colore, mais Postgres l'accepte comme nom de colonne
  - jour et heure en texte : Python, n8n et Postgres les lisent de la même façon, et les dates AAAA-MM-JJ se trient déjà dans le bon ordre
  - Le terminal de VS Code affiche mal psql quand le panneau est bas : l'agrandir avant de lancer psql ; Ctrl+L efface l'écran
- Temps réel (à peu près) :
  - Partie A (13 h 47 – 15 h 01) : reprise 8 min · installation de Docker 15 min · passerelle nginx 22 min · lecture « Découvrez la conteneurisation » 7 min · atelier docker compose 21 min · commit 1 min
  - Pause : 4 min
  - Partie B (15 h 05 – 15 h 53) : cours SQL 12 min · passerelle SQL 11 min · atelier table agenda 24 min · commit 1 min
- Écarts par rapport au planning :
  - Installation de Docker : 15 min au lieu de 30 ; cours SQL : 12 min au lieu de 20 ; passerelle SQL : 11 min au lieu de 15
  - Atelier table agenda : 24 min au lieu de 20 (la colonne oubliée, le point-virgule, l'affichage de psql dans VS Code)
  - En plus : la lecture « Découvrez la conteneurisation », 7 min
  - Pas de notes à la fin de la partie A ; reprise de la partie B sautée, puisque j'ai enchaîné ; marge de 15 min non utilisée
  - Total : 2 h 02 de travail environ, plus 4 min de pause, au lieu de 3 h ; fin à 15 h 53 au lieu de 16 h 50
  - Pour le planning : le pourquoi de Docker manquait avant l'installation (« pour quelle utilisation ? ») ; recevoir chaque bloc du planning tel qu'il est écrit m'aide à me repérer
- Questions et points en suspens :
  - Pour la séance 2 (rien d'obligatoire) :
    - agenda.sql : si je relance le fichier alors que la table existe, psql répond qu'elle existe déjà. Comment la recette pourrait-elle recréer la table d'un seul coup, sans que je tape autre chose ?
    - docker-compose.yml : si je redémarre mon PC, mes trois services repartent-ils tout seuls ? Qu'est-ce qui doit être lancé d'abord, et quelle ligne du fichier s'occupe du reste ?
    - Passerelle SQL : pourquoi le Cinéma, dont le montant est NULL, n'est-il pas dans « montant < 0 » ? Le serait-il dans « montant >= 0 » ?
  - Les questions « Pour la semaine 5 » du 13 décembre, les « Pour plus tard » du 12 et le ménage du 7 décembre restent ouverts

## Samedi 19 et dimanche 20 décembre
**L'essentiel** (à relire en premier ; écrit par Claude, à reprendre avec mes mots si je veux)
- Mon agenda vit maintenant dans Postgres : python vers_postgres.py vide la table agenda, puis la remplit à partir de donnees/agenda.json, une ligne par jour où une entrée a lieu (37 lignes avec le jeu de test). Les six conditions de l'atelier passent
- psycopg permet à Python de parler à Postgres. Jamais de valeur collée dans une requête avec une f-string : %s à sa place, et les valeurs à part, dans un tuple. Sinon, une apostrophe (« d'Alex ») casse la requête, et un faux titre pourrait faire exécuter du SQL à ma base (injection SQL)
- Un tuple, c'est une mini-liste entre parenthèses, qu'on ne peut plus modifier. .fetchall() rend une liste de tuples, un par ligne lue, et NULL devient None
- Pour rester à 3 niveaux d'indentation : arrêter le script tôt avec sys.exit("message") au lieu de tout mettre dans un if, et sortir l'intérieur des boucles dans de petites fonctions (recup_agenda, rend_ressources)
- n8n lit ma table : workflow « Brief du matin », avec « Trigger manually », « Lire l'agenda » (nœud Postgres, 4 items le 24 novembre) et un nœud Code en Python (lignes : 4). Dans n8n, l'adresse de la base est postgres, pas localhost
- Pièges du jour : le nœud Prisma Postgres (ce n'est pas le bon) ; l'ordre des lignes sans ORDER BY (jamais garanti) ; '9:00' passerait après '15:00' (les textes se comparent par la gauche)
- À reprendre : les questions « Pour la séance 3 » en bas de ces notes

- Début : samedi 19 h 20 · Fin : dimanche 10 h 50 environ
- Séance 2 (3 h prévues, en deux parties de 1 h 30) : partie A samedi de 19 h 20 à 21 h 08, partie B dimanche de 9 h 42 à 10 h 50 environ. Notes écrites par Claude
- Fait :
  - Reprise : git pull, docker compose ps : trois services « Up »
  - psycopg installé dans .venv (psycopg et psycopg-binary 3.3.10) ; requirements.txt mis à jour dans VS Code avec la sortie de pip freeze
  - essai_postgres.py, ignoré par Git : SELECT * FROM essai avec .fetchall() donne une liste de tuples, et le NULL du Cinéma devient None
  - « Pot de départ d'Alex » avec une f-string : d'abord une erreur de syntaxe (parenthèses et apostrophes oubliées), puis « syntax error at or near "Alex" » : l'apostrophe de d'Alex ferme le texte. Avec %s, ça passe : vérifié dans psql
  - Postgres arrêté (docker compose stop postgres) : psycopg.OperationalError, au moment du connect, comme je l'avais prédit. Puis docker compose start postgres et DROP TABLE essai
  - Atelier en autonomie, vers_postgres.py : 35 min, sans ouvrir d'indice. 5 conditions sur 6 du premier coup ; seule l'indentation dépassait (6 niveaux). Je ne l'ai pas tentée seul : il fallait deux notions que je n'avais pas encore (sys.exit, une fonction qui rend des tuples)
  - Prédiction du sujet : une entrée hebdomadaire donnerait 0 ligne, car temps.occurrences ne connaît que « mensuelle » (prévu en facultatif après la séance 3)
  - Réorganisation avec Claude : sys.exit pour l'agenda vide et le .env introuvable ; recup_agenda(liste_agenda) rend la liste de tuples ; rend_ressources(entree) rend (argent, energie) ; dans le with, une boucle d'une ligne ; une heure vide devient None (NULL dans la table)
  - Vérifié par Claude sur une copie : 37 lignes deux fois, 4 le 24 novembre, 395, agenda introuvable ou abîmé sans toucher la table, Postgres arrêté sans plantage, aucune f-string, 3 niveaux au plus
  - essai_postgres.py ajouté à .gitignore ; commit « semaine 5 seance 2 partie A » à 21 h 07, poussé
  - Dimanche, reprise : PC resté en veille, services « Up ». Dans Docker Desktop, « Start Docker Desktop when you sign in to your computer » était décoché : coché
  - Cours OpenClassrooms « Prenez en main n8n » : « Comprenez l'intérêt d'utiliser n8n » et « Recevez vos premières données depuis un formulaire », avec son exercice
  - Workflow « Brief du matin » : « Trigger manually », nœud Postgres « Execute a SQL query » avec son identifiant (Host postgres), renommé « Lire l'agenda » : 4 items le 24 novembre, puis ORDER BY heure ; nœud Code Python : lignes : 4 ; sortie de « Lire l'agenda » épinglée
- Compris :
  - psycopg.connect(…) ouvre la connexion ; with la ferme et valide les écritures ; conn.execute(requête, valeurs) envoie une requête ; .fetchall() rend les lignes lues, donc rien après un INSERT, qui n'en lit pas
  - Un tuple a autant d'éléments que de colonnes lues. Un tuple d'un seul élément s'écrit avec une virgule : ("Pot de départ d'Alex",). On lit un élément avec des crochets : tup[0]
  - append ne prend qu'un élément : pour ajouter un tuple, ses parenthèses vont à l'intérieur de celles de append
  - psql, c'est ma console, pour essayer et vérifier ; un script Python, pour ce qui doit se refaire tout seul. agenda.sql garde la recette de la table ; essai n'en avait pas besoin (table jetable)
  - Une fonction ne rend qu'une chose, mais ce peut être un tuple : return argent, energie ; et argent, energie = rend_ressources(entree) range les deux valeurs
  - Une variable créée dans une fonction disparaît à la sortie : on rend le résultat avec return. len(liste) compte les éléments, sans +1
  - Une méthode est une fonction rangée dans un objet, appelée avec un point (liste.append, conn.execute) ; ce que j'écris avec def est une fonction
  - restart: unless-stopped veut dire « relance toujours ce service, sauf si c'est moi qui l'ai arrêté ». Après un redémarrage, Docker Desktop se lance d'abord, puis relance mes trois services
  - Mon n8n est la Community Edition : le même éditeur que dans le cours ; il lui manque surtout des fonctions d'équipe. Le fuseau horaire est déjà réglé dans docker-compose.yml (GENERIC_TIMEZONE)
  - Pin data épingle la sortie d'un nœud : les tests suivants la réutilisent au lieu de refaire le nœud (pas de nouvel appel à Postgres ni à Gemini, et les mêmes données à chaque essai). Seulement en test. Les exécutions ne s'additionnent pas ; la sortie épinglée se modifie à la main (vue JSON, Edit)
  - docker compose met mes trois conteneurs dans un petit réseau où chacun trouve les autres par leur nom de service : n8n trouve la base à l'adresse postgres. Mon script Python tourne sur mon PC : localhost, par le port
  - Sans ORDER BY, Postgres rend les lignes dans l'ordre où il les a rangées, sans garantie. Les textes se comparent par la gauche, caractère par caractère : d'où les heures sur deux chiffres (09:00)
  - Dans n8n, la sortie d'un nœud se lit en Table, en JSON ou en Schema (les noms des champs et leurs types)
- Temps réel (à peu près) :
  - Partie A (samedi, 19 h 20 – 21 h 08) : reprise 3 min · passerelle Python et Postgres 35 min · atelier en autonomie 35 min · vérification et réorganisation 34 min · commit 1 min
  - Partie B (dimanche, 9 h 42 – 10 h 50 environ) : reprise 4 min · cours n8n 30 min · passerelle n8n 21 min · notes et commit 12 min environ
- Écarts par rapport au planning :
  - Passerelle Python et Postgres : 35 min au lieu de 15 (la table essai et la commande psql oubliées depuis mercredi, le tuple, notion nouvelle)
  - Atelier en autonomie : 35 min au lieu de 50
  - Vérifier et commit : 35 min au lieu de 10 (la réorganisation pour les 3 niveaux)
  - Cours n8n : 30 min au lieu de 40 ; passerelle n8n : 21 min au lieu de 25
  - Total : 2 h 55 environ au lieu de 3 h ; partie A 1 h 48 au lieu de 1 h 30, partie B 1 h 08 environ au lieu de 1 h 30
  - Pour le planning : trois jours entre deux séances (mercredi, puis samedi), c'est long pour garder le fil : des séances plus rapprochées, par exemple samedi, dimanche, lundi ? Le tuple et sys.exit n'étaient pas expliqués avant l'atelier
- Questions et points en suspens :
  - Pour la séance 3 (rien d'obligatoire) :
    - Réglés après le commit, dimanche vers 11 h : le message final (« Elle contient 37 lignes »), le tri inutile enlevé, agenda.charger réutilisé avec le test « liste_agenda == [] or liste_agenda is None », un message vrai dans tous les cas où rien n'est copié (« Aucun agenda n'a été envoyé vers postgres »), qu'il soit introuvable, abîmé ou vide ; la ligne inutile liste_agenda = [] enlevée ; un mot de passe absent de .env arrêté tôt, avec son propre message. Tests relancés par Claude : tout passe toujours. Règle retenue : le message le plus précis possible, le plus tôt possible
    - Avec un mot de passe faux dans .env, quel message verrais-je ? Dit-il la vérité ?
    - Sans le tri, la première ligne affichée par SELECT * est devenue le Dentiste, plus la Randonnée : la preuve que, sans ORDER BY, l'ordre n'est pas garanti
    - Les questions de mercredi encore ouvertes : relancer agenda.sql quand la table existe déjà ; le Cinéma NULL dans « montant < 0 » et dans « montant >= 0 »
  - La récurrence hebdomadaire dans temps.occurrences : facultatif, après le commit de la séance 3
  - Les questions « Pour la semaine 5 » du 13 décembre, les « Pour plus tard » du 12 et le ménage du 7 décembre restent ouverts

## Dimanche 20 décembre, séance 3
**L'essentiel** (à relire en premier ; écrit par Claude, à reprendre avec mes mots si je veux)
- Le brief du matin marche de bout en bout : à 7 h, n8n lit l'agenda dans Postgres, calcule les faits du jour en Python, demande un conseil à Gemini 3.8 Flash et envoie le tout sur Telegram. Si Gemini ne répond pas, le brief part quand même, avec la phrase de repli. Reçu pour de vrai à 14 h 15 (heure de test)
- Dans n8n, les données circulent en items : une liste de dictionnaires, chacun avec une clé "json" à ouvrir d'abord (_items[0]["json"]["titre"]). Un nœud Code doit rendre une liste d'items : [{"json": {...}}]. Les vues Table et JSON cachent cette enveloppe : un étage par ligne, une variable par étage
- SQL : SELECT *, CURRENT_DATE::text AS aujourdhui FROM agenda ajoute à chaque ligne lue une colonne calculée, sans toucher la table. ::text change la date en texte, pour la comparer à jour, qui est du texte
- Un workflow ne tourne tout seul qu'une fois publié (Publish, puis Publish dans la fenêtre). Pour GitHub : « … », Export JSON, et le chat ID remplacé par TON_CHAT_ID avant le commit
- Une API a des limites : par minute (espacer les appels avec time.sleep) et par jour (le compteur repart à 9 h, heure de Paris). Même les requêtes en échec comptent. 503 : Google est surchargé, ce n'est ni mon code ni mon quota
- Éclaireur : 3.8 Flash surchargé aujourd'hui (0 / 10, les 10 sans réponse) ; Flash-Lite 9 / 10. Je garde Flash-Lite pour la saisie
- À reprendre : les questions en bas de ces notes, et le bilan de la semaine 5 juste après

- Début : 11 h 06 · Fin : 15 h 20 environ (commit après ces notes)
- Séance 3 (4 h prévues, pause comprise, en deux parties) : partie A de 11 h 06 à 13 h 47, avec le repas de 13 h 00 à 13 h 15 ; partie B de 13 h 48 à 15 h 20 environ. Notes écrites par Claude
- Fait :
  - Reprise : les retouches de vers_postgres.py faites dimanche matin, commitées à 11 h 12 (« retouche avant séance 3 ») et poussées
  - Passerelle formes des données : dans meteo.py, range(7) remplacé par range(len(data["daily"]["time"])). len(data["daily"]) donne 3, le nombre de clés ; le nombre de jours, c'est la longueur de la liste time. meteo.csv s'est écrit dans Documents\Informatique, le dossier du terminal
  - Passerelle items de n8n : _items[0:2], puis _items[0], puis KeyError 'titre' : il fallait d'abord ouvrir la clé "json"
  - Atelier en autonomie « Faits du jour » (11 h 37 – 12 h 58) : la requête de « Lire l'agenda » (SELECT *, CURRENT_DATE::text AS aujourdhui FROM agenda WHERE jour <= CURRENT_DATE::text ORDER BY jour, heure NULLS FIRST) et le nœud Code « Faits du jour » : l'en-tête, les entrées du jour, le reste à vivre, l'énergie et le temps libre pour moi, « Rien de prévu », « La journée est trop chargée ! », et le corps de la demande à Gemini, avec les faits dans la consigne. Vérifié par Claude sur une copie de la table : 24, 25 et 26 novembre et 15 décembre identiques aux attendus, aucun import, 3 niveaux d'indentation au plus. Aucun indice du planning ouvert, mais un guidage pas à pas de Claude à partir de 12 h 15 environ
  - Atelier Gemini et repli (13 h 16 – 13 h 47) : nœud HTTP Request « Gemini Flash » (identifiant Header Auth avec x-goog-api-key, corps {{ $json.corps }}, On Error : Continue) ; nœud Code « Conseil » : le texte de l'étape model_output, sinon la phrase de repli. Repli testé avec le modèle gemini-inexistant
  - Telegram (13 h 48 – 13 h 54) : nœud « Envoyer le brief » : les faits, une ligne vide, « Conseil du jour : » et le conseil, sans la mention de n8n
  - Chaque matin à 7 h : Schedule Trigger. Réglé sur 14 h pour essayer : rien, le workflow n'était pas publié. Publié, brief reçu à 14 h 15, puis remis à 7 h. Tâche Windows « Agenda du matin » désactivée
  - GitHub (14 h 16 – 14 h 32) : section « Le brief du matin » du README (schéma et mise en place, écrite par Claude à ma demande) ; workflow exporté dans n8n/brief-du-matin.json. Le premier commit avait encore le chat ID et des nœuds pas renommés : corrigé dans n8n, exporté de nouveau, puis git commit --amend et git push --force (14 h 32). Vérifié par Claude : ni clé, ni chat ID, ni données épinglées
  - Quête 5 validée : 800 XP
  - Éclaireur (14 h 33 – 15 h 12) : radar.py espace ses appels avec time.sleep, compte les « sans réponse » à part et affiche 80 et non 80.0 ; saisie.py : le message du 429 parle des deux limites, et le coût ne plante plus sans total_thought_tokens (.get avec 0). Tests de Claude sans appel à Gemini : tout passe. Passage sur 3.8 Flash : 0 / 10, les 10 sans réponse (503 et délais dépassés). Passage sur Flash-Lite, avec des pauses de 5 s : 9 / 10, 1 sans réponse (la randonnée), 0,000343 $ par appel
- Compris :
  - len sur un dictionnaire compte ses clés. Pour un dictionnaire de listes, on compte la longueur d'une des listes
  - Un chemin relatif part du dossier du terminal (le chemin après PS), pas de celui du script
  - Un nœud Code n'affiche rien avec print : il rend une liste d'items. Dans un texte, \n va à la ligne ; un texte sur plusieurs lignes s'écrit entre triples guillemets, et une f-string peut y glisser des variables
  - SELECT *, valeur AS nom : une colonne de plus dans le résultat, sans changer la table ; l'étoile, puis une virgule, pour garder toutes les colonnes
  - CURRENT_DATE est une date et jour du texte : ::text pour comparer du texte avec du texte
  - On Error « Continue » : l'item continue, avec un champ error à la place de steps. « Continue (using error output) » l'envoie dans une autre branche
  - n8n 3.5 : Export JSON (pas de Download) ; renommer un nœud : clic droit, Rename, ou F2
  - git commit --amend remplace le dernier commit ; s'il était déjà poussé, il faut git push --force, à garder pour un dépôt où je travaille seul. Un nouveau push ne fait pas disparaître un ancien commit : l'historique le garde
  - Les limites d'une API : 60 divisé par la limite par minute donne les secondes entre deux appels, plus une marge (13 s pour 3.8 Flash, 5 s pour Flash-Lite). La page d'AI Studio montre le pic des 28 derniers jours, pas le compteur du moment. Les limites valent pour mon projet Google et pour chaque modèle
  - dico.get("clé", 0) vaut 0 quand la clé manque ; {x:.0f} affiche un nombre sans décimale
  - Le prix au million de jetons ne suffit pas pour comparer deux modèles : l'entrée bouge peu, mais la réflexion varie beaucoup. Seul un vrai passage la mesure, et le radar donne en plus le taux de réussite
  - Un délai dépassé (timeout=30) tombe dans mon message « erreur réseau », alors que ma connexion va bien
  - Claude peut tester mon code sans appeler Gemini, avec une fausse réponse : ça ne coûte rien sur mon quota
- Temps réel (à peu près) :
  - Partie A (11 h 06 – 13 h 47) : reprise 6 min · passerelle formes des données 24 min · atelier en autonomie « Faits du jour » 1 h 21 · repas 15 min · Gemini et repli 31 min
  - Partie B (13 h 48 – 15 h 20 environ) : Telegram 6 min · chaque matin à 7 h 20 min · GitHub 16 min · éclaireur 39 min (préparer 24, rejouer et comparer 14, noter par Claude) · bilan de la semaine par Claude et commit 8 min environ
- Écarts par rapport au planning :
  - Passerelle formes des données : 24 min au lieu de 15 (le nombre de jours d'Open-Meteo oublié, len sur un dictionnaire, le dossier du terminal)
  - Atelier « Faits du jour » : 1 h 21 au lieu de 45 min (la colonne calculée du SELECT, jamais vue avant ; la clé json des items ; ce que doit rendre un nœud Code ; les retours à la ligne)
  - Telegram : 6 min au lieu de 15 ; chaque matin à 7 h : 20 min au lieu de 15 (la publication) ; GitHub : 16 min au lieu de 15
  - Éclaireur : 39 min au lieu de 60 (3.8 Flash surchargé, passage court)
  - Pas de notes en fin de partie A, ni de reprise en partie B : enchaîné
  - Total : 4 h 15 environ, repas compris, pour 4 h prévues
  - Pour le planning : une passerelle avant toute notion nouvelle d'un atelier en autonomie (SQL ou n8n) ; plus de SQL ; un schéma de l'architecture du projet, car je me suis perdu entre Docker, Postgres, n8n, .env et requirements
- Questions et points en suspens :
  - Code d'aujourd'hui (rien d'obligatoire) :
    - « Faits du jour » : entree['json'] revient à chaque ligne. Une variable par étage rendrait-elle le code plus lisible ?
    - « Faits du jour » : int() sur l'énergie et sur l'argent : ces valeurs ne sont-elles pas déjà des entiers ?
    - « Faits du jour » : la ligne de l'argent est indentée de 6 espaces sous un if de 2. Pourquoi Python l'accepte-t-il, et quelle règle garder pour ne pas me perdre ?
    - « Faits du jour » : pour « Rien de prévu », je compare tout le texte à l'en-tête. Un compteur des entrées du jour serait-il plus simple à relire ?
    - saisie.py : mon message « erreur réseau, vérifiez la connexion internet » dit-il vrai quand Gemini met plus de 30 secondes à répondre ? Comment le savoir ?
    - saisie.py : dans le message du 429, « quota gratuit du jour » et « par jour », est-ce deux choses différentes ?
    - saisie.py : que contient la réponse de Google avec un 429 ou un 503 ? Mon message pourrait-il dire quelle limite a sauté ?
    - radar.py : faut-il une pause avant le premier appel ?
    - radar.py : la pause dépend du modèle (13 s ou 5 s). Où la ranger pour ne pas l'oublier quand je change de modèle ?
    - Le brief : garder 3.8 Flash, avec sa phrase de repli, ou passer à Flash-Lite, comme pour la saisie ?
  - Toujours ouvertes : avec un mot de passe faux dans .env, quel message verrais-je, et dit-il la vérité ? Les questions de mercredi : relancer agenda.sql quand la table existe déjà ; le Cinéma NULL dans « montant < 0 » et dans « montant >= 0 »
  - Facultatif, hors séance : rejouer 3.8 Flash un jour où Google n'est pas surchargé, après 9 h ; « Retry On Fail » avec 2 essais dans « Gemini Flash », pour qu'un 503 passager ne coûte plus le conseil ; la récurrence hebdomadaire dans temps.occurrences ; la suite du cours n8n, chapitres 4 à 7 ; les questions par fichier du planning (radar.py, saisie.py, agenda.py, boss1/communes.py) ; chevauchements, étape 3
  - Les questions « Pour la semaine 5 » du 13 décembre, les « Pour plus tard » du 12 et le ménage du 7 décembre restent ouverts

## Bilan de la semaine 5 · Quête 5 « n8n en local »
**Objectif atteint** : n8n et Postgres tournent sur mon PC grâce à Docker, mon agenda vit dans une table Postgres, et chaque matin un brief arrive sur mon téléphone : mes entrées du jour, mon argent, mon énergie, mon temps libre, et un conseil rédigé par Gemini, ou une phrase de repli quand Gemini ne répond pas.

**Les cinq cases de la quête**
- ✅ Docker Desktop démarre avec Windows, et docker compose up -d lance n8n, son runner Python et Postgres (mercredi ; démarrage avec Windows coché dimanche)
- ✅ python vers_postgres.py recopie mon agenda dans la table agenda : 37 lignes avec le jeu de test, sans doublon, et un agenda abîmé ne vide jamais la table (samedi)
- ✅ Le workflow « Brief du matin » lit l'agenda dans Postgres, calcule les faits du jour en Python et demande un conseil à Gemini Flash (dimanche)
- ✅ Le brief arrive sur mon téléphone à l'heure choisie, même quand Gemini ne répond pas, et la tâche « Agenda du matin » est désactivée (dimanche : reçu à 14 h 15, repli testé)
- ✅ docker-compose.yml, agenda.sql, vers_postgres.py et le workflow exporté sont sur GitHub, sans mot de passe, sans clé ni chat ID (dimanche, vérifié par Claude)

La quête 5 est validée : ma barre passe à 800 XP.

**L'éclaireur** : fait (radar préparé, rejoué sur les deux modèles, ligne notée ci-dessous). 50 XP de plus : 850 XP. Fin du niveau 2 à 1 600 XP.

**Journal de bord, ligne S5**

| Semaine | XP en jeu | XP gagnés | Ce que j'ai appris | Test de l'éclaireur |
|---|---|---|---|---|
| S5 | 150 | 150 | Docker et docker compose ; Postgres et SQL ; psycopg ; n8n : déclencheurs, nœuds Postgres, Code en Python, HTTP et Telegram, identifiants, publication ; les limites d'une API | Radar de 10 phrases rejoué sur Gemini 3.8 Flash : 0 / 10, les 10 sans réponse (Google surchargé : 503 et délais dépassés, comptés quand même dans le quota), coût non mesuré, mais plus cher au jeton (0,75 $ et 3,75 $ contre 0,30 $ et 2,50 $). Flash-Lite : 9 / 10, 1 sans réponse, aucune erreur ; 0,000343 $ par appel, soit 0,34 $ pour 1 000 phrases. Je garde Flash-Lite pour la saisie ; « 3.8 Flash fait-il mieux ? » reste ouvert |

**Ce que je sais faire maintenant**
- Faire tourner des logiciels tout prêts dans Docker (n8n, son runner, Postgres) et les relancer d'une seule commande
- Créer une table Postgres et l'interroger en SQL : SELECT, WHERE, ORDER BY avec NULLS FIRST, une colonne calculée avec AS
- Écrire dans Postgres depuis Python avec psycopg, sans jamais coller de valeur dans une requête (%s)
- Construire un workflow n8n de bout en bout : un déclencheur planifié, un nœud Postgres, des nœuds Code en Python, un appel HTTP à Gemini, Telegram, et un repli quand Gemini ne répond pas
- Lire la forme des items de n8n et rendre ce que n8n attend
- Publier un workflow sur GitHub sans aucun secret
- Lire les limites d'une API et espacer mes appels ; distinguer une panne (503, délai dépassé) d'une erreur du modèle dans un test

**Les deux ateliers en autonomie**
- vers_postgres.py (samedi) : 35 min au lieu de 50, aucun indice ouvert, 5 conditions sur 6 du premier coup. Coincé : l'indentation (6 niveaux), faute de deux notions pas encore vues (sys.exit, une fonction qui rend un tuple)
- « Faits du jour » (dimanche) : 1 h 21 au lieu de 45 min, aucun indice du planning ouvert, mais un guidage pas à pas de Claude à partir de 12 h 15 environ. Coincé : la colonne calculée du SELECT, jamais vue ; la clé json des items ; ce que doit rendre un nœud Code ; les retours à la ligne

**Mon rythme**

| Séance | Prévu | Réel |
|---|---|---|
| Mercredi 16 décembre | 3 h | 2 h 02 |
| Samedi 19 et dimanche 20 décembre (matin) | 3 h | 2 h 55 environ, en deux parties |
| Dimanche 20 décembre | 4 h, pause comprise | 4 h 15 environ, repas compris |
| **Semaine** | **10 h** | **9 h 10 environ** |

- Ce qui prend du temps : une notion nouvelle découverte en plein atelier (la colonne calculée du SELECT) ; les données imbriquées (les items de n8n et leur clé json, le dictionnaire de listes d'Open-Meteo) ; une interface nouvelle (n8n : publier, exporter, renommer)
- Ce qui va vite : ce que je connais déjà (Telegram en 6 min au lieu de 15) ; un atelier dont toutes les notions sont vues (vers_postgres.py, 35 min au lieu de 50)
- Mes pièges, à surveiller : regarder la forme des données avant d'écrire (un étage par ligne, une variable par étage) ; relire le sujet avant d'agir ; ce que rend un nœud Code
- Trois jours entre deux séances (mercredi, puis samedi), c'est long pour garder le fil : des séances plus rapprochées ?

**Mon bilan, en français**
- Avec mes mots : « J'ai pas mal galéré aujourd'hui, mais rien d'infranchissable. Il faut que je m'adapte mieux, que je comprenne plus vite les nouveaux concepts et que je me balade plus aisément ; avec de la pratique, ça peut rentrer. »
- Ce que ça veut dire, concrètement : depuis cette semaine, mon téléphone reçoit chaque matin un brief préparé par un système que j'ai monté moi-même. Mon agenda est dans une base de données ; une automatisation la lit, calcule ma journée, demande un conseil à une IA et me l'envoie ; et le tout tient debout quand l'IA tombe en panne. C'est exactement ce qu'on appelle un workflow automatisé avec de l'IA
- Mon niveau réel : je sais écrire seul un script Python qui appelle une API, gère ses pannes et écrit dans un fichier ou dans une base. Cette semaine, j'ai ajouté trois outils d'un coup (Docker, Postgres, n8n). Ce qui me freine encore : les données imbriquées et les notions découvertes en pleine action. On ne comprend pas plus vite en forçant, mais en ayant déjà vu la forme une fois : c'est le rôle des passerelles, puis de la pratique
- À quoi ça me servira : dès la semaine 6, Claude construit et je relis. Les réflexes de cette semaine sont ceux d'un relecteur : regarder la forme des données, comparer au résultat attendu, tester la panne, vérifier qu'aucun secret ne part sur GitHub, connaître les limites d'une API. L'éclaireur l'a montré : le modèle le plus récent n'est pas le meilleur pour moi s'il ne répond pas. C'est le test qui décide, pas l'annonce

**Pour la semaine 6**
- Au programme : mon premier agent dans n8n, l'assistant courses et menus. Claude construit, je relis chaque étape, avec mes trois réflexes : ma spec en cinq lignes et un schéma avant, des tests avant le code, une relecture contre la spec avec une preuve. Semaine de Noël : si elle est chargée, le joker étale la quête 6 sur deux semaines
- Pour le planning : une passerelle avant toute notion nouvelle d'un atelier en autonomie ; plus de SQL ; un schéma de l'architecture du projet ; des séances plus rapprochées ?
- Les questions en suspens de dimanche, juste au-dessus

## Mercredi 23 décembre, semaine 6, séance 1
**L'essentiel** (à relire en premier ; écrit par Claude, à reprendre avec mes mots si je veux)
- Mon premier agent marche dans n8n, avec le vrai Gemini : workflow « Essai agent », nœud AI Agent, modèle Gemini 3.5 Flash-Lite, un outil lire_agenda qui lit Postgres, et une mémoire. Il a lu tout seul mon agenda du 24 novembre dans Postgres
- Un agent, avec mes mots : un LLM qui a accès à des outils, et qui peut donc mener des actions concrètes. La différence avec mon brief : le brief suit toujours le même chemin, l'agent choisit lui-même quel outil appeler, et quand
- Une question à l'agent coûte au moins 2 appels à Gemini dès qu'il se sert d'un outil : un pour décider, un pour répondre
- L'ordre d'une requête : SELECT (quelles colonnes), FROM (quelle table), JOIN … ON (reliée à laquelle), WHERE (quelles lignes), GROUP BY (en quels paquets), HAVING (quels paquets garder), ORDER BY (dans quel ordre). Je peux l'écrire en commençant par FROM et finir par SELECT
- WHERE trie les lignes avant de faire les paquets, HAVING trie les paquets une fois faits. Un paquet devient une seule ligne : à côté de son nom, je ne peux mettre qu'un calcul (COUNT, SUM, string_agg)
- JOIN garde seulement ce qui existe des deux côtés ; LEFT JOIN garde toute la table de gauche, avec une case vide quand il manque quelque chose à droite
- NULL veut dire « inconnu » : il n'est ni < 0 ni >= 0, et 10 + NULL donne NULL. COALESCE(valeur, 0) le remplace par 0, comme dico.get("clé", 0)
- À partir de maintenant, mon agenda vit dans la table agenda de Postgres. vers_postgres.py la vide avant de la remplir : à ne lancer que pour remettre le jeu de test à zéro

- Début : 16 h 55 · Fin : 19 h 20 environ (commit après ces notes)
- Séance 1 (3 h prévues, en deux parties enchaînées) : partie A de 16 h 55 à 18 h 02, partie B de 18 h 04 à 19 h 20. Notes écrites par Claude
- Fait :
  - Reprise : aucun brief reçu depuis lundi 21, car mon PC est éteint ou en veille à 7 h, et n8n ne rattrape pas l'heure manquée. Brief passé sur Gemini 3.5 Flash-Lite dans « Faits du jour », publié, réglé sur 8 h ; il tournera pour de bon sur le petit serveur, en semaine 10
  - Carte du projet dessinée de mémoire : tous les échanges y étaient. À corriger : Gemini et Telegram sont sur Internet, pas sur mon PC ; n8n envoie à Telegram et ne reçoit rien ; le runner est une pièce à part. Une flèche manquait sur la carte du planning (mes scripts vers Telegram) : ajoutée
  - Mot de passe faux : prédit juste (le script passe dans le except). Le message disait « Postgres injoignable » alors que Postgres répond et refuse (« password authentication failed »). Ligne 64 de vers_postgres.py : « Impossible de se connecter à Postgres », vrai dans les deux cas
  - Cours Hugging Face : qu'est-ce qu'un agent, quiz 1, les outils, le cycle Réflexion-Action-Observation
  - Passerelle « Essai agent » : d'abord sans outil (il répond qu'il n'a pas accès à mon agenda) ; puis lire_agenda, avec $1 rempli par l'agent grâce à la description « le jour demandé, au format AAAA-MM-JJ » ; puis la lecture des Logs ; puis Simple Memory
  - ingredients.sql : tables recettes (16 lignes) et garde_manger (8 lignes), et trois dîners d'essai dans agenda (40 lignes). Le fichier se relance sans erreur
  - Passerelle SQL, tout juste à la fin : ingrédients par plat (4 pour le curry, 3 pour les autres) ; ingrédients de plusieurs plats (oignons, carottes, riz), et leurs plats avec string_agg, mon idée ; 1 626 € le 30 novembre au soir (420 de départ, plus 1 206 de mouvements) ; énergie -1 le 26 et 10 le 29 ; « Saumon et riz » : 1 ligne avec JOIN, 3 avec LEFT JOIN ; argent < 0 : 18 lignes, >= 0 : 14, sur 40
- Compris :
  - Un outil : une possibilité d'action qu'on donne à l'agent. Il n'en voit que le nom, la description et la valeur à remplir, comme une fonction et son argument
  - Une observation : ce que l'outil renvoie. L'agent la lit dans la réflexion suivante, et refait un tour s'il lui reste quelque chose à faire
  - Sans mémoire, l'agent a écrit « c'est noté » pour les champignons, sans rien pouvoir noter. Un agent peut annoncer une action qu'il n'a pas faite : toujours vérifier dans la table. Simple Memory renvoie les derniers messages au modèle, elle ne lui apprend rien
  - .env : un fichier avec mes secrets, lu par mes scripts et par docker compose. .venv : le dossier des bibliothèques de mes scripts. n8n garde ses clés à part, dans ses identifiants
  - n8n lance les nœuds ; le runner exécute seulement le Python des nœuds Code, à part, par sécurité
  - « Up » dans docker compose ps ne dit pas si le PC a dormi ou s'il a été éteint : c'est la durée à côté qui le dit
  - $1 : une place vide dans la requête, comme %s dans psycopg. Rien autour, pas d'apostrophes
  - DROP TABLE IF EXISTS permet de relancer un fichier SQL, mais efface les données de la table : jamais sur agenda
  - Dans CREATE TABLE, pas de virgule après la dernière colonne. AS : la valeur d'abord, le nom ensuite. Une colonne qui existe dans deux tables s'écrit table.colonne, sinon « ambiguous »
  - INSERT 0 16 : 16 lignes ajoutées ; le 0 ne sert plus à rien. DELETE FROM … WHERE efface seulement les lignes choisies
  - psql : (END) se quitte avec q ; \pset pager off pour ne plus tomber dedans ; \q pour sortir
  - Pour une liste de courses, c'est LEFT JOIN : même si l'ingrédient n'est pas dans le garde-manger, il va falloir que je l'achète
- Temps réel (à peu près) :
  - Partie A (16 h 55 – 18 h 02) : reprise 5 min · carte et mot de passe faux 20 min · cours sur les agents 23 min · passerelle « Essai agent » 19 min
  - Partie B (18 h 04 – 19 h 20) : cours SQL, regrouper, 10 min · tables et requêtes qui regroupent 33 min · cours SQL, relier, 9 min · requêtes qui relient 13 min · notes et commit 10 min
- Écarts par rapport au planning :
  - Plus vite : la reprise, 5 min au lieu de 10 ; la passerelle « Essai agent », 19 min au lieu de 35 ; les deux moitiés du cours SQL, 19 min au lieu de 25
  - Plus long : la carte, 20 min au lieu de 15 ; la passerelle SQL, 46 min au lieu de 40
  - Le cours SQL a été coupé en deux, chaque moitié suivie de sa pratique. Pas de reprise en partie B ni de notes en fin de partie A : enchaîné
  - Total : 2 h 25 environ, pour 3 h prévues
  - Pour le planning : j'ai vraiment du mal avec le SQL (l'ordre des mots, les colonnes de mes tables, me situer dans la question). Ce qui a marché : un mini exemple à faire de tête avec deux ou trois lignes, et voir le tableau attendu avant d'écrire la requête. Prévoir un échauffement SQL avant la liste de courses en autonomie
- Réglé aujourd'hui : le mot de passe faux ; relancer agenda.sql quand la table existe déjà ; le Cinéma NULL ; garder 3.8 Flash ou passer à Flash-Lite pour le brief
- Questions et points en suspens :
  - Code d'aujourd'hui (rien d'obligatoire) :
    - vers_postgres.py, ligne 56 : quand l'assistant aura écrit dans la table, qu'est-ce qui m'empêchera de lancer ce script par erreur ?
    - agenda.py : « python agenda.py ajouter » écrit toujours dans donnees/agenda.json. Mon brief et mon assistant verront-ils ces entrées ?
    - ingredients.sql : le jour où mon garde-manger changera pour de vrai, que se passera-t-il si je relance ce fichier ?
    - ingredients.sql : si une recette comptait les oignons en g et mon garde-manger en pièces, que dirait ma requête qui relie les deux ?
    - Requête de l'énergie : le 24 novembre, Alex part en randonnée (-6). Ma requête la compterait-elle dans mon énergie à moi ?
    - Essai agent : si je demande « qu'y a-t-il cette semaine ? », combien de fois appellera-t-il lire_agenda, et combien d'appels à Gemini cela fait-il ?
    - Essai agent : combien de messages Simple Memory garde-t-elle, et qu'arrive-t-il à mes champignons dans une longue conversation ?
  - Toujours ouvertes : les questions du 20 décembre sur « Faits du jour », saisie.py et radar.py ; les facultatifs du 20 décembre ; les questions « Pour la semaine 5 » du 13 décembre, les « Pour plus tard » du 12 et le ménage du 7
