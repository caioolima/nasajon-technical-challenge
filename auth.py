import requests
import json
import sys
import logging
from typing import Optional

# Setup log simplificado
logging.basicConfig(level=logging.INFO, format='%(message)s')
logger = logging.getLogger(__name__)

SUPABASE_URL = "https://mynxlubykylncinttggu.supabase.co"
SUPABASE_ANON_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Im15bnhsdWJ5a3lsbmNpbnR0Z2d1Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjUxODg2NzAsImV4cCI6MjA4MDc2NDY3MH0.Z-zqiD6_tjnF2WLU167z7jT5NzZaG72dWH0dpQW1N-Y"

# Helper de cadastro no Supabase
def perform_signup(email: str, password: str, full_name: str) -> None:
    url = f"{SUPABASE_URL}/auth/v1/signup"
    headers = {
        "Content-Type": "application/json",
        "apikey": SUPABASE_ANON_KEY
    }
    payload = {
        "email": email,
        "password": password,
        "data": {"nome": full_name}
    }
    
    try:
        response = requests.post(url, headers=headers, json=payload, timeout=10)
        logger.info(f"Status: {response.status_code}")
        print(json.dumps(response.json(), indent=2))
        logger.info("\nCheck seu e-mail pra confirmar a conta.")
    except Exception as e:
        logger.error(f"Erro no signup: {e}")

# Helper pra pegar o JWT (Access Token)
def perform_login(email: str, password: str) -> Optional[str]:
    url = f"{SUPABASE_URL}/auth/v1/token?grant_type=password"
    headers = {
        "Content-Type": "application/json",
        "apikey": SUPABASE_ANON_KEY
    }
    payload = {"email": email, "password": password}
    
    try:
        response = requests.post(url, headers=headers, json=payload, timeout=10)
        if response.status_code == 200:
            token = response.json().get("access_token")
            logger.info("\nLOGIN OK! Copie o token abaixo:")
            print(f"\n{token}\n")
            return token
        else:
            logger.error(f"Falha no login ({response.status_code}): {response.text}")
            return None
    except Exception as e:
        logger.error(f"Erro de conexão no login: {e}")
        return None

if __name__ == "__main__":
    if len(sys.argv) < 2:
        logger.info("Usage:")
        logger.info("  python3 auth.py signup <email> <senha> <nome>")
        logger.info("  python3 auth.py login <email> <senha>")
        sys.exit(1)
    
    command = sys.argv[1].lower()
    
    try:
        if command == "signup":
            perform_signup(sys.argv[2], sys.argv[3], sys.argv[4])
        elif command == "login":
            perform_login(sys.argv[2], sys.argv[3])
    except IndexError:
        logger.error("Faltam argumentos para o comando.")


