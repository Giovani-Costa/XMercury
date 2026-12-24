from django.db.models import F, Sum
from django.db.models.signals import post_delete, post_save, pre_save
from django.dispatch import receiver

from .models import Inventario, Personagem


def _recalcular_volume_atual(personagem: Personagem) -> None:
    """Recalcula e persiste o volume_atual do personagem com base no seu inventário."""
    total = (Inventario.objects.filter(personagem=personagem).aggregate(total=Sum(F("item__volume") * F("quantidade")))["total"] or 0)
    personagem.volume_atual = total
    personagem.save(update_fields=["volume_atual"])


@receiver(pre_save, sender=Inventario)
def guardar_personagem_anterior(sender, instance, **kwargs):
    """Armazena o personagem anterior antes da atualização do Inventario."""
    if instance.pk:
        instance._personagem_anterior_id = (Inventario.objects.filter(pk=instance.pk).values_list("personagem_id", flat=True).first())

@receiver(post_save, sender=Inventario)
def atualizar_volume_atual(sender, instance, **kwargs):
    """Atualiza o volume_atual do personagem ao criar ou atualizar um item no inventário."""
    _recalcular_volume_atual(instance.personagem)
    personagem_anterior_id = getattr(instance, "_personagem_anterior_id", None)
    if personagem_anterior_id and personagem_anterior_id != instance.personagem_id:
        personagem_anterior = Personagem.objects.filter(pk=personagem_anterior_id).first()
        if personagem_anterior:
            _recalcular_volume_atual(personagem_anterior)

@receiver(post_delete, sender=Inventario)
def remover_volume_atual(sender, instance, **kwargs):
    """Atualiza o volume_atual do personagem ao remover um item do inventário."""
    if Personagem.objects.filter(pk=instance.personagem_id).exists():
        _recalcular_volume_atual(instance.personagem)