from django.urls import include, path

urlpatterns = [
    path("", include("summaryapi.urls")),
]
