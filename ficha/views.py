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
    
    for p in Pericia.objects.all():
        bonus = 0
        atributos = {'PRO': personagem.bonus_de_proficiencia,'FOR': personagem.bonus_forca, 'DES': personagem.bonus_destreza, 'CON': personagem.bonus_constituicao, 'INT': personagem.bonus_inteligencia, 'SAB': personagem.bonus_sabedoria, 'CAR': personagem.bonus_carisma}
        if p.nome in PersonagemPericia.objects.filter(personagem=id_personagem).values_list('pericia__nome', flat=True):
            for k, v in atributos.items():
                if k in list(p.somar):
                    if v > bonus:
                        bonus = v 
        personagempericia[f'p{p_cont}'] = {f'pericia': p, 'bonus': bonus}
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
