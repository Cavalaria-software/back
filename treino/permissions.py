# cavalaria/treino/permissions.py

from rest_framework.permissions import BasePermission

class IsTreinadorOrGestor(BasePermission):
    """
    Permite acesso a usuários que são 'treinador' ou 'gestor'.
    """
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        return request.user.tipo_usuario in ['treinador', 'gestor']

class IsTreinador(BasePermission):
    """
    Permite acesso apenas a usuários que são 'treinador'.
    """
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        return request.user.tipo_usuario == 'treinador'