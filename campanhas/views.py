from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse

from core.models import Campanha, Personagem, PersonagemCampanhaUsuario
from .forms import CampanhaForm, EntrarCampanhaForm


@login_required(login_url="/login/")
def listar_campanhas(request):
    if request.method == "POST":
        campanha = get_object_or_404(Campanha, id=request.POST.get("id_campanha"))
        get_object_or_404(
            PersonagemCampanhaUsuario,
            campanha=campanha,
            usuario=request.user,
            mestre=True,
        )
        campanha.delete()
        return redirect("campanhas:listar")

    participacoes = PersonagemCampanhaUsuario.objects.filter(usuario=request.user)
    campanha_ids = participacoes.values_list("campanha_id", flat=True)
    campanhas_mestre = participacoes.filter(mestre=True).values_list("campanha_id", flat=True)
    campanhas = Campanha.objects.filter(id__in=campanha_ids).order_by("nome")
    return render(request, "campanhas/lista.html", {"campanhas": campanhas, "campanhas_mestre": campanhas_mestre})


@login_required(login_url="/login/")
def formulario_campanha(request):
    edicao = request.GET.get("modo") == "editar"
    campanha = None
    if edicao:
        campanha_id = request.GET.get("id_campanha")
        campanha = get_object_or_404(Campanha, id=campanha_id)
        get_object_or_404(
            PersonagemCampanhaUsuario,
            campanha=campanha,
            usuario=request.user,
            mestre=True,
        )

    if request.method == "POST":
        form = CampanhaForm(request.POST, instance=campanha)
        if form.is_valid():
            form.save()
            if not edicao:
                PersonagemCampanhaUsuario.objects.create(usuario=request.user, campanha=form.instance, personagem=None, mestre=True)
            return redirect("campanhas:listar")
    else:
        form = CampanhaForm(instance=campanha)

    return render(request, "campanhas/formulario.html", {"form": form, "edicao": edicao})

@login_required(login_url="/login/")
def buscar_campanha(request):
    termo_busca = request.GET.get('busca', '').strip('/')
    campanhas = Campanha.objects.filter(Q(nome__icontains=termo_busca) | Q(descricao__icontains=termo_busca)).order_by("nome")
    participacoes = PersonagemCampanhaUsuario.objects.filter(usuario=request.user).values_list("campanha_id", flat=True)
    return render(request, "campanhas/buscar.html", context={"campanhas": campanhas, "participacoes": participacoes, "termo": termo_busca}) 

@login_required(login_url="/login/")
def view_campanha(request):
    id_campanha = request.GET.get('id_campanha', '').strip('/')
    entrar = bool(request.GET.get('entrar', '').strip('/'))
    campanha = get_object_or_404(Campanha, id=id_campanha)
    participacoes = PersonagemCampanhaUsuario.objects.filter(campanha=id_campanha).select_related("personagem", "usuario", "campanha")
    tem_personagem = False

    for p in participacoes:
        if p.personagem is not None:
            tem_personagem = True

            if p.personagem.hp_atual > 0:
                p.personagem.hp_barra = (300 / p.personagem.hp) * p.personagem.hp_atual
            else:
                p.personagem.hp_barra = 0

            if p.personagem.pe_atual > 0:
                p.personagem.pe_barra = (300 / p.personagem.pe) * p.personagem.pe_atual
            else:
                p.personagem.pe_barra = 0
    
    return render(request, "campanhas/view.html", context={"campanha": campanha, "participacoes": participacoes, "tem_personagem": tem_personagem, "entrar": entrar}) 

@login_required
def entrar_campanha(request):
    campanha_id = request.GET.get("campanha_id") or request.POST.get("campanha_id")
    campanha = get_object_or_404(Campanha, pk=campanha_id)

    ids_ja_na_campanha = PersonagemCampanhaUsuario.objects.filter(
        campanha=campanha,
        usuario=request.user,
    ).values_list("personagem_id", flat=True)

    personagens_selecionaveis = Personagem.objects.filter(
        usuario=request.user,
    ).exclude(id__in=ids_ja_na_campanha)

    if request.method == "POST":
        form = EntrarCampanhaForm(
            request.POST,
            queryset_personagens=personagens_selecionaveis,
        )
        if form.is_valid():
            personagem_escolhido = form.cleaned_data["personagem"]
            PersonagemCampanhaUsuario.objects.get_or_create(
                campanha=campanha,
                usuario=request.user,
                personagem=personagem_escolhido,
            )
            return redirect(f"{reverse('campanhas:view')}?id_campanha={campanha.id}")
    else:
        form = EntrarCampanhaForm(queryset_personagens=personagens_selecionaveis)

    return render(request, "campanhas/entrar.html", context={"form": form, "campanha": campanha, "personagens_selecionaveis": personagens_selecionaveis})
        