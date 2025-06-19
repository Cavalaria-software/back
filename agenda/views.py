from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from django.utils import timezone
from .models import Evento
from .serializers import EventoSerializer
from accounts.permissions import IsGestor, IsVeterinario
from drf_spectacular.utils import extend_schema, OpenApiExample

@extend_schema(
    tags=['Eventos'],
    summary='criar evento',
    description='Cria um novo evento para a empresa do usuário autenticado.',
    request=EventoSerializer,
    responses={201: EventoSerializer},
    examples=[
        OpenApiExample(
            'Exemplo de criação de evento',
            value={
                "titulo": "Treino de corrida",
                "descricao": "treino especial para cavalos de competição",
                "data": "2025-10-15",
                "hora": "10:00:00",
                "animal": 1,
            },
            request_only=True,
        ),
    ],
)
class EventoViewSet(viewsets.ModelViewSet):
    """
    ViewSet para gerenciar os Eventos da agenda da empresa.
    - `list`: Todos os usuários da empresa podem listar eventos.
    - `create`: Apenas Gestores e Veterinários podem criar.
    - `update/destroy`: Apenas Gestores e Veterinários podem modificar.
    - `proximos`: Retorna os 5 próximos eventos a partir da data atual.
    """
    serializer_class = EventoSerializer
    
    def get_queryset(self):
        """
        Filtra os eventos para a empresa do usuário logado.
        Também permite filtrar por ano e mês.
        Ex: /api/agenda/eventos/?ano=2025&mes=6
        """
        user = self.request.user
        queryset = Evento.objects.filter(empresa=user.empresa)

        ano = self.request.query_params.get('ano')
        mes = self.request.query_params.get('mes')

        if ano and mes:
            queryset = queryset.filter(data_inicio__year=ano, data_inicio__month=mes)
            
        return queryset.order_by('data_inicio')

    def get_permissions(self):
        """Define permissões com base na ação."""
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            # Apenas Gestor ou Veterinário podem modificar
            self.permission_classes = [permissions.IsAuthenticated, IsGestor | IsVeterinario]
        else:
            # Todos os perfis autenticados podem visualizar (list, retrieve, proximos)
            self.permission_classes = [permissions.IsAuthenticated]
        return super().get_permissions()

    @extend_schema(
        summary='Criar um novo evento',
        description='Cria um novo evento na agenda, associado à empresa do usuário.',
        examples=[
            OpenApiExample(
                'Exemplo de criação de evento',
                value={
                    "titulo": "Consulta de rotina",
                    "descricao": "Check-up anual com o veterinário.",
                    "data_inicio": "2025-07-20T10:00:00Z",
                    "data_fim": "2025-07-20T11:00:00Z",
                    "animal": 1,
                },
                request_only=True,
            ),
        ],
    )
    def perform_create(self, serializer):
        """
        Associa o novo evento à empresa e ao usuário que o está criando.
        """
        serializer.save(
            empresa=self.request.user.empresa,
            criado_por=self.request.user
        )
    
    # --- INÍCIO DO CÓDIGO ADICIONADO ---
    @extend_schema(
        summary="Listar próximos eventos",
        description="Retorna os 5 próximos eventos agendados a partir da data e hora atuais.",
        responses={200: EventoSerializer(many=True)}
    )
    @action(detail=False, methods=['get'], url_path='proximos')
    def proximos_eventos(self, request):
        """
        Endpoint customizado para retornar os próximos 5 eventos a partir da data atual.
        """
        user = self.request.user
        agora = timezone.now()

        queryset = Evento.objects.filter(
            empresa=user.empresa,
            data_inicio__gte=agora
        ).order_by('data_inicio')[:5]

        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)