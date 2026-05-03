from django.urls import path
from .views import home, summarize

urlpatterns = [
    path("", home, name="home"),
    path("summarize", summarize, name="summarize"),
]
