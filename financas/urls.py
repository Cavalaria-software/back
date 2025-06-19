# projeto/cavalaria/financas/urls.py

from django.urls import path, include
from rest_framework.routers import DefaultRouter
# --- CORREÇÃO APLICADA AQUI --- (Importando a view renomeada)
from .views import CategoriaViewSet, LancamentoViewSet, ResumoFinanceiroView

router = DefaultRouter()
router.register(r'categorias', CategoriaViewSet, basename='categoria')
router.register(r'lancamentos', LancamentoViewSet, basename='lancamento')

urlpatterns = [
    # --- CORREÇÃO APLICADA AQUI --- (Ajustando a rota para 'resumo/')
    path('resumo/', ResumoFinanceiroView.as_view(), name='resumo-financeiro'),
    
    path('', include(router.urls)),
]