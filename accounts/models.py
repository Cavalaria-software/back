# projeto/cavalaria/accounts/models.py

from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from empresas.models import Empresa
import uuid

class UserManager(BaseUserManager):
    """
    Manager customizado para o nosso modelo de User,
    onde o email é o identificador principal.
    """
    def create_user(self, email, name, password=None, **extra_fields):
        if not email:
            raise ValueError("O campo de Email é obrigatório")
        email = self.normalize_email(email)

        user = self.model(email=email, name=name, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, name, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        
        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser must have is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser must have is_superuser=True.')

        # Superusuários não precisam pertencer a uma empresa
        extra_fields.setdefault('empresa', None)
        extra_fields.setdefault('perfil', "Gestor" )# Perfil pode ser nulo para superadmin

        return self.create_user(email, name, password, **extra_fields)

class User(AbstractBaseUser, PermissionsMixin):
    
    # Usando TextChoices para mais clareza
    class Perfil(models.TextChoices):
        GESTOR = 'GESTOR', 'Gestor'
        VETERINARIO = 'VETERINARIO', 'Veterinário'
        TREINADOR = 'TREINADOR', 'Treinador'
        CASEIRO = 'CASEIRO', 'Caseiro'

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    email = models.EmailField(unique=True, help_text="Email será usado para o login.")
    name = models.CharField(max_length=255, verbose_name="Nome completo")
    
    # Renomeado para 'perfil' para manter consistência, mas usando suas choices
    perfil = models.CharField(
        max_length=200, 
        choices=Perfil.choices, 
        null=True, # Permitir nulo para superusuários
        blank=True
    )
    
    # Usando on_delete=PROTECT para segurança
    empresa = models.ForeignKey(
        Empresa, 
        on_delete=models.PROTECT, 
        related_name='usuarios', 
        null=True, 
        blank=True,
        help_text="Empresa à qual o usuário pertence."
    )
    
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    # O campo is_superuser já é fornecido por PermissionsMixin, então não precisa ser redefinido

    objects = UserManager()

    # Define o campo de login
    USERNAME_FIELD = 'email'
    # Campos requeridos ao criar um usuário via createsuperuser
    REQUIRED_FIELDS = ['name']
    
    def __str__(self):
        return self.email
    
    class Meta:
        verbose_name = 'Usuário'
        verbose_name_plural = 'Usuários'