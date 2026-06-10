from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PacienteViewSet, ETLExecutionViewSet

router = DefaultRouter()
router.register(r'', PacienteViewSet, basename='paciente')
router.register(r'etl-executions', ETLExecutionViewSet, basename='etl-execution')

urlpatterns = [
    path('', include(router.urls)),
]
