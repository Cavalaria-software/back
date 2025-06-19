from django.urls import path
from .views import PerfilCavaloView

urlpatterns = [
    path('<int:id>/', PerfilCavaloView.as_view(), name='perfil_cavalo'),
]
