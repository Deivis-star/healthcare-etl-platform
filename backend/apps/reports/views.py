from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from apps.reports.models import Report
from apps.reports.serializers import ReportSerializer
from apps.patients.models import Paciente
from django.db.models import Count
import csv
import io
from datetime import datetime

class ReportViewSet(viewsets.ModelViewSet):
    queryset = Report.objects.all()
    serializer_class = ReportSerializer
    permission_classes = [IsAuthenticated]
    
    def perform_create(self, serializer):
        serializer.save(generated_by=self.request.user)
    
    @action(detail=False, methods=['post'])
    def generate_patients_report(self, request):
        """Generar reporte de pacientes"""
        export_format = request.data.get('format', 'csv')
        
        try:
            pacientes = Paciente.objects.all()
            
            if export_format == 'csv':
                # Crear CSV
                output = io.StringIO()
                writer = csv.writer(output)
                
                # Headers
                headers = ['ID', 'Nombres', 'Apellidos', 'Edad', 'Sexo', 'Peso', 'Altura', 'IMC', 
                          'Glucosa', 'Presión', 'Riesgo', 'Crítico']
                writer.writerow(headers)
                
                # Datos
                for p in pacientes:
                    writer.writerow([
                        p.id_paciente, p.nombres, p.apellidos, p.edad, p.sexo,
                        p.peso, p.altura, round(p.imc or 0, 2),
                        p.glucosa or 'N/A', f"{p.presion_sistolica or 0}/{p.presion_diastolica or 0}",
                        p.riesgo_enfermedad, p.es_critico
                    ])
                
                content = output.getvalue()
                filename = f"reporte_pacientes_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
                
                report = Report.objects.create(
                    title=f"Reporte de Pacientes {datetime.now().strftime('%Y-%m-%d')}",
                    report_type='pacientes',
                    export_format='csv',
                    generated_by=self.request.user,
                    description=f"Total pacientes: {pacientes.count()}"
                )
                
                return Response({
                    'success': True,
                    'message': 'Reporte generado exitosamente',
                    'content': content,
                    'filename': filename
                })
            
            else:
                return Response({
                    'error': f'Formato {export_format} no soportado'
                }, status=status.HTTP_400_BAD_REQUEST)
        
        except Exception as e:
            return Response({
                'error': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    @action(detail=False, methods=['post'])
    def generate_risk_report(self, request):
        """Generar reporte de riesgos"""
        try:
            risk_summary = {}
            for level in ['Bajo', 'Medio', 'Alto', 'Crítico']:
                count = Paciente.objects.filter(riesgo_enfermedad=level).count()
                risk_summary[level] = count
            
            report_data = {
                'generated_at': datetime.now().isoformat(),
                'total_patients': Paciente.objects.count(),
                'risk_distribution': risk_summary,
                'critical_patients': Paciente.objects.filter(es_critico=True).count(),
                'high_risk_patients': Paciente.objects.filter(riesgo_enfermedad__in=['Alto', 'Crítico']).count(),
            }
            
            report = Report.objects.create(
                title=f"Reporte de Riesgos {datetime.now().strftime('%Y-%m-%d')}",
                report_type='riesgos',
                export_format=request.data.get('format', 'csv'),
                generated_by=self.request.user,
                description=f"Pacientes críticos: {report_data['critical_patients']}"
            )
            
            serializer = ReportSerializer(report)
            return Response({
                'success': True,
                'message': 'Reporte generado exitosamente',
                'data': report_data,
                'report': serializer.data
            })
        
        except Exception as e:
            return Response({
                'error': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    @action(detail=False, methods=['get'])
    def my_reports(self, request):
        """Obtener reportes del usuario actual"""
        reports = Report.objects.filter(generated_by=request.user)
        serializer = ReportSerializer(reports, many=True)
        return Response(serializer.data)
