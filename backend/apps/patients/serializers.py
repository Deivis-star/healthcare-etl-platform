from rest_framework import serializers
from .models import Paciente, ETLExecution

class PacienteSerializer(serializers.ModelSerializer):
    imc_classification = serializers.CharField(source='get_imc_classification', read_only=True)
    
    class Meta:
        model = Paciente
        fields = [
            'id', 'id_paciente', 'nombres', 'apellidos', 'edad', 'sexo',
            'peso', 'altura', 'imc', 'imc_classification',
            'presion_sistolica', 'presion_diastolica', 'frecuencia_cardiaca',
            'temperatura', 'saturacion_oxigeno', 'glucosa', 'colesterol',
            'antecedentes_familiares', 'fumador', 'consumo_alcohol',
            'actividad_fisica', 'diagnostico_preliminar', 'riesgo_enfermedad',
            'es_critico', 'fecha_consulta', 'created_at', 'updated_at'
        ]
        read_only_fields = ['imc', 'es_critico', 'created_at', 'updated_at']

class ETLExecutionSerializer(serializers.ModelSerializer):
    class Meta:
        model = ETLExecution
        fields = [
            'id', 'execution_id', 'status', 'records_processed', 'records_loaded',
            'records_failed', 'source_file', 'error_message', 'start_time',
            'end_time', 'duration_seconds'
        ]
        read_only_fields = ['start_time', 'end_time', 'duration_seconds']
