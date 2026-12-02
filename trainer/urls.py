from django.urls import path
from trainer import views

app_name = "trainer"

urlpatterns = [
    path("teams/", views.teams, name="teams"),
    path("results/", views.results, name="results"),
]
