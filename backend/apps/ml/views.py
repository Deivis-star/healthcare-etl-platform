from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from apps.patients.models import Paciente
from apps.ml.models import MLModel, Prediction
from apps.ml.serializers import MLModelSerializer, PredictionSerializer
from .train_model import MLTrainer

class MLViewSet(viewsets.ViewSet):
    permission_classes = [IsAuthenticated]
    
    @action(detail=False, methods=['post'])
    def train(self, request):
        """Entrenar un modelo ML"""
        model_type = request.data.get('model_type', 'random_forest')
        
        try:
            # Obtener datos de pacientes
            pacientes_qs = Paciente.objects.all().values(
                'edad', 'peso', 'altura', 'imc', 'presion_sistolica', 'presion_diastolica',
                'frecuencia_cardiaca', 'glucosa', 'colesterol', 'saturacion_oxigeno', 'temperatura',
                'antecedentes_familiares', 'fumador', 'consumo_alcohol', 'actividad_fisica', 'riesgo_enfermedad'
            )
            
            if not pacientes_qs.exists():
                return Response({
                    'error': 'No hay datos de pacientes disponibles. Ejecute ETL primero.'
                }, status=status.HTTP_400_BAD_REQUEST)
            
            import pandas as pd
            df = pd.DataFrame(list(pacientes_qs))
            
            # Inicializar entrenador
            trainer = MLTrainer()
            trainer.prepare_data(df)
            
            # Entrenar según tipo
            if model_type == 'logistic_regression':
                trainer.train_logistic_regression()
            elif model_type == 'decision_tree':
                trainer.train_decision_tree()
            else:  # random_forest
                trainer.train_random_forest()
            
            # Evaluar
            metrics = trainer.evaluate()
            
            # Guardar modelo en BD
            model_filename = f'{model_type}_{int(__import__("time").time())}.pkl'
            model_path = trainer.save_model(model_filename)
            
            ml_model = MLModel.objects.create(
                name=f'{model_type.replace("_", " ").title()}',
                model_type=model_type,
                model_file=model_path,
                accuracy=metrics['accuracy'],
                precision=metrics['precision'],
                recall=metrics['recall'],
                f1_score=metrics['f1_score'],
                is_active=True
            )
            
            # Desactivar otros modelos
            MLModel.objects.exclude(id=ml_model.id).update(is_active=False)
            
            serializer = MLModelSerializer(ml_model)
            return Response({
                'success': True,
                'message': f'Modelo {model_type} entrenado exitosamente',
                'model': serializer.data,
                'metrics': metrics
            }, status=status.HTTP_201_CREATED)
        
        except Exception as e:
            return Response({
                'error': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    @action(detail=False, methods=['get'])
    def active_model(self, request):
        """Obtener el modelo activo"""
        try:
            model = MLModel.objects.get(is_active=True)
            serializer = MLModelSerializer(model)
            return Response(serializer.data)
        except MLModel.DoesNotExist:
            return Response({
                'error': 'No hay modelo activo entrenado'
            }, status=status.HTTP_404_NOT_FOUND)
    
    @action(detail=False, methods=['get'])
    def models(self, request):
        """Listar todos los modelos"""
        models = MLModel.objects.all().order_by('-training_date')
        serializer = MLModelSerializer(models, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['post'])
    def predict(self, request):
        """Hacer predicción para un paciente"""
        paciente_id = request.data.get('paciente_id')
        
        try:
            paciente = Paciente.objects.get(id=paciente_id)
            active_model = MLModel.objects.get(is_active=True)
            
            # Preparar features
            features = [
                paciente.edad,
                paciente.peso,
                paciente.altura,
                paciente.imc or 0,
                paciente.presion_sistolica or 0,
                paciente.presion_diastolica or 0,
                paciente.frecuencia_cardiaca or 0,
                paciente.glucosa or 0,
                paciente.colesterol or 0,
                paciente.saturacion_oxigeno or 0,
                paciente.temperatura or 0,
                int(paciente.antecedentes_familiares),
                int(paciente.fumador),
                int(paciente.consumo_alcohol),
            ]
            
            # Cargar modelo
            trainer = MLTrainer()
            trainer.load_model(str(active_model.model_file))
            
            # Predecir
            result = trainer.predict(features)
            
            # Guardar predicción
            prediction = Prediction.objects.create(
                ml_model=active_model,
                paciente_id=paciente_id,
                prediction=result['prediction'],
                probability=result['probability']
            )
            
            serializer = PredictionSerializer(prediction)
            return Response({
                'success': True,
                'prediction': result,
                'data': serializer.data
            })
        
        except Paciente.DoesNotExist:
            return Response({
                'error': 'Paciente no encontrado'
            }, status=status.HTTP_404_NOT_FOUND)
        except MLModel.DoesNotExist:
            return Response({
                'error': 'No hay modelo activo entrenado'
            }, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({
                'error': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
