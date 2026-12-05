import os
import requests
from dotenv import load_dotenv

def envoyer(texte):
    if load_dotenv() is True:
        jeton = os.getenv("TELEGRAM_JETON")
        id = os.getenv("TELEGRAM_CHAT_ID")
        try:
            r = requests.get(f"https://api.telegram.org/bot{jeton}/sendMessage", timeout=10, params={"chat_id": id, "text": texte})
            data = r.json()
            if data["ok"] is False:
                print(f"Il y a eu une erreur: {data['description']}") 
                return False
            else:
                return True
        except requests.RequestException as err:
            print(f"Il y a eu une erreur")
            return False
    else:
        print("Pas de fichier .env trouvé")
        return False
