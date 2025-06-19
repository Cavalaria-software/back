# projeto/cavalaria/treino/views.py

from rest_framework import viewsets, permissions
from .models import PlanoTreino, SessaoTreino
from .serializers import PlanoTreinoSerializer, SessaoTreinoSerializer
from accounts.permissions import IsTreinador, IsGestor, IsVeterinario, BelongsToSameEmpresa

class PlanoTreinoViewSet(viewsets.ModelViewSet):
    """
    ViewSet para gerenciar Planos de Treino.
    - Treinadores podem criar/editar/deletar.
    - Gestores e Veterinários podem visualizar.
    """
    queryset = PlanoTreino.objects.all()
    serializer_class = PlanoTreinoSerializer

    def get_permissions(self):
        """Define permissões por ação."""
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            # Apenas Treinador pode modificar
            self.permission_classes = [permissions.IsAuthenticated, IsTreinador, BelongsToSameEmpresa]
        else:
            # Outros perfis podem visualizar
            self.permission_classes = [permissions.IsAuthenticated, IsTreinador | IsGestor | IsVeterinario]
        return super().get_permissions()

    def get_queryset(self):
        """Filtra planos para animais da empresa do usuário."""
        user = self.request.user
        return PlanoTreino.objects.filter(animal__empresa=user.empresa)

    def perform_create(self, serializer):
        """Define o treinador responsável como o usuário logado."""
        serializer.save(treinador_responsavel=self.request.user)


class SessaoTreinoViewSet(viewsets.ModelViewSet):
    """
    ViewSet para gerenciar as Sessões de Treino de um plano específico.
    """
    queryset = SessaoTreino.objects.all()
    serializer_class = SessaoTreinoSerializer
    permission_classes = [permissions.IsAuthenticated, IsTreinador, BelongsToSameEmpresa]

    def get_queryset(self):
        """
        Filtra as sessões para:
        1. Pertencerem ao plano especificado na URL.
        2. Pertencerem a um animal da empresa do usuário.
        """
        user_empresa = self.request.user.empresa
        plano_id = self.kwargs.get('plano_pk')
        return SessaoTreino.objects.filter(
            plano_treino_id=plano_id,
            plano_treino__animal__empresa=user_empresa
        )

    def perform_create(self, serializer):
        """Associa a nova sessão ao plano de treino da URL."""
        plano_id = self.kwargs.get('plano_pk')
        plano = PlanoTreino.objects.get(id=plano_id)
        # Checagem extra de permissão
        if plano.animal.empresa != self.request.user.empresa:
             raise permissions.PermissionDenied("Este plano de treino não pertence à sua empresa.")
        serializer.save(plano_treino=plano)