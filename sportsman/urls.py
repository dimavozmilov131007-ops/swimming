from django.urls import path
from sportsman import views

app_name = "sportsman"

urlpatterns = [
    path("schedule/", views.schedule, name="schedule"),
    path("results/", views.results, name="results"),
    path("register/", views.register, name="register"),
]
