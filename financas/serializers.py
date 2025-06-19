# projeto/cavalaria/financas/serializers.py

from rest_framework import serializers
from .models import Categoria, Lancamento

class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = ['id', 'nome', 'tipo']
        read_only_fields = ('empresa',)


class LancamentoSerializer(serializers.ModelSerializer):
    categoria_nome = serializers.StringRelatedField(source='categoria', read_only=True)
    # Mostra o nome do usuário que criou o lançamento
    criado_por_nome = serializers.StringRelatedField(source='criado_por', read_only=True)

    class Meta:
        model = Lancamento
        fields = [
            'id', 'descricao', 'valor', 'data_lancamento', 'tipo',
            'categoria', 'categoria_nome', 'criado_por_nome', 'data_criacao'
        ]
        extra_kwargs = {
            'categoria': {'write_only': True},
        }
        read_only_fields = ('empresa', 'criado_por')

    def validate(self, data):
        """
        Validação customizada para garantir a integridade dos dados.
        """
        # Pega a categoria e o tipo do lançamento dos dados a serem validados
        categoria = data.get('categoria')
        tipo_lancamento = data.get('tipo')

        # Validação 1: Garante que o tipo do lançamento (Receita/Despesa)
        # é o mesmo tipo da categoria selecionada.
        if categoria and tipo_lancamento and categoria.tipo != tipo_lancamento:
            raise serializers.ValidationError(
                f"O tipo do lançamento ('{tipo_lancamento}') não corresponde ao tipo da categoria selecionada ('{categoria.tipo}')."
            )
            
        return data