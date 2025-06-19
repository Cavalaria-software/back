# projeto/cavalaria/agenda/models.py

from django.db import models
from django.conf import settings
from empresas.models import Empresa
from cadastro.models import Animal
import uuid

class Evento(models.Model):


    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    empresa = models.ForeignKey(Empresa, on_delete=models.CASCADE, related_name='eventos')
    titulo = models.CharField(max_length=200)
    descricao = models.TextField(blank=True, null=True)
    data_inicio = models.DateTimeField()
    data_fim = models.DateTimeField(null=True, blank=True)
    hora_inicio = models.TimeField()
    hora_fim = models.TimeField(null=True, blank=True)
    local = models.CharField(max_length=255, blank=True, null=True)
    
    tipo_evento = models.CharField(
        max_length=20,)

    # Opcional: associar o evento a um animal específico
    animal_relacionado = models.ForeignKey(
        Animal,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='eventos'
    )
    
    criado_por = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name='eventos_criados'
    )
    data_criacao = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.titulo} - {self.data_inicio.strftime('%d/%m/%Y')}"

    class Meta:
        ordering = ['data_inicio']
        verbose_name = "Evento"
        verbose_name_plural = "Eventos"