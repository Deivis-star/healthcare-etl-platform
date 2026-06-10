from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Count, Avg, Q
from apps.patients.models import Paciente
from apps.analytics.models import AnalyticsMetrics
from apps.analytics.serializers import AnalyticsMetricsSerializer
import numpy as np

class AnalyticsViewSet(viewsets.ViewSet):
    permission_classes = [IsAuthenticated]
    
    @action(detail=False, methods=['get'])
    def kpis(self, request):
        """Obtener KPIs principales"""
        pacientes = Paciente.objects.all()
        
        kpis = {
            'total_pacientes': pacientes.count(),
            'pacientes_criticos': pacientes.filter(es_critico=True).count(),
            'pacientes_hipertensos': pacientes.filter(presion_sistolica__gt=140).count(),
            'pacientes_diabeticos': pacientes.filter(glucosa__gt=126).count(),
            'fumadores': pacientes.filter(fumador=True).count(),
            'con_antecedentes': pacientes.filter(antecedentes_familiares=True).count(),
            'edad_promedio': pacientes.aggregate(avg=Avg('edad'))['avg'] or 0,
            'imc_promedio': pacientes.filter(imc__isnull=False).aggregate(avg=Avg('imc'))['avg'] or 0,
        }
        
        return Response(kpis)
    
    @action(detail=False, methods=['get'])
    def descriptive_statistics(self, request):
        """Obtener estadísticas descriptivas"""
        pacientes = Paciente.objects.all()
        
        if not pacientes.exists():
            return Response({'error': 'No hay datos'}, status=status.HTTP_404_NOT_FOUND)
        
        # Edades
        edades = list(pacientes.values_list('edad', flat=True))
        edad_data = {
            'media': np.mean(edades),
            'mediana': np.median(edades),
            'moda': float(max(set(edades), key=edades.count)),
            'desv_std': float(np.std(edades)),
            'min': min(edades),
            'max': max(edades),
        }
        
        # Glucosa
        glucosas = list(pacientes.filter(glucosa__isnull=False).values_list('glucosa', flat=True))
        glucosa_data = {
            'media': float(np.mean(glucosas)) if glucosas else 0,
            'mediana': float(np.median(glucosas)) if glucosas else 0,
            'desv_std': float(np.std(glucosas)) if glucosas else 0,
            'min': float(min(glucosas)) if glucosas else 0,
            'max': float(max(glucosas)) if glucosas else 0,
        }
        
        # Presión Sistólica
        presiones = list(pacientes.filter(presion_sistolica__isnull=False).values_list('presion_sistolica', flat=True))
        presion_data = {
            'media': float(np.mean(presiones)) if presiones else 0,
            'mediana': float(np.median(presiones)) if presiones else 0,
            'desv_std': float(np.std(presiones)) if presiones else 0,
            'min': float(min(presiones)) if presiones else 0,
            'max': float(max(presiones)) if presiones else 0,
        }
        
        # IMC
        imcs = list(pacientes.filter(imc__isnull=False).values_list('imc', flat=True))
        imc_data = {
            'media': float(np.mean(imcs)) if imcs else 0,
            'mediana': float(np.median(imcs)) if imcs else 0,
            'desv_std': float(np.std(imcs)) if imcs else 0,
            'min': float(min(imcs)) if imcs else 0,
            'max': float(max(imcs)) if imcs else 0,
        }
        
        return Response({
            'edad': edad_data,
            'glucosa': glucosa_data,
            'presion_sistolica': presion_data,
            'imc': imc_data,
        })
    
    @action(detail=False, methods=['get'])
    def segmentation(self, request):
        """Segmentación de pacientes"""
        pacientes = Paciente.objects.all()
        
        segmentation = {
            'por_riesgo': {
                'bajo': pacientes.filter(riesgo_enfermedad='Bajo').count(),
                'medio': pacientes.filter(riesgo_enfermedad='Medio').count(),
                'alto': pacientes.filter(riesgo_enfermedad='Alto').count(),
                'critico': pacientes.filter(riesgo_enfermedad='Crítico').count(),
            },
            'por_genero': {
                'masculino': pacientes.filter(sexo='M').count(),
                'femenino': pacientes.filter(sexo='F').count(),
                'otro': pacientes.filter(sexo='O').count(),
            },
            'por_actividad': {
                'sedentario': pacientes.filter(actividad_fisica='Sedentario').count(),
                'ligero': pacientes.filter(actividad_fisica='Ligero').count(),
                'moderado': pacientes.filter(actividad_fisica='Moderado').count(),
                'intenso': pacientes.filter(actividad_fisica='Intenso').count(),
            },
            'por_imc': {
                'bajo_peso': pacientes.filter(imc__lt=18.5).count(),
                'normal': pacientes.filter(imc__gte=18.5, imc__lt=25).count(),
                'sobrepeso': pacientes.filter(imc__gte=25, imc__lt=30).count(),
                'obesidad': pacientes.filter(imc__gte=30).count(),
            },
        }
        
        return Response(segmentation)
    
    @action(detail=False, methods=['get'])
    def risk_distribution(self, request):
        """Distribución de riesgos"""
        risk_data = {}
        risk_levels = ['Bajo', 'Medio', 'Alto', 'Crítico']
        
        for level in risk_levels:
            count = Paciente.objects.filter(riesgo_enfermedad=level).count()
            risk_data[level] = count
        
        return Response(risk_data)
    
    @action(detail=False, methods=['get'])
    def top_diagnoses(self, request):
        """Diagnósticos más frecuentes"""
        diagnoses = Paciente.objects.values('diagnostico_preliminar').annotate(
            count=Count('id')
        ).order_by('-count')[:10]
        
        return Response(list(diagnoses))
    
    @action(detail=False, methods=['get'])
    def correlation_analysis(self, request):
        """Análisis de correlaciones"""
        pacientes = Paciente.objects.all().values('edad', 'glucosa', 'colesterol', 'presion_sistolica', 'imc')
        
        if not pacientes:
            return Response({'error': 'No hay datos'}, status=status.HTTP_404_NOT_FOUND)
        
        import pandas as pd
        df = pd.DataFrame(list(pacientes)).dropna()
        
        if df.empty:
            return Response({'error': 'No hay datos para calcular correlaciones'}, status=status.HTTP_404_NOT_FOUND)
        
        correlations = df.corr().to_dict()
        
        return Response(correlations)
    
    @action(detail=False, methods=['get'])
    def critical_patients_detail(self, request):
        """Detalle de pacientes críticos"""
        critical = Paciente.objects.filter(es_critico=True).values(
            'id', 'nombres', 'apellidos', 'edad', 'glucosa', 'presion_sistolica', 'saturacion_oxigeno'
        )
        
        return Response(list(critical))
