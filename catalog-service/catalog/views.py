from django.db import connection
from django.http import JsonResponse, HttpResponse
from django.views.decorators.http import require_GET
from .models import Product
from .utils.client import check_auth_health

@require_GET
def products(request):
    qs = Product.objects.filter(active=True).order_by("id")
    term = request.GET.get("q", "").strip()
    if term: qs = qs.filter(name__icontains=term)
    items = [{"id": p.id, "name": p.name, "description": p.description, "price": str(p.price)} for p in qs[:100]]
    return JsonResponse({"items": items, "count": len(items), "request_id": request.request_id})

@require_GET
def health(request):
    try:
        with connection.cursor() as cursor: cursor.execute("SELECT 1")
    except Exception:
        return JsonResponse({"status": "unhealthy", "database": "unavailable"}, status=503)
    auth_ok = check_auth_health(request.request_id)
    if not auth_ok: return JsonResponse({"status": "degraded", "database": "connected", "auth_service": "unavailable"}, status=503)
    return JsonResponse({"status": "healthy", "database": "connected", "auth_service": "connected"})

@require_GET
def metrics(request):
    count = Product.objects.filter(active=True).count()
    body = "# HELP catalog_active_products Number of active products.\n# TYPE catalog_active_products gauge\ncatalog_active_products %d\n" % count
    return HttpResponse(body, content_type="text/plain; version=0.0.4; charset=utf-8")
