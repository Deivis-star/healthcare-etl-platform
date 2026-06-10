from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from apps.patients.models import ETLExecution
from apps.patients.serializers import ETLExecutionSerializer
from .etl_process import ETLPipeline

class ETLViewSet(viewsets.ViewSet):
    permission_classes = [IsAuthenticated]
    
    @action(detail=False, methods=['post'])
    def run(self, request):
        """Ejecutar el pipeline ETL completo"""
        generate_new = request.data.get('generate_new', False)
        filepath = request.data.get('filepath', None)
        
        try:
            pipeline = ETLPipeline()
            result = pipeline.run(generate_new=generate_new, filepath=filepath)
            
            if result['success']:
                etl_record = result['etl_record']
                serializer = ETLExecutionSerializer(etl_record)
                return Response({
                    'success': True,
                    'message': 'ETL ejecutado exitosamente',
                    'data': serializer.data
                }, status=status.HTTP_200_OK)
            else:
                return Response({
                    'success': False,
                    'error': result['error']
                }, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({
                'success': False,
                'error': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    @action(detail=False, methods=['get'])
    def history(self, request):
        """Obtener historial de ejecuciones ETL"""
        limit = request.query_params.get('limit', 10)
        executions = ETLExecution.objects.all()[:int(limit)]
        serializer = ETLExecutionSerializer(executions, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def status(self, request):
        """Obtener estado del último ETL"""
        try:
            last_execution = ETLExecution.objects.latest('start_time')
            serializer = ETLExecutionSerializer(last_execution)
            return Response(serializer.data)
        except ETLExecution.DoesNotExist:
            return Response({
                'message': 'No hay ejecuciones ETL registradas'
            }, status=status.HTTP_404_NOT_FOUND)
    
    @action(detail=False, methods=['post'])
    def upload(self, request):
        """Subir nuevo dataset CSV y ejecutar ETL"""
        if 'file' not in request.FILES:
            return Response({
                'error': 'No se proporcionó archivo'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        uploaded_file = request.FILES['file']
        
        try:
            # Guardar archivo temporalmente
            from pathlib import Path
            datasets_dir = Path(__file__).resolve().parent.parent.parent / 'datasets'
            datasets_dir.mkdir(exist_ok=True)
            filepath = datasets_dir / f'upload_{uploaded_file.name}'
            
            with open(filepath, 'wb') as f:
                for chunk in uploaded_file.chunks():
                    f.write(chunk)
            
            # Ejecutar ETL
            pipeline = ETLPipeline()
            result = pipeline.run(generate_new=False, filepath=str(filepath))
            
            if result['success']:
                etl_record = result['etl_record']
                serializer = ETLExecutionSerializer(etl_record)
                return Response({
                    'success': True,
                    'message': 'Dataset cargado y procesado exitosamente',
                    'data': serializer.data
                }, status=status.HTTP_200_OK)
            else:
                return Response({
                    'success': False,
                    'error': result['error']
                }, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({
                'success': False,
                'error': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
