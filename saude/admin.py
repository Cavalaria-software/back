# projeto/cavalaria/saude/admin.py

from django.contrib import admin
from .models import Vacina, Exame, Consulta, Procedimento, Prescricao

# Para melhorar a visualização no admin
class RegistroSaudeAdmin(admin.ModelAdmin):
    list_display = ('animal', 'data_ocorrencia', 'veterinario_responsavel')
    list_filter = ('animal__nome', 'data_ocorrencia')
    search_fields = ('animal__nome', 'veterinario_responsavel__email')
    date_hierarchy = 'data_ocorrencia'
    autocomplete_fields = ['animal', 'veterinario_responsavel']

admin.site.register(Vacina, RegistroSaudeAdmin)
admin.site.register(Exame, RegistroSaudeAdmin)
admin.site.register(Consulta, RegistroSaudeAdmin)
admin.site.register(Procedimento, RegistroSaudeAdmin)
admin.site.register(Prescricao, RegistroSaudeAdmin)