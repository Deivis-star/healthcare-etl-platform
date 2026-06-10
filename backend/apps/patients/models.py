from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils import timezone

class Paciente(models.Model):
    RISK_LEVELS = (
        ('Bajo', 'Bajo'),
        ('Medio', 'Medio'),
        ('Alto', 'Alto'),
        ('Crítico', 'Crítico'),
    )
    
    ACTIVITY_LEVELS = (
        ('Sedentario', 'Sedentario'),
        ('Ligero', 'Ligero'),
        ('Moderado', 'Moderado'),
        ('Intenso', 'Intenso'),
    )
    
    GENDER_CHOICES = (
        ('M', 'Masculino'),
        ('F', 'Femenino'),
        ('O', 'Otro'),
    )
    
    # Información básica
    id_paciente = models.CharField(max_length=20, unique=True)
    nombres = models.CharField(max_length=100)
    apellidos = models.CharField(max_length=100)
    edad = models.IntegerField(validators=[MinValueValidator(0), MaxValueValidator(150)])
    sexo = models.CharField(max_length=1, choices=GENDER_CHOICES)
    
    # Medidas físicas
    peso = models.FloatField(validators=[MinValueValidator(0.1)])  # kg
    altura = models.FloatField(validators=[MinValueValidator(0.1)])  # m
    imc = models.FloatField(null=True, blank=True)
    
    # Signos vitales
    presion_sistolica = models.IntegerField(null=True, blank=True)  # mmHg
    presion_diastolica = models.IntegerField(null=True, blank=True)  # mmHg
    frecuencia_cardiaca = models.IntegerField(null=True, blank=True)  # bpm
    temperatura = models.FloatField(null=True, blank=True)  # °C
    saturacion_oxigeno = models.FloatField(null=True, blank=True, validators=[MinValueValidator(0), MaxValueValidator(100)])  # %
    
    # Valores de laboratorio
    glucosa = models.FloatField(null=True, blank=True)  # mg/dL
    colesterol = models.FloatField(null=True, blank=True)  # mg/dL
    
    # Información clínica
    antecedentes_familiares = models.BooleanField(default=False)
    fumador = models.BooleanField(default=False)
    consumo_alcohol = models.BooleanField(default=False)
    actividad_fisica = models.CharField(max_length=20, choices=ACTIVITY_LEVELS, default='Ligero')
    diagnostico_preliminar = models.CharField(max_length=200, blank=True)
    
    # Riesgo y clasificación
    riesgo_enfermedad = models.CharField(max_length=20, choices=RISK_LEVELS, default='Bajo')
    es_critico = models.BooleanField(default=False)
    
    # Auditoría
    fecha_consulta = models.DateField(default=timezone.now)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Paciente'
        verbose_name_plural = 'Pacientes'
        db_table = 'pacientes'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.nombres} {self.apellidos} ({self.id_paciente})"
    
    def calculate_imc(self):
        """Calcula el IMC basado en peso y altura"""
        if self.altura > 0:
            self.imc = self.peso / (self.altura ** 2)
        return self.imc
    
    def get_imc_classification(self):
        """Retorna la clasificación del IMC"""
        if self.imc is None:
            return None
        if self.imc < 18.5:
            return "Bajo peso"
        elif self.imc < 25:
            return "Normal"
        elif self.imc < 30:
            return "Sobrepeso"
        else:
            return "Obesidad"
    
    def is_critical_patient(self):
        """Determina si el paciente es crítico"""
        critical_conditions = [
            self.presion_sistolica and self.presion_sistolica > 180,
            self.glucosa and self.glucosa > 300,
            self.saturacion_oxigeno and self.saturacion_oxigeno < 85,
        ]
        return any(critical_conditions)
    
    def save(self, *args, **kwargs):
        # Calcular IMC automáticamente
        self.calculate_imc()
        
        # Determinar si es paciente crítico
        self.es_critico = self.is_critical_patient()
        
        # Normalizar sexo
        if self.sexo:
            self.sexo = self.sexo.upper()
        
        super().save(*args, **kwargs)


class ETLExecution(models.Model):
    STATUS_CHOICES = (
        ('pending', 'Pendiente'),
        ('running', 'En proceso'),
        ('completed', 'Completado'),
        ('error', 'Error'),
    )
    
    execution_id = models.CharField(max_length=50, unique=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    records_processed = models.IntegerField(default=0)
    records_loaded = models.IntegerField(default=0)
    records_failed = models.IntegerField(default=0)
    source_file = models.CharField(max_length=255, blank=True)
    error_message = models.TextField(blank=True)
    start_time = models.DateTimeField(auto_now_add=True)
    end_time = models.DateTimeField(null=True, blank=True)
    duration_seconds = models.FloatField(null=True, blank=True)
    
    class Meta:
        verbose_name = 'Ejecución ETL'
        verbose_name_plural = 'Ejecuciones ETL'
        db_table = 'etl_executions'
        ordering = ['-start_time']
    
    def __str__(self):
        return f"ETL {self.execution_id} - {self.status}"
