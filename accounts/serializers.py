# projeto/cavalaria/accounts/serializers.py
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework import serializers
from django.contrib.auth import authenticate
from .models import User
from empresas.models import Empresa

# ✅ SERIALIZER PARA LISTAR/DETALHAR USUÁRIOS (útil para gestores)
class UserSerializer(serializers.ModelSerializer):
    """
    Serializer para visualização de dados do usuário.
    Mostra o nome da empresa em vez do ID.
    """
    empresa = serializers.StringRelatedField()
    
    class Meta:
        model = User
        # Exclui campos sensíveis como a senha
        fields = ('id', 'email', 'name', 'perfil', 'empresa', 'is_active')


# ✅ SERIALIZER DE REGISTRO DE NOVO USUÁRIO (ajustado)
class UserRegistrationSerializer(serializers.ModelSerializer):
    """
    Serializer para registrar um novo usuário.
    Recebe o ID da empresa e cria o usuário associado a ela.
    """
    # Campo de senha é apenas para escrita (não será retornado na resposta)
    password = serializers.CharField(write_only=True, style={'input_type': 'password'})
    
    # Corrigido para UUIDField, pois o ID da empresa é um UUID
    empresa_id = serializers.UUIDField(write_only=True, help_text="ID da Empresa à qual o novo usuário pertencerá.")

    class Meta:
        model = User
        # Usando 'perfil' em vez de 'tipo_usuario' para bater com o modelo
        fields = ['email', 'name', 'password', 'perfil', 'empresa_id']

    def validate_empresa_id(self, value):
        """Valida se a empresa com o ID fornecido existe."""
        if not Empresa.objects.filter(id=value).exists():
            raise serializers.ValidationError("Empresa com o ID fornecido não foi encontrada.")
        return value

    def create(self, validated_data):
        """
        Cria uma nova instância de User com a senha hasheada
        e associada à empresa correta.
        """
        # A validação acima garante que a empresa existe
        empresa = Empresa.objects.get(id=validated_data.pop('empresa_id'))
        
        # Usa o método create_user do nosso UserManager customizado
        user = User.objects.create_user(
            email=validated_data['email'],
            name=validated_data['name'],
            password=validated_data['password'],
            perfil=validated_data['perfil'],
            empresa=empresa
        )
        return user


class UserLoginSerializer(serializers.Serializer):
    """
    Serializer para autenticação. Valida as credenciais e retorna
    os tokens JWT e dados básicos do usuário.
    """
    email = serializers.EmailField(write_only=True)
    password = serializers.CharField(write_only=True, style={'input_type': 'password'})

    # Define os campos que serão retornados na resposta (apenas leitura)
    access = serializers.CharField(read_only=True)
    refresh = serializers.CharField(read_only=True)
    name = serializers.CharField(read_only=True)
    perfil = serializers.CharField(read_only=True)

    def validate(self, data):
        email = data.get('email')
        password = data.get('password')

        # Autentica o usuário com o email e senha fornecidos
        user = authenticate(request=self.context.get('request'), email=email, password=password)

        if not user or not user.is_active:
            raise serializers.ValidationError("Credenciais inválidas ou usuário inativo.", code='authorization')

        # Se o usuário for válido, geramos os tokens JWT para ele
        refresh = RefreshToken.for_user(user)

        # Retornamos um dicionário apenas com dados simples (strings)
        # Este dicionário será a resposta JSON final.
        return {
            'refresh': str(refresh),
            'access': str(refresh.access_token),
            'name': user.name,
            'perfil': user.perfil
        }