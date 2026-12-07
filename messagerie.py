import os
import requests
from dotenv import load_dotenv

def envoyer(texte):
    if load_dotenv() is True:
        jeton = os.getenv("TELEGRAM_JETON")
        if jeton is None:
            print("Pas de jeton trouvé dans le fichier .env")
            return False
        identifiant = os.getenv("TELEGRAM_CHAT_ID")
        if identifiant is None:
            print("Pas d'identifiant trouvé dans le fichier .env")
            return False
        try:
            r = requests.get(f"https://api.telegram.org/bot{jeton}/sendMessage", timeout=10, params={"chat_id": identifiant, "text": texte})
            data = r.json()
            if data["ok"] is False:
                print(f"Il y a eu une erreur: {data['description']}\n") 
                if r.status_code == 400:
                    print("Demande incorrecte, vérifiez l'identifiant du chat ID")
                if r.status_code == 401:
                    print("Jeton API refusé")
                if r.status_code == 404:
                    print("Jeton API erroné")
                return False
            else:
                return True
        except requests.RequestException:
                print(f"Il y a eu une erreur réseau, vérifiez la connexion internet")
                return False
    else:
        print("Pas de fichier .env trouvé")
        return False
