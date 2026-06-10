from rest_framework import serializers
from .models import MLModel, Prediction

class MLModelSerializer(serializers.ModelSerializer):
    class Meta:
        model = MLModel
        fields = ['id', 'name', 'model_type', 'accuracy', 'precision', 'recall', 
                  'f1_score', 'training_date', 'is_active']
        read_only_fields = ['accuracy', 'precision', 'recall', 'f1_score', 'training_date']

class PredictionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Prediction
        fields = ['id', 'ml_model', 'paciente_id', 'prediction', 'probability', 'created_at']
        read_only_fields = ['prediction', 'probability', 'created_at']
