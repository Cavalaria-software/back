# projeto/cavalaria/financas/admin.py

from django.contrib import admin
# CORREÇÃO: Importando os modelos corretos: Categoria e Lancamento
from .models import Categoria, Lancamento

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nome', 'tipo', 'empresa')
    list_filter = ('tipo', 'empresa')
    search_fields = ('nome',)

@admin.register(Lancamento)
class LancamentoAdmin(admin.ModelAdmin):
    list_display = ('descricao', 'valor', 'categoria', 'data_lancamento', 'empresa')
    list_filter = ('tipo', 'data_lancamento', 'empresa', 'categoria')
    search_fields = ('descricao',)
    date_hierarchy = 'data_lancamento'