from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("", include("archiv.urls", namespace="archiv")),
    path("admin/", admin.site.urls),
    path("browsing", include("browsing.urls", namespace="browsing")),
]
