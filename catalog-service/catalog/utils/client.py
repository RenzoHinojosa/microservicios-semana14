import os, uuid, requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

def auth_session():
    retry = Retry(total=3, connect=3, read=0, backoff_factor=0.4, status_forcelist=(429, 500, 502, 503, 504), allowed_methods=frozenset(["GET"]), respect_retry_after_header=True)
    session = requests.Session()
    session.mount("http://", HTTPAdapter(max_retries=retry))
    session.mount("https://", HTTPAdapter(max_retries=retry))
    return session

def check_auth_health(request_id=None):
    rid = request_id or uuid.uuid4().hex
    url = os.getenv("AUTH_SERVICE_URL", "http://auth-service:8000").rstrip("/") + "/health/"
    try:
        response = auth_session().get(url, headers={"X-Request-ID": rid}, timeout=(1.5, 2.5))
        return response.ok
    except requests.RequestException:
        return False
