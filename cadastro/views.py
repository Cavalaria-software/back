# projeto/cavalaria/cadastro/views.py

from rest_framework import viewsets, permissions
from .models import Animal
from .serializers import AnimalListSerializer, AnimalDetailSerializer
from accounts.permissions import IsGestor, IsVeterinario, BelongsToSameEmpresa

class AnimalViewSet(viewsets.ModelViewSet):
  
    # CORREÇÃO: Alterado de 'ativo=True' para 'status__exact="ATIVO"'
    queryset = Animal.objects.filter(status='ATIVO')

    def get_serializer_class(self):
    
        if self.action == 'list':
            return AnimalListSerializer
        return AnimalDetailSerializer

    def get_permissions(self):
        """Define permissões por ação."""
        if self.action in ['create']:
            # Apenas Gestor ou Veterinário podem cadastrar
            self.permission_classes = [permissions.IsAuthenticated, IsGestor | IsVeterinario]
        elif self.action in ['update', 'partial_update', 'destroy']:
            # Apenas Gestor ou Veterinário podem editar/deletar, e somente se o animal for da sua empresa
            self.permission_classes = [permissions.IsAuthenticated, IsGestor | IsVeterinario, BelongsToSameEmpresa]
        else:
            # Para listar (list) ou ver detalhes (retrieve), basta estar autenticado.
            # O filtro do queryset cuidará para que o usuário veja apenas os da sua empresa.
            self.permission_classes = [permissions.IsAuthenticated]
        return super().get_permissions()

    def get_queryset(self):
        """
        Filtra o queryset para retornar apenas animais
        da empresa do usuário logado e com status ATIVO.
        """
        user = self.request.user
        if user.is_authenticated:
            # CORREÇÃO: Alterado de 'ativo=True' para 'status="ATIVO"'
            return Animal.objects.filter(empresa=user.empresa, status='ATIVO')
        return Animal.objects.none()

    def perform_create(self, serializer):
        """Associa o novo animal à empresa do usuário que o está cadastrando."""
        serializer.save(empresa=self.request.user.empresa)