#!/usr/bin/env python3
"""Ejemplo cliente: solicita JWT y consulta catálogo protegido."""
import json, os, sys, uuid, requests
BASE_AUTH = os.getenv("AUTH_URL", "http://localhost:8001")
BASE_CATALOG = os.getenv("CATALOG_URL", "http://localhost:8002")
request_id = uuid.uuid4().hex
try:
    auth = requests.post(BASE_AUTH + "/api/auth/token/", json={"username": os.getenv("DEMO_USERNAME", "demo"), "password": os.getenv("DEMO_PASSWORD", "demo123")}, headers={"X-Request-ID": request_id}, timeout=(2, 5))
    if auth.status_code == 429: raise SystemExit("Auth rate limit (429); respeta Retry-After.")
    auth.raise_for_status()
    token = auth.json()["access_token"]
    response = requests.get(BASE_CATALOG + "/api/catalog/products/", headers={"Authorization": "Bearer " + token, "X-Request-ID": request_id}, timeout=(2, 5))
    if response.status_code == 401: raise SystemExit("Token rechazado (401); solicita uno nuevo.")
    if response.status_code == 503: raise SystemExit("Servicio no disponible (503); reintenta luego.")
    response.raise_for_status()
    print(json.dumps(response.json(), indent=2, ensure_ascii=False))
except requests.Timeout:
    raise SystemExit("Tiempo de espera agotado; comprueba servicios y puertos.")
except requests.ConnectionError:
    raise SystemExit("No se pudo conectar; inicia el entorno con Docker Compose.")
