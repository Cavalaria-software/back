# cavalaria/treino/admin.py
from django.contrib import admin
from .models import PlanoTreino, SessaoTreino # 1. Importe os modelos

# 2. Registre os modelos no admin
admin.site.register(PlanoTreino)
admin.site.register(SessaoTreino)