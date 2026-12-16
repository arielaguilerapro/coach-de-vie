# Coach de vie

Un agenda en Python qui affiche la semaine, calcule le reste à vivre et l'énergie de chaque personne, envoie l'agenda du jour sur Telegram, et comprend une phrase comme « dentiste jeudi 15 h » grâce à Gemini. C'est le premier projet de mon apprentissage de l'IA et de l'automatisation.

## Installation

1. Créer l'environnement virtuel, puis l'activer (Windows, PowerShell) :

```
python -m venv .venv
.venv\Scripts\activate
```

2. Installer les bibliothèques listées dans `requirements.txt` :

```
pip install -r requirements.txt
```

3. Créer un fichier `.env` à la racine du projet, avec le jeton de ton bot Telegram, l'identifiant de ta conversation et ta clé Gemini, créée sur [aistudio.google.com/apikey](https://aistudio.google.com/apikey) :

```
TELEGRAM_JETON=ton_jeton_ici
TELEGRAM_CHAT_ID=ton_chat_id_ici
GEMINI_API_KEY=ta_cle_gemini
```

Ce fichier contient un secret : il est ignoré par git (voir `.gitignore`) et ne doit jamais être publié.

## Lancer le projet

```
python agenda.py
```
Affiche la semaine de test, du 23 au 29 novembre 2026.

```
python agenda.py aujourdhui
```
Envoie sur Telegram l'agenda du jour, le reste à vivre et l'énergie prévue.

```
python agenda.py jour 2026-11-24
```
Envoie le message d'un jour choisi, écrit au format AAAA-MM-JJ.

```
python agenda.py ajouter "dentiste 15 h samedi prochain"
```
Ajoute à l'agenda l'entrée décrite par la phrase : Gemini en tire le type, le jour, l'heure, la personne et les ressources, et le coût de l'appel s'affiche. Si Gemini ne répond pas, le script pose les questions une par une.

```
python radar.py
```
Teste la fiabilité de l'analyse sur les phrases de `radar.json` : chaque phrase est comparée à l'entrée attendue, le détail est écrit dans `radar.csv`, et le taux de réussite s'affiche.

## Chaque matin

Une tâche du Planificateur de tâches de Windows lance `agenda.py aujourdhui` chaque matin, avec le Python de `.venv` et le dossier du projet comme dossier de départ. L'agenda du jour arrive ainsi sur Telegram sans rien lancer.

## Les données

L'agenda est lu dans `donnees/agenda.json`, qui n'est pas publié. Pour partir du jeu de test, copier `exemple_agenda.json` dans `donnees/agenda.json`.

Toutes les données de l'agenda sont fictives.
