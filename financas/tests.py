from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth import get_user_model
from empresas.models import Empresa
from financas.models import CategoriaFinanceira, LancamentoFinanceiro, RelatorioFinanceiro
from datetime import date

User = get_user_model()

class FinancasTests(APITestCase):

    def setUp(self):
        # Empresa
        self.empresa = Empresa.objects.create(nome="Haras Teste")

        # Usuários
        self.admin = User.objects.create_user(
            username="admin",
            password="123456",
            tipo="administrador",
            empresa=self.empresa
        )
        self.gestor = User.objects.create_user(
            username="gestor",
            password="123456",
            tipo="gestor",
            empresa=self.empresa
        )
        self.veterinario = User.objects.create_user(
            username="vet",
            password="123456",
            tipo="veterinario",
            empresa=self.empresa
        )

        # Categoria
        self.categoria = CategoriaFinanceira.objects.create(
            nome="Venda de Cavalo",
            tipo="receita",
            empresa=self.empresa
        )

        # URLs
        self.url_categoria = reverse("categoria-financeira-list")
        self.url_lancamento = reverse("lancamento-financeiro-list")
        self.url_relatorio = reverse("relatorio-financeiro-list")
        self.url_gerar_relatorio = reverse("relatorio-financeiro-gerar")

    def autenticar(self, user):
        self.client.login(username=user.username, password="123456")

    def test_categoria_criacao_por_gestor(self):
        self.autenticar(self.gestor)
        data = {
            "nome": "Consultoria",
            "tipo": "despesa"
        }
        response = self.client.post(self.url_categoria, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["empresa"], self.empresa.id)

    def test_lancamento_financeiro_valido(self):
        self.autenticar(self.admin)
        data = {
            "descricao": "Venda Cavalo A",
            "tipo": "receita",
            "valor": 15000.00,
            "data": date.today(),
            "categoria": self.categoria.id
        }
        response = self.client.post(self.url_lancamento, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["valor"], "15000.00")

    def test_lancamento_com_tipo_invalido(self):
        self.autenticar(self.gestor)
        despesa_categoria = CategoriaFinanceira.objects.create(
            nome="Alimentação",
            tipo="despesa",
            empresa=self.empresa
        )
        data = {
            "descricao": "Erro Tipo",
            "tipo": "receita",  # diferente da categoria
            "valor": 100,
            "data": date.today(),
            "categoria": despesa_categoria.id
        }
        response = self.client.post(self.url_lancamento, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_gerar_relatorio_mensal(self):
        self.autenticar(self.admin)
        LancamentoFinanceiro.objects.create(
            descricao="Venda A",
            tipo="receita",
            valor=5000,
            data=date(2025, 5, 1),
            empresa=self.empresa,
            categoria=self.categoria,
            usuario=self.admin
        )
        payload = {"mes": 5, "ano": 2025}
        response = self.client.post(self.url_gerar_relatorio, payload)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("conteudo", response.data)
        self.assertIn("arquivo_pdf", response.data)

    def test_permissao_negada_para_veterinario(self):
        self.autenticar(self.veterinario)
        data = {
            "nome": "Tentativa",
            "tipo": "despesa"
        }
        response = self.client.post(self.url_categoria, data)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)