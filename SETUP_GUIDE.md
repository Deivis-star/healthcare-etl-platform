# Guía de Instalación y Configuración

## Healthcare ETL Platform - Plataforma Inteligente de Analítica Clínica

### Requisitos Previos

- Python 3.12+
- PostgreSQL 12+ (o MySQL 5.7+)
- pip
- Git
- Virtual Environment

### Instalación

#### 1. Clonar el Repositorio

```bash
git clone <repository-url>
cd healthcare-etl-platform
```

#### 2. Crear y Activar Entorno Virtual

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

#### 3. Instalar Dependencias

```bash
cd backend
pip install -r requirements.txt
```

#### 4. Configurar Variables de Entorno

```bash
cp .env.example .env
```

Editar `.env` con tus configuraciones:

```env
DEBUG=True
DB_NAME=healthcare_etl
DB_USER=postgres
DB_PASSWORD=tu_contraseña
DB_HOST=localhost
DB_PORT=5432
```

#### 5. Crear Base de Datos

**PostgreSQL:**
```bash
createdb healthcare_etl
```

#### 6. Ejecutar Migraciones

```bash
cd backend
python manage.py makemigrations
python manage.py migrate
```

#### 7. Crear Superusuario

```bash
python manage.py createsuperuser
```

Seguir las instrucciones para crear el admin:
- Username: admin
- Email: admin@example.com
- Password: (establecer contraseña segura)

#### 8. Ejecutar Servidor de Desarrollo

```bash
python manage.py runserver
```

El servidor estará disponible en: `http://localhost:8000`

### Primeros Pasos

#### 1. Acceder al Panel Admin

- URL: `http://localhost:8000/admin/`
- Usar credenciales del superusuario creado

#### 2. Generar Dataset ETL

```bash
# Via API
POST /api/etl/run/
{
    "generate_new": true
}
```

#### 3. Entrenar Modelo ML

```bash
POST /api/ml/train/
{
    "model_type": "random_forest"
}
```

#### 4. Acceder al Dashboard

- URL: `http://localhost:8000/`
- Usar credenciales de usuario registrado

### API Documentation

#### Autenticación

**Login:**
```bash
POST /api/auth/login/
{
    "username": "tu_usuario",
    "password": "tu_contraseña"
}
```

**Response:**
```json
{
    "access": "eyJ...",
    "refresh": "eyJ..."
}
```

#### Endpoints Principales

- **Autenticación**: `/api/auth/`
- **Pacientes**: `/api/pacientes/`
- **ETL**: `/api/etl/`
- **Machine Learning**: `/api/ml/`
- **Analytics**: `/api/analytics/`
- **Dashboard**: `/api/dashboard/`
- **Reportes**: `/api/reportes/`

#### Documentación Interactiva

- Swagger UI: `http://localhost:8000/api/docs/`
- ReDoc: `http://localhost:8000/api/redoc/`

### Estructura del Proyecto

```
healthcare-etl-platform/
├── backend/
│   ├── config/              # Configuración Django
│   ├── apps/
│   │   ├── authentication/  # Autenticación JWT
│   │   ├── patients/        # Gestión de pacientes
│   │   ├── etl/            # Pipeline ETL
│   │   ├── ml/             # Machine Learning
│   │   ├── analytics/      # Análitica
│   │   ├── dashboard/      # Dashboard
│   │   └── reports/        # Reportes
│   ├── static/             # Archivos estáticos
│   ├── templates/          # Plantillas HTML
│   ├── manage.py
│   └── requirements.txt
├── frontend/
│   ├── templates/
│   ├── static/
│   └── index.html
├── datasets/
│   └── dataset_clinico.csv
├── docs/
│   ├── architecture.md
│   └── database.sql
└── README.md
```

### Funcionalidades Principales

#### 1. ETL Pipeline
- Extracción de datos de CSV
- Transformación y limpieza de datos
- Carga a base de datos
- Manejo de datos duplicados y valores NULL
- Cálculo de IMC y clasificación de riesgo

#### 2. Machine Learning
- Entrenar modelos: Logistic Regression, Decision Tree, Random Forest
- Predicción de riesgo médico
- Evaluación con métricas: Accuracy, Precision, Recall, F1-Score

#### 3. Análitica
- KPIs médicos
- Estadísticas descriptivas
- Segmentación de pacientes
- Análisis de correlaciones

#### 4. Dashboard
- Visualización de KPIs
- Gráficos de riesgos
- Indicadores clínicos
- Tendencias

#### 5. Reportes
- Generar reportes en CSV, PDF, Excel
- Reporte de pacientes
- Reporte de riesgos
- Reporte de estadísticas

### Ejecución de ETL

#### Via Terminal

```bash
python manage.py shell
from apps.etl.etl_process import ETLPipeline

# Generar dataset
pipeline = ETLPipeline()
result = pipeline.run(generate_new=True)

# O procesar dataset existente
result = pipeline.run(generate_new=False, filepath='ruta/dataset.csv')
```

#### Via API

```bash
# Ejecutar ETL y generar dataset
curl -X POST http://localhost:8000/api/etl/run/ \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{"generate_new": true}'

# Ver historial
curl http://localhost:8000/api/etl/history/ \
  -H "Authorization: Bearer <token>"
```

### Testing

#### Ejecutar Tests

```bash
python manage.py test
```

#### Coverage

```bash
pip install coverage
coverage run --source='.' manage.py test
coverage report
```

### Deployment

#### Docker

```bash
docker build -f docker/Dockerfile -t healthcare-etl .
docker run -p 8000:8000 healthcare-etl
```

#### Docker Compose

```bash
docker-compose -f docker/docker-compose.yml up
```

#### Gunicorn

```bash
gunicorn config.wsgi:application --bind 0.0.0.0:8000
```

### Troubleshooting

#### Problema: Connection refused to PostgreSQL

**Solución:**
- Verificar que PostgreSQL está corriendo
- Chequear credenciales en `.env`
- Revisar puerto 5432

#### Problema: ModuleNotFoundError

**Solución:**
```bash
pip install -r requirements.txt
pip install --upgrade pip
```

#### Problema: SyntaxError en models.py

**Solución:**
```bash
python manage.py makemigrations
python manage.py migrate
```

### Soporte y Contribuciones

Para reportar problemas o contribuir:
1. Abrir un Issue en GitHub
2. Hacer un Fork del repositorio
3. Crear una rama para tu feature
4. Enviar Pull Request

### Licencia

Este proyecto está bajo licencia MIT.

### Contacto

Para preguntas o soporte, contactar a: support@healthanalytics.com
