# cavalaria/relatorios/urls.py

from django.urls import path
from .views import GerarRelatorioAnimalView

urlpatterns = [
    path('animal/<int:animal_id>/', GerarRelatorioAnimalView.as_view(), name='gerar-relatorio-animal'),
]