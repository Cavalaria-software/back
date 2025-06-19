"""
URL configuration for confg project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
    TokenVerifyView,
)
from django.conf import settings
from django.conf.urls.static import static
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView, SpectacularRedocView

urlpatterns = [
    # Painel admin
    path('admin/', admin.site.urls),

    # JWT endpoints
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/token/verify/', TokenVerifyView.as_view(), name='token_verify'),

    # Documentação da API
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/swagger/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('api/docs/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),

    # Rotas dos apps do projeto Cavalaria
    path('api/accounts/', include('accounts.urls')),       # cadastro e login de usuários
    path('api/empresas/', include('empresas.urls')),       # multiempresa
    path('api/cadastro/', include('cadastro.urls')),       # cadastro de cavalos
    path('api/agenda/', include('agenda.urls')),           # sistema de agenda
    path('api/saude/', include('saude.urls')),             # saúde dos cavalos
    path('api/catalogo/', include('catalogo.urls')),       # catálogo de animais
    path('api/financas/', include('financas.urls')),       # finanças
    path('api/perfil-cavalo/', include('perfil_cavalo.urls')),  # perfil individual do cavalo
    path('api/relatorios/', include('relatorios.urls')),     # geração de relatórios
    path('api/treino/', include('treino.urls')),           # sistema de treino e exercícios
    
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)