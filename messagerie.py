import os
import requests
from dotenv import load_dotenv

def envoyer(texte):
    if load_dotenv() is True:
        jeton = os.getenv("TELEGRAM_JETON")
        identifiant = os.getenv("TELEGRAM_CHAT_ID")
        try:
            r = requests.get(f"https://api.telegram.org/bot{jeton}/sendMessage", timeout=10, params={"chat_id": identifiant, "text": texte})
            data = r.json()
            if data["ok"] is False:
                print(f"Il y a eu une erreur: {data['description']}\n") 
                if r.status_code == 400:
                    print("Demande incorrecte, vérifiez l'identifiant du chat ID")
                if r.status_code == 401:
                    print("Jeton API refusé")
                return False
            else:
                return True
        except requests.RequestException:
                print(f"Il y a eu une erreur réseau, vérifiez la connexion internet")
                return False
    else:
        print("Pas de fichier .env trouvé")
        return False
