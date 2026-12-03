import json, os, uuid
import jwt
from django.http import JsonResponse
from django.utils.deprecation import MiddlewareMixin

class RequestIDMiddleware:
    def __init__(self, get_response): self.get_response = get_response
    def __call__(self, request):
        request.request_id = request.headers.get("X-Request-ID", "")[:128] or uuid.uuid4().hex
        response = self.get_response(request)
        response["X-Request-ID"] = request.request_id
        return response

class JWTAuthMiddleware(MiddlewareMixin):
    def process_request(self, request):
        if request.path.startswith(("/health/", "/metrics/")): return None
        if not request.path.startswith("/api/catalog/"): return None
        header = request.headers.get("Authorization", "")
        if not header.startswith("Bearer "):
            return JsonResponse({"error": "token_missing"}, status=401)
        try:
            claims = jwt.decode(header[7:], os.getenv("JWT_SECRET", "local-only-change-this-secret"), algorithms=["HS256"], audience="microservices", issuer="auth-service")
            request.user_id = claims["sub"]
        except jwt.ExpiredSignatureError:
            return JsonResponse({"error": "token_expired"}, status=401)
        except (jwt.InvalidTokenError, KeyError):
            return JsonResponse({"error": "invalid_token"}, status=401)
        return None
