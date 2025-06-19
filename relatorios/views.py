# projeto/cavalaria/relatorios/views.py

from django.http import HttpResponse
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from cadastro.models import Animal
from .utils import draw_pdf_report
from rest_framework import status

class GerarRelatorioAnimalView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, animal_id):
        # Pega ano e mês dos parâmetros da URL
        ano = request.query_params.get('ano')
        mes = request.query_params.get('mes')

        if not ano or not mes:
            return Response(
                {"error": "Os parâmetros 'ano' e 'mes' são obrigatórios."},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            # Garante que o animal pertence à empresa do usuário
            animal = Animal.objects.get(id=animal_id, empresa=request.user.empresa)
        except Animal.DoesNotExist:
            return Response({"error": "Animal não encontrado ou não pertence à sua empresa."}, status=status.HTTP_404_NOT_FOUND)
        
        # Passa os parâmetros para a função de geração do PDF
        pdf_buffer = draw_pdf_report(animal, ano, mes)
        
        response = HttpResponse(pdf_buffer, content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="relatorio_{animal.nome}_{mes}_{ano}.pdf"'
        
        return response