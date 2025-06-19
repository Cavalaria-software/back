# cavalaria/financas/views.py

from rest_framework import viewsets, permissions, status
from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import Sum, Q
from .models import Categoria, Lancamento
from .serializers import CategoriaSerializer, LancamentoSerializer
from accounts.permissions import IsGestor
from django_filters.rest_framework import DjangoFilterBackend
from .filters import LancamentoFilter

class CategoriaViewSet(viewsets.ModelViewSet):
    serializer_class = CategoriaSerializer
    permission_classes = [permissions.IsAuthenticated, IsGestor]

    def get_queryset(self):
        # Permite filtrar categorias por tipo. Ex: /categorias/?tipo=RECEITA
        queryset = Categoria.objects.filter(empresa=self.request.user.empresa)
        tipo = self.request.query_params.get('tipo', None)
        if tipo:
            queryset = queryset.filter(tipo__iexact=tipo)
        return queryset

    def perform_create(self, serializer):
        serializer.save(empresa=self.request.user.empresa)


class LancamentoViewSet(viewsets.ModelViewSet):
    serializer_class = LancamentoSerializer
    permission_classes = [permissions.IsAuthenticated, IsGestor]
    filter_backends = [DjangoFilterBackend]
    filterset_class = LancamentoFilter

    def get_queryset(self):
        return Lancamento.objects.filter(empresa=self.request.user.empresa).select_related('categoria', 'criado_por')

    def perform_create(self, serializer):
        # Associa a empresa e o usuário que criou o lançamento
        serializer.save(
            empresa=self.request.user.empresa,
            criado_por=self.request.user
        )

# --- CORREÇÃO APLICADA AQUI ---
# Renomeamos a View e ajustamos sua lógica para um resumo geral
class ResumoFinanceiroView(APIView):
    permission_classes = [permissions.IsAuthenticated, IsGestor]

    def get(self, request, *args, **kwargs):
        empresa = request.user.empresa
        # Busca todos os lançamentos da empresa
        lancamentos = Lancamento.objects.filter(empresa=empresa)

        # Calcula os totais
        total_receitas = lancamentos.filter(tipo='RECEITA').aggregate(Sum('valor'))['valor__sum'] or 0.00
        total_despesas = lancamentos.filter(tipo='DESPESA').aggregate(Sum('valor'))['valor__sum'] or 0.00
        saldo = total_receitas - total_despesas

        # Monta a resposta do resumo
        resumo = {
            'total_receitas': total_receitas,
            'total_despesas': total_despesas,
            'saldo': saldo
        }

        return Response(resumo)