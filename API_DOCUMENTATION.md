# Healthcare ETL Platform - Documentación Completa

## 1. Descripción General

**Healthcare ETL Platform** (Plataforma Inteligente de Analítica Clínica para Detección de Riesgo Médico) es una solución FullStack que integra:

- **ETL Pipeline**: Proceso completo de extracción, transformación y carga de datos clínicos
- **Machine Learning**: Modelos predictivos para clasificación de riesgo médico
- **Analytics**: Análisis avanzado con KPIs y estadísticas clínicas
- **Dashboard**: Interfaz interactiva con visualizaciones en tiempo real
- **API REST**: Endpoints documentados con autenticación JWT

## 2. Arquitectura del Sistema

```
┌─────────────────────────────────────────────────────────┐
│                  Frontend Web                            │
│            (HTML5, Bootstrap5, Chart.js)                 │
├─────────────────────────────────────────────────────────┤
│              REST API (Django REST Framework)             │
├──────────────────┬──────────────────┬──────────────────┤
│  Authentication  │  Patients CRUD   │    ETL Module    │
│  (JWT/Login)     │  (Endpoints)     │  (Extract/Transf │
├──────────────────┼──────────────────┼──────────────────┤
│  ML Module       │  Analytics       │  Reports & Dash  │
│  (3 modelos)     │  (KPIs, Stats)   │  (Visualización) │
├─────────────────────────────────────────────────────────┤
│          PostgreSQL / MySQL Database                     │
│        (Pacientes, ETL Logs, Predictions)                │
└─────────────────────────────────────────────────────────┘
```

## 3. Especificaciones Implementadas

### 3.1 Modelos de Base de Datos

#### CustomUser (Autenticación)
- Roles: Admin, Doctor, Analyst
- Autenticación JWT
- Gestión de permisos

#### Paciente
- 22 campos clínicos
- Cálculo automático de IMC
- Clasificación de riesgo (Bajo, Medio, Alto, Crítico)
- Detección de pacientes críticos

#### ETLExecution
- Registro de ejecuciones del pipeline
- Estadísticas de procesamiento
- Logs y manejo de errores

#### MLModel
- Almacenamiento de modelos entrenados
- Métricas: Accuracy, Precision, Recall, F1-Score
- Confusión matrix

#### Prediction
- Historial de predicciones
- Probabilidades de riesgo
- Trazabilidad

### 3.2 ETL Pipeline

#### Fase EXTRACT
```python
- Generar dataset sintético (1,800 registros)
- Leer archivos CSV
- Registrar fuente de datos
```

#### Fase TRANSFORM
```python
- Eliminar duplicados (por id_paciente, nombres, apellidos, edad)
- Convertir tipos de datos
- Llenar valores NULL con mediana
- Normalizar diagnósticos (hipertencion → hipertensión)
- Calcular IMC: peso / altura²
- Clasificación de riesgo por score
```

#### Fase LOAD
```python
- Insert/Update en base de datos
- Registro de ETL execution
- Manejo de errores
- Estadísticas de carga
```

### 3.3 Problemas de Calidad de Datos Manejados

| Problema | Solución |
|----------|----------|
| Valores NULL | Imputación con mediana |
| Duplicados | Eliminación por combinación de campos |
| Tipos inconsistentes | Conversión con coerce |
| Valores extremos | Filtrado por rangos clínicos |
| Spellings inconsistentes | Mapeo normalizado |
| Valores atípicos | Detección y exclusión |

### 3.4 Machine Learning

#### Modelos Disponibles

**1. Logistic Regression**
- Algoritmo de regresión logística binaria
- Entrenamiento rápido
- Interpretable

**2. Decision Tree**
- Árbol de decisión (max_depth=10)
- No requiere normalización
- Fácil de interpretar

**3. Random Forest**
- 100 árboles de decisión
- Ensemble method
- Mayor precisión

#### Workflow ML
```
Dataset Limpio
    ↓
Selección de Features (14)
    ↓
Normalización (StandardScaler)
    ↓
Split 80/20 (Entrenamiento/Prueba)
    ↓
Entrenamiento
    ↓
Evaluación (Métricas)
    ↓
Predicción
    ↓
Almacenamiento
```

#### Features Usadas
- edad, peso, altura, imc
- presion_sistolica, presion_diastolica
- frecuencia_cardiaca, glucosa, colesterol
- saturacion_oxigeno, temperatura
- antecedentes_familiares, fumador, consumo_alcohol

#### Métricas Calculadas
- **Accuracy**: Precisión general
- **Precision**: TP/(TP+FP)
- **Recall**: TP/(TP+FN)
- **F1-Score**: Media armónica
- **Confusion Matrix**: TP, TN, FP, FN

### 3.5 KPIs Clínicos

| KPI | Descripción | Cálculo |
|-----|-------------|---------|
| Total Pacientes | Cantidad de registros | COUNT(*) |
| Pacientes Críticos | Con presión>180 O glucosa>300 O O2<85 | WHERE condition |
| Fumadores | Pacientes con fumador=True | COUNT WHERE |
| Hipertensos | Presión sistólica > 140 | COUNT WHERE |
| Diabéticos | Glucosa > 126 | COUNT WHERE |
| Edad Promedio | Media de edades | AVG(edad) |
| IMC Promedio | Media de IMC | AVG(imc) |

### 3.6 API REST Endpoints

#### Autenticación
```
POST   /api/auth/login/              - Obtener tokens JWT
POST   /api/auth/users/register/     - Registrar nuevo usuario
POST   /api/auth/refresh/            - Refrescar token
GET    /api/auth/users/me/           - Info del usuario actual
POST   /api/auth/users/change_password/ - Cambiar contraseña
```

