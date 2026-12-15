from django import forms

from core.models import Campanha, Personagem, PersonagemCampanhaUsuario


class CampanhaForm(forms.ModelForm):
    class Meta:
        model = Campanha
        fields = ["nome", "descricao"]
        labels = {
            "nome": "Nome da campanha",
            "descricao": "Descrição",
        }
        widgets = {
            "nome": forms.TextInput(
                attrs={"class": "campo-formulario"}
            ),
            "descricao": forms.Textarea(
                attrs={
                    "class": "campo-formulario",
                    "rows": 6,
                }
            ),
        }

class EntrarCampanhaForm(forms.Form):
    personagem = forms.ModelChoiceField(
        queryset=Personagem.objects.none(),
        label="Escolha seu personagem",
        empty_label="Selecione um personagem",
        widget=forms.Select(attrs={"class": "form-select"}),
    )

    def __init__(self, *args, queryset_personagens=None, **kwargs):
        super().__init__(*args, **kwargs)
        if queryset_personagens is not None:
            self.fields["personagem"].queryset = queryset_personagens