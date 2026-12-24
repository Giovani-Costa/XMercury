from core.models import Skill
from core.models import PersonagemSkill
from core.models import PersonagemPericia
from django.shortcuts import render, get_object_or_404
from django.utils.safestring import mark_safe
from core.models import *


def index(request):
    id_personagem = request.GET.get('id_personagem', '').strip('/')
    personagem = get_object_or_404(Personagem, id=id_personagem)
    velocimentro_comprimento = 125.66
    hp_proporcao = personagem.hp_atual / personagem.hp
    pe_proporcao = personagem.pe_atual / personagem.pe
    personagempericia = {}
    p_cont = 1
    personagemskills = {}
    s_cont = 1
    
    niveis_pericias = dict(
        PersonagemPericia.objects.filter(personagem=personagem).values_list('pericia_id', 'nivel')
    )
    atributos = {
        'FOR': personagem.bonus_forca,
        'DES': personagem.bonus_destreza,
        'CON': personagem.bonus_constituicao,
        'INT': personagem.bonus_inteligencia,
        'SAB': personagem.bonus_sabedoria,
        'CAR': personagem.bonus_carisma,
    }

    for p in Pericia.objects.all():
        bonus = 0
        nivel = niveis_pericias.get(p.id)
        if nivel is not None:
            valores_pericia = [v for k, v in atributos.items() if k in list(p.somar)]
            valores_positivos = [v for v in valores_pericia if v > 0]
            proficiencia = personagem.bonus_de_proficiencia

            if nivel == 1:
                bonus = max(valores_pericia) if valores_pericia else 0
            elif nivel == 2:
                maior_atributo = max(valores_pericia) if valores_pericia else 0
                bonus = max(proficiencia, maior_atributo)
            elif nivel == 3:
                menor_positivo = min(valores_positivos) if valores_positivos else 0
                bonus = proficiencia + menor_positivo
            elif nivel == 4:
                maior_positivo = max(valores_positivos) if valores_positivos else 0
                bonus = proficiencia + maior_positivo

        personagempericia[f'p{p_cont}'] = {'pericia': p, 'bonus': bonus}
        p_cont += 1

    for s in PersonagemSkill.objects.filter(personagem=id_personagem):
        carga = None
        if s.carga != '':
            carga = s.carga
        personagemskills[f's{s_cont}'] = {f'skill': Skill.objects.filter(id=s.skill_id).first(), 'carga': carga, 'modifcadores': None}
        s_cont += 1

    html_pontos_de_sombra = ""
    for i in range(personagem.pontos_de_sombra):
        html_pontos_de_sombra += "<div class='pontos-de-sombra-ponto-preenchido'></div>\n"
    for i in range(5 - personagem.pontos_de_sombra):
        html_pontos_de_sombra += "<div class='pontos-de-sombra-ponto-negativo'></div>\n"

    return render(request, 'ficha/index.html', context={
        'usuario': request.user,
        'personagem': personagem,
        'pontos_de_sombra': mark_safe(html_pontos_de_sombra),
        'personagempericia': personagempericia,
        'hp_velocimetro_deslocamento': velocimentro_comprimento * (1 - hp_proporcao),
        'hp_velocimetro_rotacao': -180 + 180 * hp_proporcao,
        'pe_velocimetro_deslocamento': velocimentro_comprimento * (1 - pe_proporcao),
        'pe_velocimetro_rotacao': -180 + 180 * pe_proporcao,
        'personagemskills': personagemskills
    })
