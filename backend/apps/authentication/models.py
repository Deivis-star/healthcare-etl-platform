from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    ROLE_CHOICES = (
        ('admin', 'Administrador'),
        ('doctor', 'Médico'),
        ('analyst', 'Analista'),
    )
    
    roles = models.CharField(max_length=20, choices=ROLE_CHOICES, default='analyst')
    phone = models.CharField(max_length=20, blank=True)
    specialty = models.CharField(max_length=100, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Usuario'
        verbose_name_plural = 'Usuarios'
        db_table = 'users'
    
    def __str__(self):
        return f"{self.get_full_name()} ({self.get_roles_display()})"
    
    def get_roles_display(self):
        return dict(self.ROLE_CHOICES).get(self.roles, self.roles)
