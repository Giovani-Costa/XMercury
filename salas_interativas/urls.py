from django.urls import path
from . import views

app_name = 'salas_interativas'

urlpatterns = [
    path('', views.sala_interativa, name='sala'),
    path('som/', views.atualizar_som_cookie, name='atualizar_som'),
]
