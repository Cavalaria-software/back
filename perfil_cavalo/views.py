# projeto/cavalaria/perfil_cavalo/views.py

from rest_framework import generics
from cadastro.models import Animal
# CORREÇÃO: Importando o serializer com o nome correto
from cadastro.serializers import AnimalDetailSerializer
from drf_spectacular.utils import extend_schema, OpenApiExample

@extend_schema(
    summary="Perfil do Cavalo",
    description="Retorna os dados completos do cavalo especificado pelo ID. Usuários autenticados podem editar essas informações.",
    # CORREÇÃO: Usando o serializer correto na documentação
    responses={200: AnimalDetailSerializer},
    examples=[
        OpenApiExample(
            "Exemplo de resposta ao buscar um cavalo",
            value={
                "id": 1,
                "nome": "Pé de Pano",
                "data_nascimento": "2025-04-10",
                "genero": "M",
                "raca": "Mangalarga",
                "pelagem": "Castanha",
                "status_saude": "Saudável",
                "peso": 450.0,
                "altura": 1.60,
                "status_treinamento": "Treinado",
                "nivel_treinamento": "Avançado",
                "tipo_treinamento": "Corrida",
                "categoria": "Garanhão",
                "finalidade": "Competições",
                "data_entrada": "2025-06-01",
                "usuario_responsavel": 5
            },
            response_only=True
        )
    ]
)
class PerfilCavaloView(generics.RetrieveUpdateAPIView):
    queryset = Animal.objects.all()
    # CORREÇÃO: Usando a classe de serializer correta
    serializer_class = AnimalDetailSerializer
    lookup_field = 'id'  # Busca pelo ID do cavalo