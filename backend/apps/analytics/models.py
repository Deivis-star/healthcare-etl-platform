
from django.db import models

class Paciente(models.Model):
    nombres = models.CharField(max_length=100)
    apellidos = models.CharField(max_length=100)
    edad = models.IntegerField()
    sexo = models.CharField(max_length=20)
    peso = models.FloatField()
    altura = models.FloatField()
    imc = models.FloatField()
    glucosa = models.FloatField()
    colesterol = models.FloatField()
    riesgo_enfermedad = models.CharField(max_length=30)

    def __str__(self):
        return f"{self.nombres} {self.apellidos}"
