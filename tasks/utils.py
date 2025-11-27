import requests
from django.conf import settings

def obtener_recursos():
    url = "http://consultas.cuc.edu.co/api/v1.0/recursos"
    headers = {
        "Authorization": f"api-key {settings.API_KEY_RECURSOS}"
    }

    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        return response.json()
    else:
        return []
