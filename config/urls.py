from django.urls import include, path

from contacts.views import healthz

urlpatterns = [
    path("healthz/", healthz, name="healthz"),
    path("", include("contacts.urls")),
]
