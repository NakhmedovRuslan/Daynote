from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("diary.urls", namespace="diary")),
    path("", include("users.urls", namespace="users")),
]