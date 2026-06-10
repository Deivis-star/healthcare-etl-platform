
from rest_framework import viewsets
from rest_framework.response import Response
from .models import Paciente
from .serializers import PacienteSerializer

class PacienteViewSet(viewsets.ModelViewSet):
    queryset = Paciente.objects.all()
    serializer_class = PacienteSerializer

def dashboard_kpis(request):
    total = Paciente.objects.count()

    return Response({
        "total_pacientes": total
    })
