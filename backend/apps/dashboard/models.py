from django.db import models

class DashboardData(models.Model):
    """Modelo para guardar datos del dashboard en caché"""
    
    DATA_TYPES = (
        ('kpis', 'KPIs'),
        ('risk_distribution', 'Distribución de Riesgos'),
        ('patient_stats', 'Estadísticas de Pacientes'),
    )
    
    data_type = models.CharField(max_length=50, choices=DATA_TYPES)
    data = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Dato Dashboard'
        verbose_name_plural = 'Datos Dashboard'
        db_table = 'dashboard_data'
    
    def __str__(self):
        return f"{self.data_type} - {self.updated_at}"
