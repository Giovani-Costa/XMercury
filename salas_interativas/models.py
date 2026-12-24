from django.db import models


class Fornalha(models.Model):
    ativa = models.BooleanField(default=False)

    def __str__(self):
        status = "Ativa" if self.ativa else "Inativa"
        return f"Fornalha #{self.pk} ({status})"
