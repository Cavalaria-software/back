# projeto/cavalaria/accounts/permissions.py
from rest_framework.permissions import BasePermission
from .models import User

class IsOwnerOrAdmin(BasePermission):
    """
    Permite acesso apenas ao próprio usuário ou a administradores.
    """
    def has_object_permission(self, request, view, obj):
        return obj == request.user or request.user.is_staff

# --- Permissões de Perfil ---
class IsGestor(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.perfil == User.Perfil.GESTOR

class IsVeterinario(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.perfil == User.Perfil.VETERINARIO

class IsTreinador(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.perfil == User.Perfil.TREINADOR

class IsCaseiro(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.perfil == User.Perfil.CASEIRO

# --- Permissão Multiempresa (NOVO E ESSENCIAL) ---
class BelongsToSameEmpresa(BasePermission):
    """
    Verifica se o usuário (request.user) pertence à mesma empresa
    do objeto que está sendo acessado.
    """
    def has_object_permission(self, request, view, obj):
        # Se o objeto tiver um atributo 'empresa' (como um Cavalo ou Lançamento Financeiro)
        if hasattr(obj, 'empresa'):
            return request.user.empresa == obj.empresa
        
        # Se o objeto for o próprio animal (o obj é o Animal)
        if hasattr(obj, 'animal') and hasattr(obj.animal, 'empresa'):
             return request.user.empresa == obj.animal.empresa

        # Se o objeto for um usuário (para visualização de perfis)
        if isinstance(obj, User):
            return request.user.empresa == obj.empresa
            
        return False