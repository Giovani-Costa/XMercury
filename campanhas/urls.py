from django.urls import path

from . import views

app_name = "campanhas"

urlpatterns = [
    path("", views.listar_campanhas, name="listar"),
    path("nova/", views.formulario_campanha, name="nova"),
    path("buscar/", views.buscar_campanha, name="buscar"),
    path("view/", views.view_campanha, name="view"),
    path("entrar/", views.entrar_campanha, name="entrar"),
]
