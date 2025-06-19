# projeto/cavalaria/saude/urls.py

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    VacinaViewSet, ExameViewSet, ConsultaViewSet, ProcedimentoViewSet,
    PrescricaoViewSet, HistoricoAnimalView
)

router = DefaultRouter()
router.register(r'vacinas', VacinaViewSet, basename='vacina')
router.register(r'exames', ExameViewSet, basename='exame')
router.register(r'consultas', ConsultaViewSet, basename='consulta')
router.register(r'procedimentos', ProcedimentoViewSet, basename='procedimento')
router.register(r'prescricoes', PrescricaoViewSet, basename='prescricao')

urlpatterns = [
    # Ex: /api/v1/saude/historico/<animal_id>/
    path('historico/<uuid:id>/', HistoricoAnimalView.as_view(), name='historico-animal-detalhe'),
    
    # Inclui todas as rotas do router
    # Ex: /api/v1/saude/vacinas/
    path('', include(router.urls)),
]