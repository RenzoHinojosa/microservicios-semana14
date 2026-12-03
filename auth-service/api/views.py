import json, os, time
from datetime import datetime, timedelta, timezone
import jwt
from django.db import connection
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_GET, require_POST

# Per-process demo limiter. Use a shared store/API gateway for distributed rate limiting.
_attempts = {}

def _json(request):
    try: return json.loads(request.body or b"{}")
    except (json.JSONDecodeError, UnicodeDecodeError): return None

@csrf_exempt
@require_POST
def issue_token(request):
    now = time.time(); ip = request.META.get("REMOTE_ADDR", "unknown")
    recent = [t for t in _attempts.get(ip, []) if now-t < 60]
    if len(recent) >= 10:
        response = JsonResponse({"error": "rate_limit_exceeded", "detail": "Intenta de nuevo en un minuto."}, status=429)
        response["Retry-After"] = "60"
        return response
    recent.append(now); _attempts[ip] = recent
    payload = _json(request)
    if not isinstance(payload, dict): return JsonResponse({"error": "invalid_json"}, status=400)
    if payload.get("username") != os.getenv("DEMO_USERNAME", "demo") or payload.get("password") != os.getenv("DEMO_PASSWORD", "demo123"):
        return JsonResponse({"error": "invalid_credentials"}, status=401)
    secret = os.getenv("JWT_SECRET", "local-only-change-this-secret")
    ttl = max(60, int(os.getenv("JWT_TTL_SECONDS", "3600")))
    now_dt = datetime.now(timezone.utc)
    token = jwt.encode({"sub": payload["username"], "iat": now_dt, "exp": now_dt + timedelta(seconds=ttl), "iss": "auth-service", "aud": "microservices"}, secret, algorithm="HS256")
    return JsonResponse({"access_token": token, "token_type": "Bearer", "expires_in": ttl})

@require_GET
def health(request):
    try:
        with connection.cursor() as cursor: cursor.execute("SELECT 1")
        return JsonResponse({"status": "healthy", "database": "connected"})
    except Exception:
        return JsonResponse({"status": "unhealthy", "database": "unavailable"}, status=503)

@require_GET
def metrics(request):
    body = "# HELP auth_token_issuance_requests Total token endpoint requests observed by this process.\n# TYPE auth_token_issuance_requests counter\nauth_token_issuance_requests %d\n" % sum(map(len, _attempts.values()))
    return HttpResponse(body, content_type="text/plain; version=0.0.4; charset=utf-8")
