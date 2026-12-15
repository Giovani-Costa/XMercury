from django.urls import path

from . import views

app_name = "personagens"

urlpatterns = [
    path("", views.view_personagens, name="listar"),
    path("novo/", views.novo_personagem, name="novo"),
]
