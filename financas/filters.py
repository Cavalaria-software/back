# projeto/cavalaria/financas/filters.py

import django_filters
from .models import Lancamento

class LancamentoFilter(django_filters.FilterSet):
    """
    Define os filtros disponíveis para a listagem de lançamentos.
    """
    # Filtro para um intervalo de datas
    data_inicio = django_filters.DateFilter(field_name='data_lancamento', lookup_expr='gte')
    data_fim = django_filters.DateFilter(field_name='data_lancamento', lookup_expr='lte')

    class Meta:
        model = Lancamento
        fields = {
            'tipo': ['exact'],
            'categoria': ['exact'],
        }