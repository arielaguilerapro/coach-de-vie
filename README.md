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

## Le brief du matin

Chaque matin à 8 h, n8n envoie sur Telegram le brief du jour : les entrées du jour, le reste à vivre, l'énergie et le temps libre, calculés en Python, puis un conseil rédigé par Gemini. Si Gemini ne répond pas, le brief arrive quand même, avec une phrase de repli.

```
donnees/agenda.json
   │  python vers_postgres.py
   ▼
table agenda (Postgres, dans Docker)
   │  n8n, workflow « Brief du matin », chaque jour à 8 h
   ▼
Lire l'agenda → Faits du jour → Gemini Flash → Conseil → Envoyer le brief → Telegram
```

### Mise en place

1. Installer Docker Desktop (avec WSL 2 sous Windows), puis cocher « Start Docker Desktop when you sign in to your computer » dans Settings, General : les conteneurs redémarrent avec le PC.

2. Ajouter deux lignes à `.env`, avec tes propres valeurs : des lettres, des chiffres et des tirets, par exemple générés avec `[guid]::NewGuid()` dans PowerShell.

```
POSTGRES_PASSWORD=une-longue-suite-que-tu-inventes
N8N_RUNNERS_AUTH_TOKEN=une-autre-longue-suite
```

3. Lancer Postgres, n8n et son runner Python, décrits dans `docker-compose.yml` :

```
docker compose up -d
```

`docker compose ps` doit montrer trois services « Up » : `postgres`, `n8n` et `runners`.

4. Créer la table `agenda` : ouvrir psql avec la commande ci-dessous, puis y coller le contenu de `agenda.sql`.

```
docker compose exec postgres psql -U coach coach
```

5. Remplir la table à partir de `donnees/agenda.json`, avec une ligne par jour où une entrée a lieu :

```
python vers_postgres.py
```

6. Ouvrir n8n sur http://localhost:5678 et créer le compte du propriétaire, puis :
   - importer le workflow `n8n/brief-du-matin.json` (menu « … », « Import from File ») ;
   - créer les trois identifiants : « Postgres » (Host `postgres`, Database `coach`, User `coach`, Password celui de `.env`), « Header Auth » pour Gemini (Name `x-goog-api-key`, Value ta clé Gemini) et « Telegram API » (Access Token, le jeton de ton bot) ;
   - dans le nœud « Envoyer le brief », remplacer `TON_CHAT_ID` par ton chat ID ;
   - publier : « Publish », puis « Publish » dans la fenêtre qui s'ouvre.

n8n ne rattrape pas une heure manquée : le PC doit être allumé à 8 h. L'ancienne tâche Windows « Agenda du matin » est désactivée, pour ne pas recevoir deux messages ; `python agenda.py aujourdhui` marche toujours à la main.

## Les données

L'agenda est lu dans `donnees/agenda.json`, qui n'est pas publié. Pour partir du jeu de test, copier `exemple_agenda.json` dans `donnees/agenda.json`.

Toutes les données de l'agenda sont fictives.
