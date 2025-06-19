# projeto/cavalaria/empresas/views.py
from rest_framework import viewsets, permissions
from .models import Empresa
from .serializers import EmpresaSerializer

class EmpresaViewSet(viewsets.ModelViewSet):
   
    queryset = Empresa.objects.all()
    serializer_class = EmpresaSerializer
    
    def get_permissions(self):
        """
        Define permissões específicas para cada ação.
        """
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            # Apenas superusuários podem modificar dados das empresas
            self.permission_classes = [permissions.IsAdminUser]
        else:
            # Qualquer usuário autenticado pode visualizar (listar/detalhar)
            self.permission_classes = [permissions.IsAuthenticated]
        return super().get_permissions()
