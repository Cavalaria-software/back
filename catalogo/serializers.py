from rest_framework import serializers
from cadastro.models import Animal
from drf_spectacular.utils import extend_schema, extend_schema_serializer, OpenApiExample

@extend_schema_serializer(
    examples=[
        OpenApiExample(
            "Exemplo de estrutura de um animal no catálogo",
            summary="Como os dados são armazenados no banco e retornados pela API",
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
class AnimalSerializer(serializers.ModelSerializer):
    class Meta:
        model = Animal
        fields = '__all__'