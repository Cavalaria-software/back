from django.contrib import admin
from .models import Empresa  # 1. Importe o modelo 'Empresa'

# Register your models here.
admin.site.register(Empresa) # 2. Registre o modelo no site de admin