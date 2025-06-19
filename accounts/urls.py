# projeto/cavalaria/accounts/urls.py

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenRefreshView

from .views import (
    UserRegistrationView,
    UserLoginView,
    UserLogoutView,
    GestorAreaView,
    VeterinarioAreaView,
    TreinadorAreaView,
    CaseiroAreaView,
    UserViewSet, # Importar a nova ViewSet
)

# O router irá gerar as URLs para a UserViewSet (ex: /users/, /users/{id}/)
router = DefaultRouter()
router.register(r'users', UserViewSet, basename='user')

urlpatterns = [
    # URLs de Autenticação
    path('registrar/', UserRegistrationView.as_view(), name='registrar'),
    path('login/', UserLoginView.as_view(), name='login'),
    path('logout/', UserLogoutView.as_view(), name='logout'),
    path('refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # URLs de Áreas por Perfil
    path('area/gestor/', GestorAreaView.as_view(), name='area_gestor'),
    path('area/veterinario/', VeterinarioAreaView.as_view(), name='area_veterinario'),
    path('area/treinador/', TreinadorAreaView.as_view(), name='area_treinador'),
    path('area/caseiro/', CaseiroAreaView.as_view(), name='area_caseiro'),

    # Inclui as URLs geradas pelo router para o gerenciamento de usuários
    path('', include(router.urls)),
]