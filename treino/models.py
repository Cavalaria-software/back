# projeto/cavalaria/treino/models.py

from django.db import models
from django.conf import settings
from cadastro.models import Animal
import uuid

class PlanoTreino(models.Model):
    class StatusPlano(models.TextChoices):
        PLANEJADO = 'PLANEJADO', 'Planejado'
        EM_ANDAMENTO = 'EM_ANDAMENTO', 'Em Andamento'
        CONCLUIDO = 'CONCLUIDO', 'Concluído'
        CANCELADO = 'CANCELADO', 'Cancelado'

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    animal = models.ForeignKey(Animal, on_delete=models.CASCADE, related_name='planos_treino')
    treinador_responsavel = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        limit_choices_to={'perfil': 'TREINADOR'}
    )
    objetivo = models.CharField(max_length=255)
    data_inicio = models.DateField()
    data_fim_prevista = models.DateField()
    status = models.CharField(max_length=20, choices=StatusPlano.choices, default=StatusPlano.PLANEJADO)
    observacoes_gerais = models.TextField(blank=True, null=True)
    data_criacao = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Plano de Treino para {self.animal.nome} - {self.objetivo}"
    
    class Meta:
        ordering = ['-data_inicio']


class SessaoTreino(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    plano_treino = models.ForeignKey(PlanoTreino, on_delete=models.CASCADE, related_name='sessoes')
    data_sessao = models.DateField()
    duracao_minutos = models.PositiveIntegerField(help_text="Duração da sessão em minutos")
    tipo_exercicio = models.CharField(max_length=100, help_text="Ex: Esteira, Pista, Redondel")
    desempenho = models.TextField(blank=True, null=True, help_text="Notas sobre o desempenho do animal na sessão")
    observacoes_treinador = models.TextField(blank=True, null=True, help_text="Observações gerais do treinador")
    data_criacao = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Sessão em {self.data_sessao} para o plano '{self.plano_treino.objetivo}'"

    class Meta:
        ordering = ['-data_sessao']