# projeto/cavalaria/cadastro/admin.py

from django.contrib import admin
from .models import Animal

# Criamos uma classe de Admin para o Animal
class AnimalAdmin(admin.ModelAdmin):
    # Definimos os campos que a busca do admin irá procurar
    search_fields = ['nome', 'raca', 'pelagem']
    list_display = ('nome', 'raca', 'sexo', 'status')
    list_filter = ('raca', 'sexo', 'status')

# Registramos o Animal com sua nova configuração de admin
admin.site.register(Animal, AnimalAdmin)