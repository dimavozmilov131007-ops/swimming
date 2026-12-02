from django.urls import path
from building import views

app_name = "building"

urlpatterns = [
    path("venues/", views.venues, name="venues"),
    path("protocol/", views.protocol, name="protocol"),
    path("corpus/create/", views.create_corpus, name="create_corpus"),
    path("swim/create/", views.create_swim, name="create_swim"),
]