#### Pacientes
```
GET    /api/pacientes/               - Listar todos
GET    /api/pacientes/{id}/          - Obtener detalle
POST   /api/pacientes/               - Crear paciente
PUT    /api/pacientes/{id}/          - Actualizar
DELETE /api/pacientes/{id}/          - Eliminar
GET    /api/pacientes/by_risk_level/ - Agrupar por riesgo
GET    /api/pacientes/critical_patients/ - Críticos
GET    /api/pacientes/statistics/    - Estadísticas
GET    /api/pacientes/by_gender/     - Por género
GET    /api/pacientes/by_age_range/  - Por rango edad
```

#### ETL
```
POST   /api/etl/run/                 - Ejecutar pipeline
GET    /api/etl/status/              - Estado actual
GET    /api/etl/history/             - Historial
POST   /api/etl/upload/              - Subir CSV
```

#### Machine Learning
```
POST   /api/ml/train/                - Entrenar modelo
GET    /api/ml/active_model/         - Modelo activo
GET    /api/ml/models/               - Todos los modelos
POST   /api/ml/predict/              - Predicción
```

#### Analytics
```
GET    /api/analytics/kpis/                      - KPIs principales
GET    /api/analytics/descriptive_statistics/    - Estadísticas
GET    /api/analytics/segmentation/              - Segmentación
GET    /api/analytics/risk_distribution/        - Distribución riesgos
GET    /api/analytics/top_diagnoses/            - Diagnósticos frecuentes
GET    /api/analytics/correlation_analysis/    - Correlaciones
GET    /api/analytics/critical_patients_detail/ - Detalle críticos
```

#### Dashboard
```
GET    /api/dashboard/overview/                - Resumen
GET    /api/dashboard/kpi_cards/               - Tarjetas KPI
GET    /api/dashboard/risk_distribution_chart/ - Chart riesgos
GET    /api/dashboard/demographic_distribution/ - Demográficos
GET    /api/dashboard/clinical_indicators/     - Indicadores
GET    /api/dashboard/trending_diagnoses/      - Diagnósticos trending
```

#### Reportes
```
GET    /api/reportes/                          - Listar reportes
POST   /api/reportes/generate_patients_report/ - Reporte pacientes
POST   /api/reportes/generate_risk_report/     - Reporte riesgos
GET    /api/reportes/my_reports/               - Mis reportes
```

## 4. Seguridad Implementada

- **JWT Authentication**: Tokens seguros con expiración
- **Role-Based Access Control**: Admin, Doctor, Analyst
- **CORS Configuration**: Orígenes permitidos configurables
- **Password Hashing**: Almacenamiento seguro de contraseñas
- **Data Validation**: Validación en todos los endpoints
- **CSRF Protection**: Django middleware habilitado
- **Input Sanitization**: Prevención de inyecciones

## 5. Flujo de Uso

### 5.1 Primer Uso

```
1. Registrar usuario o usar credenciales admin
2. Login para obtener JWT token
3. Ejecutar ETL con generate_new=true
4. Entrenar modelo ML
5. Acceder a dashboard
6. Generar reportes
```

### 5.2 Operación Diaria

```
1. Login con JWT
2. Revisar KPIs en dashboard
3. Identificar pacientes críticos
4. Generar reportes específicos
5. Hacer predicciones para nuevos pacientes
```

## 6. Variables de Entorno Requeridas

```bash
# Django
DEBUG=True
DJANGO_SECRET_KEY=secret-key-here

# Database
DB_NAME=healthcare_etl
DB_USER=postgres
DB_PASSWORD=password
DB_HOST=localhost
DB_PORT=5432

# CORS
CORS_ALLOWED_ORIGINS=http://localhost:3000
```

## 7. Errores Comunes y Soluciones

| Error | Causa | Solución |
|-------|-------|----------|
| Connection refused | PostgreSQL no corre | `sudo service postgresql start` |
| ModuleNotFoundError | Dependencies no instaladas | `pip install -r requirements.txt` |
| Invalid token | JWT expirado | Refrescar con /api/auth/refresh/ |
| 403 Forbidden | Sin permisos | Verificar roles del usuario |
| 404 Not Found | Recurso no existe | Verificar ID y existencia |

## 8. Performance y Optimización

- **Queryset Optimization**: select_related, prefetch_related
- **Database Indexing**: Índices en campos frecuentes
- **Caching**: Datos en memoria cuando es posible
- **Pagination**: 100 registros por página por defecto
- **Filtering**: Endpoints soportan búsqueda y ordenamiento

## 9. Extensiones Futuras

- Notificaciones por email para pacientes críticos
- Dashboard en tiempo real con WebSockets
- Integración con sistemas EHR externos
- APIs de terceros (wearables, IoT)
- Análisis predictivo avanzado
- Mobile app native

## 10. Testing

```bash
# Tests unitarios
python manage.py test

# Coverage
coverage run --source='.' manage.py test
coverage report

# API testing
# Usar Postman o curl
curl -X GET http://localhost:8000/api/pacientes/ \
  -H "Authorization: Bearer <token>"
```

## 11. Deployment

### Docker
```bash
docker build -f docker/Dockerfile -t healthcare-etl:latest .
docker run -p 8000:8000 healthcare-etl:latest
```

### Production
```bash
# Gunicorn
gunicorn config.wsgi:application --bind 0.0.0.0:8000

# Nginx reverse proxy
# Ver docker/nginx.conf
```

## 12. Soporte y Contacto

- **Documentación**: Ver SETUP_GUIDE.md
- **API Docs**: http://localhost:8000/api/docs/
- **Logs**: backend/logs/django.log
- **GitHub Issues**: Reportar bugs

---

**Versión**: 1.0.0  
**Última actualización**: Mayo 2026  
**Estado**: Producción Ready ✅
