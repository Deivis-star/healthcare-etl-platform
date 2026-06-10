
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from apps.analytics.views import PacienteViewSet

router = DefaultRouter()
router.register(r'pacientes', PacienteViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
]
