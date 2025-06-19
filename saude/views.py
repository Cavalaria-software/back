# projeto/cavalaria/saude/views.py

from rest_framework import viewsets, permissions, generics
from rest_framework.response import Response
from .models import Vacina, Exame, Consulta, Procedimento, Prescricao
from .serializers import (
    VacinaSerializer, ExameSerializer, ConsultaSerializer, ProcedimentoSerializer,
    PrescricaoSerializer, HistoricoSaudeSerializer
)
from accounts.permissions import IsVeterinario, IsGestor, BelongsToSameEmpresa
from cadastro.models import Animal


class BaseSaudeViewSet(viewsets.ModelViewSet):
    """
    ViewSet Base para CRUD de registros de saúde.
    - Garante que apenas Veterinários possam criar/editar/deletar.
    - Garante que todas as operações são restritas à empresa do usuário.
    """
    permission_classes = [permissions.IsAuthenticated, IsVeterinario, BelongsToSameEmpresa]

    def get_queryset(self):
        """Filtra os registros para animais da empresa do usuário."""
        return self.queryset.filter(animal__empresa=self.request.user.empresa)

    def perform_create(self, serializer):
        """Define o veterinário responsável como o usuário logado."""
        serializer.save(veterinario_responsavel=self.request.user)


# --- ViewSets específicas ---

class VacinaViewSet(BaseSaudeViewSet):
    queryset = Vacina.objects.all()
    serializer_class = VacinaSerializer

class ExameViewSet(BaseSaudeViewSet):
    queryset = Exame.objects.all()
    serializer_class = ExameSerializer

class ConsultaViewSet(BaseSaudeViewSet):
    queryset = Consulta.objects.all()
    serializer_class = ConsultaSerializer

class ProcedimentoViewSet(BaseSaudeViewSet):
    queryset = Procedimento.objects.all()
    serializer_class = ProcedimentoSerializer

class PrescricaoViewSet(BaseSaudeViewSet):
    queryset = Prescricao.objects.all()
    serializer_class = PrescricaoSerializer


# --- View para o Histórico Clínico ---
class HistoricoAnimalView(generics.RetrieveAPIView):
    """
    View que retorna o histórico de saúde completo de um animal específico.
    Acessível por Veterinários e Gestores.
    """
    queryset = Animal.objects.all()
    serializer_class = HistoricoSaudeSerializer
    permission_classes = [permissions.IsAuthenticated, IsVeterinario | IsGestor, BelongsToSameEmpresa]
    lookup_field = 'id' # O lookup será pelo ID do animal

    def get(self, request, *args, **kwargs):
        animal = self.get_object() # Obtém o animal pelo ID da URL e checa permissões
        
        # Coleta todos os registros relacionados
        historico = {
            'consultas': animal.consulta_registros.all(),
            'exames': animal.exame_registros.all(),
            'vacinas': animal.vacina_registros.all(),
            'procedimentos': animal.procedimento_registros.all(),
            'prescricoes': animal.prescricao_registros.all(),
        }
        
        serializer = self.get_serializer(historico)
        return Response(serializer.data)