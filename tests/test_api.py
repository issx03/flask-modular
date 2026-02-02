import pytest
import requests

# URL base del servicio (asumiendo ejecución local o docker)
BASE_URL = "http://localhost:8080/api"

def test_ping():
    try:
        r = requests.get(f"{BASE_URL}/ping")
        assert r.status_code == 200
        assert r.json() == {"response": "pong"}
    except requests.exceptions.ConnectionError:
        pytest.fail("No se pudo conectar al servicio. Asegúrate de que Docker está corriendo.")