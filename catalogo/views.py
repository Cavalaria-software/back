from rest_framework.views import APIView
from rest_framework.response import Response
from cadastro.models import Animal
from .serializers import AnimalSerializer
from drf_spectacular.utils import extend_schema, extend_schema_serializer, OpenApiExample

@extend_schema(
    summary="Listagem de Animais no Catálogo",
    description="Retorna a lista de todos os animais cadastrados no sistema.",
    responses={200: AnimalSerializer(many=True)},
    examples=[
        OpenApiExample(
            "Exemplo de resposta ao listar animais",
            value=[
                {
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
                }
            ],
            response_only=True
        )
    ]
)

class CatalogoView(APIView):
    def get(self, request):
        animais = Animal.objects.all()
        serializer = AnimalSerializer(animais, many=True)
        return Response(serializer.data)
    
