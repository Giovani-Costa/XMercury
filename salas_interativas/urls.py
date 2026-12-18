from django.urls import path
from . import views

app_name = 'salas_interativas'

urlpatterns = [
    path('forja/', views.view_forja, name='forja'),
]
