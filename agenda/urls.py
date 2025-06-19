# projeto/cavalaria/agenda/urls.py

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import EventoViewSet

router = DefaultRouter()
router.register(r'eventos', EventoViewSet, basename='evento')

urlpatterns = [
    path('', include(router.urls)),
]

# Isso irá gerar os seguintes endpoints:
# GET /api/v1/agenda/eventos/         -> Lista de eventos (o antigo /agenda/listar/)
# POST /api/v1/agenda/eventos/        -> Criar evento (o antigo /agenda/criar/)
# GET /api/v1/agenda/eventos/{id}/    -> Detalhe do evento
# PUT /api/v1/agenda/eventos/{id}/    -> Atualizar evento
# DELETE /api/v1/agenda/eventos/{id}/ -> Deletar evento