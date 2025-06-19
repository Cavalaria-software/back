
# cavalaria/agenda/admin.py
from django.contrib import admin
from .models import Evento # 1. Importe o modelo

# 2. Registre o modelo no admin
admin.site.register(Evento)