from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.filters import SearchFilter, OrderingFilter
from django.db.models import Q, Count, Avg
from .models import Paciente, ETLExecution
from .serializers import PacienteSerializer, ETLExecutionSerializer

class PacienteViewSet(viewsets.ModelViewSet):
    queryset = Paciente.objects.all()
    serializer_class = PacienteSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ['nombres', 'apellidos', 'id_paciente', 'diagnostico_preliminar']
    ordering_fields = ['edad', 'riesgo_enfermedad', 'created_at']
    ordering = ['-created_at']
    
    @action(detail=False, methods=['get'])
    def by_risk_level(self, request):
        """Obtener pacientes agrupados por nivel de riesgo"""
        risk_levels = ['Bajo', 'Medio', 'Alto', 'Crítico']
        data = {}
        for level in risk_levels:
            data[level] = Paciente.objects.filter(riesgo_enfermedad=level).count()
        return Response(data)
    
    @action(detail=False, methods=['get'])
    def critical_patients(self, request):
        """Obtener todos los pacientes críticos"""
        critical = Paciente.objects.filter(es_critico=True)
        serializer = self.get_serializer(critical, many=True)
        return Response({
            'count': critical.count(),
            'pacientes': serializer.data
        })
    
    @action(detail=False, methods=['get'])
    def statistics(self, request):
        """Obtener estadísticas generales de pacientes"""
        total_pacientes = Paciente.objects.count()
        pacientes_criticos = Paciente.objects.filter(es_critico=True).count()
        fumadores = Paciente.objects.filter(fumador=True).count()
        hipertensos = Paciente.objects.filter(presion_sistolica__gt=140).count()
        diabeticos = Paciente.objects.filter(glucosa__gt=126).count()
        
        edad_avg = Paciente.objects.values('edad').aggregate(avg=Avg('edad'))['avg'] or 0
        imc_avg = Paciente.objects.filter(imc__isnull=False).values('imc').aggregate(avg=Avg('imc'))['avg'] or 0
        
        return Response({
            'total_pacientes': total_pacientes,
            'pacientes_criticos': pacientes_criticos,
            'fumadores': fumadores,
            'hipertensos': hipertensos,
            'diabeticos': diabeticos,
            'edad_promedio': edad_avg,
            'imc_promedio': imc_avg,
        })
    
    @action(detail=False, methods=['get'])
    def by_gender(self, request):
        """Agrupar pacientes por género"""
        stats = {}
        for choice in Paciente.GENDER_CHOICES:
            stats[choice[1]] = Paciente.objects.filter(sexo=choice[0]).count()
        return Response(stats)
    
    @action(detail=False, methods=['get'])
    def by_age_range(self, request):
        """Agrupar pacientes por rango de edad"""
        ranges = {
            '0-18': Paciente.objects.filter(edad__lt=18).count(),
            '18-30': Paciente.objects.filter(edad__gte=18, edad__lt=30).count(),
            '30-45': Paciente.objects.filter(edad__gte=30, edad__lt=45).count(),
            '45-60': Paciente.objects.filter(edad__gte=45, edad__lt=60).count(),
            '60+': Paciente.objects.filter(edad__gte=60).count(),
        }
        return Response(ranges)


class ETLExecutionViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = ETLExecution.objects.all()
    serializer_class = ETLExecutionSerializer
    permission_classes = [IsAuthenticated]
    ordering_fields = ['start_time', 'status']
    ordering = ['-start_time']
