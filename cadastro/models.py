# projeto/cavalaria/cadastro/models.py

from django.db import models
from empresas.models import Empresa
import uuid

# Função para definir o caminho do upload da imagem
def get_animal_image_path(instance, filename):
    # Salva a imagem em uma pasta com o ID do animal para garantir que seja única
    return f'animais/{instance.id}/{filename}'

class Animal(models.Model):
    # Usando TextChoices para as opções, como no seu modelo original
    class SexoChoices(models.TextChoices):
        MACHO = 'MACHO', 'Macho'
        FEMEA = 'FEMEA', 'Fêmea'

    class StatusChoices(models.TextChoices):
        ATIVO = 'ATIVO', 'Ativo'
        INATIVO = 'INATIVO', 'Inativo'
        OBITO = 'OBITO', 'Óbito'

    # --- Dados de Identificação (do seu modelo) ---
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    nome = models.CharField(max_length=100)
    data_nascimento = models.DateField()
    sexo = models.CharField(max_length=5, choices=SexoChoices.choices) # Renomeado de 'genero'
    raca = models.CharField(max_length=50)
    pelagem = models.CharField(max_length=50)
    foto_principal = models.ImageField(upload_to=get_animal_image_path, null=True, blank=True) # Renomeado de 'foto'

    # --- Linhagem (do seu modelo) ---
    # O campo 'filhotes' não é necessário aqui, pois a relação já é estabelecida
    # pelos campos 'pai' e 'mae' nos outros animais.
    pai = models.ForeignKey('self', on_delete=models.SET_NULL, related_name='descendentes_pai', null=True, blank=True)
    mae = models.ForeignKey('self', on_delete=models.SET_NULL, related_name='descendentes_mae', null=True, blank=True)
    
    # --- Finalidade e Categoria (do seu modelo) ---
    categoria = models.CharField(max_length=50, null=True, blank=True, help_text="Ex: Potro, Adulto, Matriz, Garanhão")
    finalidade = models.CharField(max_length=50, null=True, blank=True, help_text="Ex: Trabalho, Lazer, Competição, Reprodução")

    # --- Controle (do seu modelo) ---
    empresa = models.ForeignKey(
        Empresa, 
        on_delete=models.PROTECT,  # Alterado para PROTECT para evitar perda de dados
        related_name='animais'
    )
    status = models.CharField(max_length=20, choices=StatusChoices.choices, default=StatusChoices.ATIVO)
    data_cadastro = models.DateTimeField(auto_now_add=True)
    
    # Observações gerais
    observacoes = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.nome

    class Meta:
        verbose_name = "Animal"
        verbose_name_plural = "Animais"
        ordering = ['nome']