from django.db import connection
from django.db.utils import DatabaseError
from django.http import JsonResponse
from django.shortcuts import render
from django.utils import timezone


def dashboard(request):
    return render(request, "crm/dashboard.html", {"now": timezone.localtime()})


def healthz(request):
    """Liveness: process can serve HTTP; intentionally does not depend on DB."""
    return JsonResponse({"status": "ok", "service": "ic-crm"})


def readyz(request):
    """Readiness: report ready only when configured database accepts a query."""
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            cursor.fetchone()
    except DatabaseError:
        return JsonResponse({"status": "not_ready", "database": "unavailable"}, status=503)
    return JsonResponse({"status": "ready", "database": "ok"})
