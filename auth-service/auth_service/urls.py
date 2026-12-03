from django.urls import path
from api.views import health, issue_token, metrics
urlpatterns = [path("health/", health), path("metrics/", metrics), path("api/auth/token/", issue_token)]
