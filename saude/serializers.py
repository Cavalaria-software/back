# projeto/cavalaria/saude/serializers.py

from rest_framework import serializers
from .models import Vacina, Exame, Consulta, Procedimento, Prescricao
from cadastro.models import Animal
from accounts.models import User

# Serializer Base para validação
class BaseSaudeSerializer(serializers.ModelSerializer):
    # Permite receber o ID do animal ao criar um novo registro
    animal_id = serializers.UUIDField(write_only=True, label="ID do Animal")
    # Mostra o nome do veterinário (apenas leitura)
    veterinario_responsavel_nome = serializers.StringRelatedField(source='veterinario_responsavel', read_only=True)
    
    class Meta:
        # O campo 'animal' do modelo não será exigido na entrada (input),
        # pois vamos preenchê-lo a partir do 'animal_id'.
        read_only_fields = ('veterinario_responsavel', 'animal')

    def create(self, validated_data):
        """
        Método customizado para criar um registro de saúde.
        Ele extrai o 'animal_id' do payload, busca a instância do Animal
        e a associa ao novo registro antes de salvar.
        """
        # 1. Extrai o animal_id que foi validado do payload
        animal_id_data = validated_data.pop('animal_id')
        
        # 2. Busca a instância correspondente do Animal
        try:
            animal_instance = Animal.objects.get(id=animal_id_data)
        except Animal.DoesNotExist:
            # Se o animal não for encontrado, lança um erro de validação claro.
            raise serializers.ValidationError({"animal_id": "Nenhum animal com o ID fornecido foi encontrado."})

        # 3. Adiciona a instância do animal de volta aos dados validados com a chave correta ('animal')
        validated_data['animal'] = animal_instance

        # 4. Chama o método 'create' original da classe pai para salvar o objeto no banco de dados
        #    com todos os dados corretos.
        instance = super().create(validated_data)
        return instance

# --- Serializers específicos ---
# Nenhuma alteração necessária aqui, eles herdarão a lógica correta do BaseSaudeSerializer.

class VacinaSerializer(BaseSaudeSerializer):
    class Meta(BaseSaudeSerializer.Meta):
        model = Vacina
        fields = '__all__'

class ExameSerializer(BaseSaudeSerializer):
    class Meta(BaseSaudeSerializer.Meta):
        model = Exame
        fields = '__all__'

class ConsultaSerializer(BaseSaudeSerializer):
    class Meta(BaseSaudeSerializer.Meta):
        model = Consulta
        fields = '__all__'

class ProcedimentoSerializer(BaseSaudeSerializer):
    class Meta(BaseSaudeSerializer.Meta):
        model = Procedimento
        fields = '__all__'

class PrescricaoSerializer(BaseSaudeSerializer):
    class Meta(BaseSaudeSerializer.Meta):
        model = Prescricao
        fields = '__all__'

# --- Serializer para o Histórico Consolidado ---
class HistoricoSaudeSerializer(serializers.Serializer):
    """
    Serializer para agregar todos os registros de saúde de um animal.
    """
    consultas = ConsultaSerializer(many=True, read_only=True)
    exames = ExameSerializer(many=True, read_only=True)
    vacinas = VacinaSerializer(many=True, read_only=True)
    procedimentos = ProcedimentoSerializer(many=True, read_only=True)
    prescricoes = PrescricaoSerializer(many=True, read_only=True)