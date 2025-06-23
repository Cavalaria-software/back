# agenda/serializers.py
from rest_framework import serializers
from .models import Evento
from drf_spectacular.utils import extend_schema, extend_schema_serializer, OpenApiExample

@extend_schema_serializer(
    examples=[
        OpenApiExample(
            "exeplos de eventos criados",
            summary="Dados de um evento apos ser criado na API",
            value= {
                "id": 1,
                "titulo": "Treino de corrida",
                "data": "2025-06-15",
                "hora": "15:00",
                "descricao": "Treino especial para cavalos de competição.",
                "empresa": 3,
                "criado_por": 2,
                "criado_em": "2025-06-01T10:45:00Z"
            },
        ),
    ],
)
# projeto/cavalaria/agenda/serializers.py




class EventoSerializer(serializers.ModelSerializer):
    # Mostra o nome do animal e de quem criou (apenas leitura)
    animal_relacionado_nome = serializers.StringRelatedField(source='animal_relacionado', read_only=True)
    criado_por_nome = serializers.StringRelatedField(source='criado_por', read_only=True)

    class Meta:
        model = Evento
        fields = [
            'id', 'titulo', 'descricao', 'data_inicio', 'data_fim', 
            'tipo_evento', 'animal_relacionado', 'animal_relacionado_nome',
            'criado_por_nome', 'data_criacao', 'hora_inicio', 'hora_fim',
            'criado_por', 'empresa'
        ]
        extra_kwargs = {
            'animal_relacionado': {'write_only': True, 'required': False, 'allow_null': True},
            'empresa': {'read_only': True} 
        }