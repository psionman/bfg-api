# config/urls.py
"""config URL Configuration."""

from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("bfg_api.urls")),
    path("api-auth/", include("rest_framework.urls")),
]
