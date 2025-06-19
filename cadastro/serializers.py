# projeto/cavalaria/cadastro/serializers.py

from rest_framework import serializers
from .models import Animal

class AnimalListSerializer(serializers.ModelSerializer):
    """
    Serializer para a listagem de animais (Catálogo).
    Mostra apenas as informações essenciais.
    """
    class Meta:
        model = Animal
        fields = ['id', 'nome', 'raca', 'sexo', 'foto_principal']


class AnimalDetailSerializer(serializers.ModelSerializer):

    # Usamos StringRelatedField para mostrar o nome dos pais, em vez do ID.
    pai = serializers.StringRelatedField(read_only=True)
    mae = serializers.StringRelatedField(read_only=True)
    empresa = serializers.StringRelatedField(read_only=True)

    # Campos para receber o ID ao criar/atualizar a genealogia
    pai_id = serializers.UUIDField(write_only=True, required=False, allow_null=True)
    mae_id = serializers.UUIDField(write_only=True, required=False, allow_null=True)
    
    class Meta:
        model = Animal
        # Lista todos os campos para o perfil detalhado
        fields = [
            'id', 'nome', 'data_nascimento', 'raca', 'pelagem', 'sexo',
            'foto_principal', 'pai', 'mae', 'empresa', 'data_cadastro', 'status',
            'pai_id', 'mae_id'
        ]
        read_only_fields = ['empresa', 'data_cadastro']

    def create(self, validated_data):
        # A empresa será adicionada na view, com base no usuário logado.
        return super().create(validated_data)