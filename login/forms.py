from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class cadastroForm(UserCreationForm):
    first_name = forms.CharField(required=True, label="Nome")

    class Meta:
        model = User
        fields = ['username', 'first_name']
