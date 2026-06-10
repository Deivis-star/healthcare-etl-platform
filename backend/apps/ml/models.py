from django.db import models
import pickle
import os

class MLModel(models.Model):
    MODEL_TYPES = (
        ('logistic_regression', 'Logistic Regression'),
        ('decision_tree', 'Decision Tree'),
        ('random_forest', 'Random Forest'),
    )
    
    name = models.CharField(max_length=100)
    model_type = models.CharField(max_length=30, choices=MODEL_TYPES)
    model_file = models.FileField(upload_to='models/')
    accuracy = models.FloatField(null=True, blank=True)
    precision = models.FloatField(null=True, blank=True)
    recall = models.FloatField(null=True, blank=True)
    f1_score = models.FloatField(null=True, blank=True)
    training_date = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        verbose_name = 'Modelo ML'
        verbose_name_plural = 'Modelos ML'
        db_table = 'ml_models'
    
    def __str__(self):
        return f"{self.name} ({self.model_type})"


class Prediction(models.Model):
    ml_model = models.ForeignKey(MLModel, on_delete=models.CASCADE)
    paciente_id = models.IntegerField()
    prediction = models.CharField(max_length=20)  # Bajo, Medio, Alto, Crítico
    probability = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Predicción'
        verbose_name_plural = 'Predicciones'
        db_table = 'ml_predictions'
