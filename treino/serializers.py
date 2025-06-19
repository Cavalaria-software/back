# projeto/cavalaria/treino/serializers.py

from rest_framework import serializers
from .models import PlanoTreino, SessaoTreino

class SessaoTreinoSerializer(serializers.ModelSerializer):
    class Meta:
        model = SessaoTreino
        # O 'plano_treino' não precisa ser enviado no corpo da requisição,
        # pois será pego da URL.
        exclude = ('plano_treino',)


class PlanoTreinoSerializer(serializers.ModelSerializer):
    # Aninha as sessões de treino relacionadas dentro do plano (apenas para leitura)
    sessoes = SessaoTreinoSerializer(many=True, read_only=True)
    
    # Mostra o nome do treinador e do animal em vez do ID (apenas leitura)
    treinador_responsavel_nome = serializers.StringRelatedField(source='treinador_responsavel', read_only=True)
    animal_nome = serializers.StringRelatedField(source='animal', read_only=True)

    # Campo para receber o ID do animal ao criar um novo plano
    animal_id = serializers.UUIDField(write_only=True)

    class Meta:
        model = PlanoTreino
        fields = '__all__'
        read_only_fields = ('treinador_responsavel',)