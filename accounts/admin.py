# VERSÃO FINAL E CORRIGIDA do arquivo accounts/admin.py

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User

@admin.register(User)
class UserAdmin(BaseUserAdmin):
    # Configurações do Admin
    list_display = ('email', 'name', 'perfil', 'empresa', 'is_staff', 'is_active')
    list_filter = ('perfil', 'empresa', 'is_staff', 'is_active')
    search_fields = ('email', 'name')
    ordering = ('email',)

    # Formulário para EDITAR um usuário
    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Informações Pessoais', {'fields': ('name', 'perfil', 'empresa')}),
        ('Permissões', {'fields': ('is_active', 'is_staff', 'is_superuser')}),
        ('Datas Importantes', {'fields': ('last_login',)}),
    )

    # Formulário para ADICIONAR um novo usuário
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': (
                'email', 
                'name', 
                'perfil', 
                'empresa', 
                'password1',  # <-- AQUI ESTÁ A CORREÇÃO FINAL
                'password2'
            ),
        }),
    )