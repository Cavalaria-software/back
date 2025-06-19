from rest_framework import serializers
from .models import Empresa
from drf_spectacular.utils import extend_schema, extend_schema_serializer, OpenApiExample
@extend_schema_serializer(
    examples=[
        OpenApiExample(
            "Exemplo de resposta ao cadastrar uma empresa",
            summary="Dados da empresa após ser cadastrada na API",
            value={
                "id": 1,
                "nome": "Haras Pé de Pano",
                "cnpj": "00.000.000/0001-00",
                "endereco": "Rua das Éguas, 123",
                "telefone": "(11) 99999-9999",
                "email": "contato@haras.com",
                "criado_por": 5,
                "criado_em": "2025-06-01T10:45:00Z"
            },
            response_only=True
        )
    ]
)
class EmpresaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Empresa
        fields = '__all__'
        
       