#!/usr/bin/env python3
import requests
import getpass
import sys

LOGIN_URL = "https://api.iseekpro.com/auth/login"

HEADERS = {
    "User-Agent": "Iseekpro-Internal-Login-Test/1.0",
    "Content-Type": "application/json",
    "Accept": "application/json"
}

TIMEOUT = 10


def check_login(email, password):
    payload = {
        "email": email,
        "password": password
    }

    try:
        response = requests.post(
            LOGIN_URL,
            json=payload,
            headers=HEADERS,
            timeout=TIMEOUT
        )

        if response.status_code == 200:
            return True, "LIVE ✅ (login válido)"

        if response.status_code in (401, 403):
            return False, "DIE ❌ (login ou senha inválidos)"

        return False, f"Erro HTTP {response.status_code}"

    except requests.exceptions.RequestException as e:
        return False, f"Erro de conexão: {e}"


def main():
    print("=== Iseekpro | Login Live Checker ===\n")

    email = input("Login / Email: ").strip()
    password = getpass.getpass("Senha: ")

    ok, msg = check_login(email, password)

    print("\nResultado:")
    print(msg)

    if ok:
        sys.exit(0)
    else:
        sys.exit(1)


if __name__ == "__main__":
    main()
