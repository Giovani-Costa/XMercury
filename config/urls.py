from django.contrib import admin
from django.urls import include, path
from django.contrib.auth.views import LogoutView
from login.views import registro_view, CustomLoginView
from . import views
from home.views import view_home

urlpatterns = [
    path('', views.index, name='index'),
    path('admin/', admin.site.urls),
    path('ficha/', include('ficha.urls')),
    path('registro/', registro_view, name='registro'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('home/', view_home),
    path('salas_interativas/', include('salas_interativas.urls')),
    path('personagens/', include('personagens.urls')),
    path('campanhas/', include('campanhas.urls')),
]
