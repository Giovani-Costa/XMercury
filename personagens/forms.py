from django import forms

from core.models import Personagem


class PersonagemNarrativaForm(forms.ModelForm):
    class Meta:
        model = Personagem
        fields = ["nome", "apelido", "legado", "classe", "trilha", "heranca", "melancolia"]
        widgets = {"melancolia": forms.Textarea(attrs={"rows": 4})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for campo in self.fields.values():
            campo.widget.attrs["class"] = "campo-formulario"


class PontosForm(forms.ModelForm):
    class Meta:
        model = Personagem
        fields = [
            "catarse", "pe", "hp", "hp_tipo", "reducao_de_dano",
            "bonus_de_proficiencia", "pontos_de_sombra", "limite_volume", "saldo",
        ]
        labels = {
            "pe": "PE",
            "hp": "HP",
            "hp_tipo": "Tipo de HP",
            "reducao_de_dano": "Redução de dano",
            "bonus_de_proficiencia": "Bônus de proficiência",
            "pontos_de_sombra": "Pontos de sombra",
            "limite_volume": "Limite de peso",
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for campo in self.fields.values():
            campo.widget.attrs["class"] = "campo-formulario"


class AtributosForm(forms.ModelForm):
    class Meta:
        model = Personagem
        fields = [
            "protecao_forca", "bonus_forca", "protecao_destreza", "bonus_destreza",
            "protecao_constituicao", "bonus_constituicao", "protecao_inteligencia",
            "bonus_inteligencia", "protecao_sabedoria", "bonus_sabedoria",
            "protecao_carisma", "bonus_carisma",
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for campo in self.fields.values():
            campo.widget.attrs["class"] = "campo-formulario"


class ImagensForm(forms.ModelForm):
    class Meta:
        model = Personagem
        fields = ["imagem", "token"]
        labels = {"imagem": "Imagem", "token": "Token"}
        widgets = {
            "imagem": forms.ClearableFileInput(attrs={"class": "campo-formulario"}),
            "token": forms.ClearableFileInput(attrs={"class": "campo-formulario"}),
        }


class PassivasForm(forms.ModelForm):
    class Meta:
        model = Personagem
        fields = ["passivas"]
        widgets = {"passivas": forms.SelectMultiple(attrs={"class": "campo-formulario"})}


class TalentosForm(forms.ModelForm):
    class Meta:
        model = Personagem
        fields = ["talentos"]
        widgets = {"talentos": forms.SelectMultiple(attrs={"class": "campo-formulario"})}


class DescritoresForm(forms.ModelForm):
    class Meta:
        model = Personagem
        fields = ["resistencias", "vulnerabilidades", "imunidades"]
        widgets = {
            "resistencias": forms.SelectMultiple(attrs={"class": "campo-formulario"}),
            "vulnerabilidades": forms.SelectMultiple(attrs={"class": "campo-formulario"}),
            "imunidades": forms.SelectMultiple(attrs={"class": "campo-formulario"}),
        }


