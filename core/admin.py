from core.models import Campanha
from django.contrib import admin
from django import forms
from core.models import *

class PericiaForm(forms.ModelForm):
    somar = forms.MultipleChoiceField(
        choices=Atributo.choices,
        required=False,
        widget=forms.SelectMultiple(attrs={'class': 'form-select'}) # Adiciona uma classe caso queira estilizar, mas o SelectMultiple já resolve o visual no Admin
    )

    class Meta:
        model = Pericia
        fields = '__all__'

class PericiaAdmin(admin.ModelAdmin):
    form = PericiaForm

admin.site.register(Descritor)
admin.site.register(Condicao)
admin.site.register(Modificador)
admin.site.register(Pericia, PericiaAdmin)
admin.site.register(Passiva)
admin.site.register(Talento)
admin.site.register(Item)
admin.site.register(Skill)
admin.site.register(Personagem)
admin.site.register(Inventario)
admin.site.register(PersonagemSkill)
admin.site.register(PersonagemPericia)
admin.site.register(Campanha)
admin.site.register(PersonagemCampanhaUsuario)