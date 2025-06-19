# projeto/cavalaria/accounts/views.py

from rest_framework import generics, permissions, status, viewsets
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.views import TokenObtainPairView

from .models import User
from .serializers import (
    UserRegistrationSerializer, 
    UserLoginSerializer,
    UserSerializer
)
from .permissions import IsGestor, IsVeterinario, IsTreinador, IsCaseiro

from drf_spectacular.utils import extend_schema

# ✅ 1. View para registrar novos usuários (MAIS SEGURA)
@extend_schema(
    summary="Registrar novo usuário (Apenas Gestores)",
    description="""
    Permite que um **Gestor autenticado** cadastre um novo usuário.
    O novo usuário será automaticamente associado à mesma empresa do Gestor que o cadastrou.
    """,
    request=UserRegistrationSerializer,
    responses={201: UserSerializer},
)
class UserRegistrationView(generics.CreateAPIView):
    serializer_class = UserRegistrationSerializer
    # Apenas usuários autenticados que são Gestores podem acessar esta view.
    permission_classes = [permissions.IsAuthenticated, IsGestor]

    def perform_create(self, serializer):
        """
        Sobrescreve o método de criação para associar o novo usuário
        automaticamente à empresa do gestor logado.
        """
        # A 'empresa' do usuário logado (o gestor) é injetada nos dados validados.
        # Isso garante que um gestor não pode criar usuários para outras empresas.
        serializer.save(empresa=self.request.user.empresa)


# ✅ 2. View de login (CORRIGIDA E SIMPLIFICADA)
@extend_schema(
    summary="Login de usuário (retorna tokens e perfil)",
    description="Autentica um usuário via email e senha, e retorna os tokens JWT (access e refresh), o nome e o perfil do usuário.",
)
class UserLoginView(TokenObtainPairView):
    """
    Esta view usa o UserLoginSerializer customizado para realizar o login.
    Toda a lógica de validação e criação da resposta agora está no serializer.
    Esta view não precisa de nenhuma lógica customizada, apenas apontar
    para o serializer correto.
    """
    serializer_class = UserLoginSerializer


# ✅ 3. View de Logout (código original mantido)
@extend_schema(
    summary="Logout do usuário",
    description="Invalida o refresh token do usuário, adicionando-o a uma blacklist.",
)
class UserLogoutView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        try:
            refresh_token = request.data["refresh"]
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response(status=status.HTTP_205_RESET_CONTENT)
        except Exception:
            return Response(status=status.HTTP_400_BAD_REQUEST)


# ✅ 4. Views de Áreas Restritas por Perfil (código original mantido)
@extend_schema(summary="Área restrita do Gestor")
class GestorAreaView(APIView):
    permission_classes = [permissions.IsAuthenticated, IsGestor]
    def get(self, request):
        return Response({"message": f"Bem-vindo à área do Gestor, {request.user.name}!"})

@extend_schema(summary="Área restrita do Veterinário")
class VeterinarioAreaView(APIView):
    permission_classes = [permissions.IsAuthenticated, IsVeterinario]
    def get(self, request):
        return Response({"message": f"Bem-vindo à área do Veterinário, {request.user.name}!"})

@extend_schema(summary="Área restrita do Treinador")
class TreinadorAreaView(APIView):
    permission_classes = [permissions.IsAuthenticated, IsTreinador]
    def get(self, request):
        return Response({"message": f"Bem-vindo à área do Treinador, {request.user.name}!"})

@extend_schema(summary="Área restrita do Caseiro")
class CaseiroAreaView(APIView):
    permission_classes = [permissions.IsAuthenticated, IsCaseiro]
    def get(self, request):
        return Response({"message": f"Bem-vindo à área do Caseiro, {request.user.name}!"})


# ✅ 5. ViewSet para Gerenciar Usuários (código original mantido)
@extend_schema(
    summary="Gerenciar usuários da empresa (Apenas Gestores)",
    description="Permite que um Gestor liste os usuários da sua própria empresa.",
)
class UserViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated, IsGestor]

    def get_queryset(self):
        """
        Esta view retorna apenas os usuários que pertencem
        à mesma empresa do Gestor que está fazendo a requisição.
        """
        user = self.request.user
        return User.objects.filter(empresa=user.empresa)