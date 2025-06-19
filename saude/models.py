# projeto/cavalaria/saude/models.py

from django.db import models
from django.conf import settings
from cadastro.models import Animal
import uuid

class RegistroSaudeBase(models.Model):
    """
    Modelo Abstrato com campos comuns para todos os registros de saúde.
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    animal = models.ForeignKey(Animal, on_delete=models.CASCADE, related_name="%(class)s_registros")
    data_ocorrencia = models.DateField()
    veterinario_responsavel = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        limit_choices_to={'perfil': 'VETERINARIO'},
        related_name="%(class)s_atendimentos"
    )
    observacoes = models.TextField(blank=True, null=True)
    data_criacao = models.DateTimeField(auto_now_add=True)

    class Meta:
        abstract = True
        ordering = ['-data_ocorrencia']


class Vacina(RegistroSaudeBase):
    nome_vacina = models.CharField(max_length=100)
    dose = models.CharField(max_length=50, help_text="Ex: 1ª dose, Dose única")
    data_proxima_dose = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"Vacina {self.nome_vacina} para {self.animal.nome}"


class Exame(RegistroSaudeBase):
    nome_exame = models.CharField(max_length=100)
    tipo_exame = models.CharField(max_length=100, help_text="Ex: Exame de sangue, Raio-X")
    resultados = models.TextField()
    arquivo_anexo = models.FileField(upload_to='exames_anexos/', null=True, blank=True)

    def __str__(self):
        return f"Exame de {self.nome_exame} para {self.animal.nome}"


class Consulta(RegistroSaudeBase):
    motivo = models.CharField(max_length=255)
    diagnostico = models.TextField()
    tratamento_indicado = models.TextField()

    def __str__(self):
        return f"Consulta para {self.animal.nome} em {self.data_ocorrencia}"


class Procedimento(RegistroSaudeBase):
    nome_procedimento = models.CharField(max_length=150)
    descricao = models.TextField()

    def __str__(self):
        return f"Procedimento '{self.nome_procedimento}' em {self.animal.nome}"


class Prescricao(RegistroSaudeBase):
    medicamento = models.CharField(max_length=100)
    dosagem = models.CharField(max_length=100, help_text="Ex: 500mg, 10ml")
    frequencia = models.CharField(max_length=100, help_text="Ex: A cada 12 horas")
    duracao_dias = models.PositiveIntegerField(help_text="Duração do tratamento em dias")

    def __str__(self):
        return f"Prescrição de {self.medicamento} para {self.animal.nome}"