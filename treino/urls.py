# projeto/cavalaria/treino/urls.py

from django.urls import path, include
from rest_framework_nested import routers
from .views import PlanoTreinoViewSet, SessaoTreinoViewSet

# Router principal para /planos/
router = routers.SimpleRouter()
router.register(r'planos', PlanoTreinoViewSet, basename='plano-treino')

# Router aninhado para /planos/{plano_pk}/sessoes/
planos_router = routers.NestedSimpleRouter(router, r'planos', lookup='plano')
planos_router.register(r'sessoes', SessaoTreinoViewSet, basename='sessao-treino')

urlpatterns = [
    path('', include(router.urls)),
    path('', include(planos_router.urls)),
]

# Isso irá gerar URLs como:
# /api/v1/treino/planos/
# /api/v1/treino/planos/{plano_id}/
# /api/v1/treino/planos/{plano_id}/sessoes/
# /api/v1/treino/planos/{plano_id}/sessoes/{sessao_id}/