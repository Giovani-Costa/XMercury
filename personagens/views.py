from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse

from core.models import Personagem
from .forms import (
    AtributosForm,
    DescritoresForm,
    ImagensForm,
    PassivasForm,
    PersonagemNarrativaForm,
    PontosForm,
    TalentosForm,
)


@login_required(login_url="/login/")
def view_personagens(request):
    if request.method == "POST":
        personagem = get_object_or_404(
            Personagem,
            id=request.POST.get("id_personagem"),
            usuario=request.user,
        )
        personagem.delete()
        return redirect("personagens:listar")

    personagens = Personagem.objects.all().order_by("id")
    return render(request, "personagens/index.html", {"personagens": personagens, "user": request.user.id})


@login_required(login_url="/login/")
def novo_personagem(request):
    editando = request.GET.get("modo") == "editar"

    formularios = {
        1: (PersonagemNarrativaForm, "Informações narrativas"),
        2: (PontosForm, "Pontos"),
        3: (AtributosForm, "Atributos"),
        4: (ImagensForm, "Imagem e token"),
        5: (PassivasForm, "Passivas"),
        6: (TalentosForm, "Talentos"),
        7: (DescritoresForm, "Resistências, vulnerabilidades e imunidades"),
    }

    if editando:
        personagem = get_object_or_404(
            Personagem,
            id=request.GET.get("id_personagem"),
            usuario=request.user,
        )
        etapa = 1
        form_class = PersonagemNarrativaForm
        titulo = "Editar personagem"
        total_etapas = 1
    else:
        etapa = request.POST.get("etapa", request.GET.get("etapa", "1"))
        if etapa not in ("1", "2", "3", "4", "5", "6", "7"):
            etapa = "1"
        etapa = int(etapa)

        personagem = Personagem.objects.filter(
            id=request.session.get("personagem_em_criacao"),
            usuario=request.user,
        ).first()

        if etapa > 1 and personagem is None:
            return redirect("personagens:novo")

        form_class, titulo = formularios[etapa]
        total_etapas = len(formularios)

    if request.method == "POST":
        form = form_class(request.POST, request.FILES, instance=personagem)
        if form.is_valid():
            if not editando and etapa == 1:
                form.instance.usuario_id = request.user.id
                form.instance.volume_atual = 0
            personagem = form.save()
            if not editando and etapa == 2:
                personagem.pe_atual = personagem.pe
                personagem.hp_atual = personagem.hp
                personagem.save(update_fields=["pe_atual", "hp_atual"])

            if editando:
                return redirect("personagens:listar")
            if etapa == 1:
                request.session["personagem_em_criacao"] = personagem.id
            if etapa == total_etapas:
                request.session.pop("personagem_em_criacao", None)
                return redirect("personagens:listar")
            return redirect(reverse("personagens:novo") + f"?etapa={etapa + 1}")
    else:
        form = form_class(instance=personagem)

    return render(request, "personagens/formulario.html", {
        "form": form,
        "etapa": etapa,
        "etapa_anterior": etapa - 1,
        "total_etapas": total_etapas,
        "etapas_progresso": range(1, total_etapas + 1),
        "titulo_etapa": titulo,
        "edicao": editando,
    })
