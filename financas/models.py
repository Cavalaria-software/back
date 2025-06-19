# projeto/cavalaria/financas/models.py

from django.db import models
from django.conf import settings
from empresas.models import Empresa
import uuid

class Categoria(models.Model):
    class TipoCategoria(models.TextChoices):
        RECEITA = 'RECEITA', 'Receita'
        DESPESA = 'DESPESA', 'Despesa'
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    empresa = models.ForeignKey(Empresa, on_delete=models.CASCADE, related_name='categorias_financeiras')
    nome = models.CharField(max_length=100)
    tipo = models.CharField(max_length=7, choices=TipoCategoria.choices, default=TipoCategoria.DESPESA)

    class Meta:
        # Garante que não haja categorias com o mesmo nome na mesma empresa
        unique_together = ('empresa', 'nome')
        verbose_name = "Categoria Financeira"
        verbose_name_plural = "Categorias Financeiras"


class Lancamento(models.Model):
    class TipoLancamento(models.TextChoices):
        RECEITA = 'RECEITA', 'Receita'
        DESPESA = 'DESPESA', 'Despesa'

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    empresa = models.ForeignKey(Empresa, on_delete=models.CASCADE, related_name='lancamentos')
    categoria = models.ForeignKey(Categoria, on_delete=models.PROTECT, related_name='lancamentos')
    
    descricao = models.CharField(max_length=255)
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    data_lancamento = models.DateField()
    # Linha corrigida com o valor padrão
    tipo = models.CharField(max_length=7, choices=TipoLancamento.choices, default=TipoLancamento.DESPESA)

    criado_por = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name='lancamentos_criados'
    )
    data_criacao = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.descricao} - R$ {self.valor}"

    class Meta:
        ordering = ['-data_lancamento']
        verbose_name = "Lançamento"
        verbose_name_plural = "Lançamentos"