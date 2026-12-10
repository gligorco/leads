from django.contrib import admin
from django.urls import include, path
from crm.views import dashboard, healthz, readyz

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", dashboard, name="dashboard"),
    path("healthz", healthz, name="healthz"),
    path("readyz", readyz, name="readyz"),
]
