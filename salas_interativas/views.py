import json

from django.contrib.auth.decorators import login_required
from django.http import Http404, JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_POST

from core.models import Personagem

# pyrefly: ignore[missing-import]
from .models import Fornalha

SOM_COOKIE_NAME = "salas_som_ativo"
SOM_COOKIE_MAX_AGE = 60 * 60 * 24 * 365

SALAS_TEMPLATES = {
    "forja": "salas_interativas/forja.html",
    "fornalha": "salas_interativas/fornalha.html",
}


@login_required(login_url="/login/")
def sala_interativa(request):
    sala = request.GET.get("sala")
    template = SALAS_TEMPLATES.get(sala)
    if not template:
        raise Http404("Sala não encontrada.")

    personagem = Personagem.objects.filter(personagemcampanhausuario__usuario_id=request.user.id, personagemcampanhausuario__campanha_id=1).first()
    som_ativo = request.COOKIES.get(SOM_COOKIE_NAME) == "true"

    context = {
        "personagem": personagem,
        "som_ativo": som_ativo,
    }
    if sala == "fornalha":
        context["fornalha"] = Fornalha.objects.first()

    return render(request, template, context)


@require_POST
@login_required(login_url="/login/")
def atualizar_som_cookie(request):
    try:
        dados = json.loads(request.body or "{}")
        ativo = bool(dados.get("ativo", False))
    except (ValueError, TypeError):
        ativo = False

    response = JsonResponse({"som_ativo": ativo})
    response.set_cookie(
        SOM_COOKIE_NAME,
        "true" if ativo else "false",
        max_age=SOM_COOKIE_MAX_AGE,
        samesite="Lax",
    )
    return response
