from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import Inventario

@receiver(post_save, sender=Inventario)
def atualizar_volume_atual(sender, instance, created, **kwargs):
    if created:
        personagem = instance.personagem
        personagem.volume_atual += instance.item.volume * instance.quantidade
        personagem.save(update_fields=["volume_atual"])

