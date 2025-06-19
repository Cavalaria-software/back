# projeto/cavalaria/cadastro/urls.py

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import AnimalViewSet

router = DefaultRouter()
# Registramos a ViewSet com o prefixo 'animais'
router.register(r'animais', AnimalViewSet, basename='animal')

urlpatterns = [
    path('', include(router.urls)),
]

# Isso irá gerar os seguintes endpoints, entre outros:
# GET /api/v1/cadastro/animais/        -> Lista de animais (o antigo /catalogo/)
# POST /api/v1/cadastro/animais/       -> Criar animal (o antigo /cadastro/)
# GET /api/v1/cadastro/animais/{id}/   -> Detalhe do animal (o antigo /perfil_cavalo/)
# PUT /api/v1/cadastro/animais/{id}/   -> Atualizar animal
# DELETE /api/v1/cadastro/animais/{id}/-> Deletar animal