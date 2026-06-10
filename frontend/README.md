# Frontend - HealthAnalytics Platform

## Descripción

Frontend administrativo para la Plataforma Inteligente de Analítica Clínica. Incluye interfaz de login, dashboard con KPIs, gráficos interactivos, tablas de pacientes y funciones de exportación.

## Estructura de Archivos

```
frontend/
├── templates/
│   ├── index.html          # Página de login
│   └── dashboard.html      # Dashboard principal
├── static/
│   ├── css/
│   │   └── style.css       # Estilos CSS personalizados
│   └── js/
│       ├── main.js         # Funcionalidades principales
│       └── utils.js        # Utilidades y helpers
└── README.md               # Este archivo
```

## Páginas

### 1. Login (index.html)

**Ubicación:** `/` o `/login`

**Funcionalidades:**
- Autenticación de usuarios
- Validación de formulario
- Datos de prueba disponibles
- Diseño responsivo

**Credenciales de Prueba:**
```
Admin:
  Email: admin@health.com
  Password: admin123

Doctor:
  Email: doctor@health.com
  Password: doctor123

Analyst:
  Email: analyst@health.com
  Password: analyst123
```

**Características:**
- Interfaz intuitiva con gradientes
- Icono hospitalario
- Información de bienvenida
- Validación de campos

### 2. Dashboard (dashboard.html)

**Ubicación:** `/dashboard`

**Componentes:**

#### Navbar
- Logo y marca
- Navegación principal
- Dropdown de usuario
- Opción de cerrar sesión

#### KPI Cards (Tarjetas de Indicadores)
- **Total Pacientes:** 1,800
- **Pacientes Críticos:** 47
- **Pacientes Hipertensos:** 234
- **Accuracy ML:** 94.2%

#### Gráficos
1. **Distribución de Riesgo** (Gráfico de Barras)
   - Bajo: 450
   - Medio: 900
   - Alto: 403
   - Crítico: 47

2. **Clasificación por IMC** (Gráfico de Dona)
   - Bajo Peso
   - Normal
   - Sobrepeso
   - Obesidad

3. **Tendencia de Pacientes** (Gráfico de Línea - 7 días)
   - Evolución diaria del total de pacientes

4. **Pacientes por Diagnóstico** (Gráfico de Barras Horizontal)
   - Hipertensión
   - Diabetes
   - Obesidad
   - Asma
   - Otros

#### Tablas
- **Métricas de ML:** Accuracy, Precision, Recall, F1-Score
- **KPIs Médicos:** Diabéticos, Fumadores, Consumo de Alcohol
- **Pacientes Críticos:** Tabla con pacientes en estado crítico

#### Procesos ETL
- Historial de últimos procesos
- Estado de cada proceso
- Información de usuario y fecha

#### Botones de Descarga
- Reporte PDF
- Exportar a Excel
- Exportar a CSV
- Ejecutar ETL Nuevo

## Estilos CSS

### Variables Principales
```css
--primary-color: #0066cc
--secondary-color: #00a86b
--danger-color: #dc3545
--warning-color: #ff9800
--success-color: #28a745
--info-color: #17a2b8
```

### Clases Principales
- `.login-bg` - Fondo de login
- `.dashboard-container` - Contenedor principal
- `.kpi-card` - Tarjeta de KPI
- `.chart-card` - Tarjeta de gráfico
- `.table-card` - Tarjeta de tabla
- `.badge-risk-*` - Badges de riesgo

## JavaScript

### main.js - Funcionalidades Principales

```javascript
// Inicialización
document.addEventListener('DOMContentLoaded', initializeDashboard);

// Funciones principales
initializeDashboard()      // Inicializa dashboard
updateKPIs()               // Actualiza KPIs
setupEventListeners()      // Configura listeners
handleDownload()           // Maneja descargas
downloadPDF/Excel/CSV()    // Descarga reportes
executeETL()               // Ejecuta proceso ETL
filterTable()              // Filtra tablas
loadChartData()            // Carga datos
```

### utils.js - Utilidades

**Validación:**
- `isValidEmail()`
- `isValidPassword()`
- `isInRange()`

**Formato:**
- `formatDate()`, `formatTime()`, `formatDateTime()`
- `formatDecimal()`, `formatCurrency()`
- `formatTemperature()`, `formatBloodPressure()`, `formatOxySaturation()`

**Almacenamiento:**
- `setLocalStorage()`, `getLocalStorage()`, `removeLocalStorage()`, `clearLocalStorage()`

**Arrays:**
- `sortByProperty()`, `filterByProperty()`, `groupByProperty()`
- `getUniqueValues()`, `countOccurrences()`

**Cálculos Médicos:**
- `calculateIMC()`, `classifyIMC()`
- `calculateAge()`
- `classifyBloodPressure()`, `classifyGlucose()`
- `isCriticalPatient()`

**Estadísticas:**
- `calculateMean()`, `calculateMedian()`, `calculateStdDev()`
- `calculatePercentile()`

## Uso

### Instalación

1. Asegúrate de tener el backend corriendo en `http://localhost:8000`

2. Los archivos están en las siguientes rutas:
   - Templates: `templates/index.html`, `templates/dashboard.html`
   - CSS: `static/css/style.css`
   - JS: `static/js/main.js`, `static/js/utils.js`

### Configuración Django

En `backend/config/settings.py`:

```python
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [os.path.join(BASE_DIR, 'frontend/templates')],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

STATICFILES_DIRS = [
    os.path.join(BASE_DIR, 'frontend/static'),
]
```

### URLs Django

En `backend/config/urls.py`:

```python
from django.contrib import admin
from django.urls import path
from django.views.generic import TemplateView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', TemplateView.as_view(template_name='index.html'), name='home'),
    path('dashboard/', TemplateView.as_view(template_name='dashboard.html'), name='dashboard'),
    # APIs del backend
    path('api/', include('apps.urls')),
]
```

## Gráficos

Utilizamos **Chart.js** para los gráficos. Cada gráfico se inicializa en el script de la página:

```javascript
const ctx = document.getElementById('riskChart').getContext('2d');
new Chart(ctx, {
    type: 'bar',
    data: { /* datos */ },
    options: { /* opciones */ }
});
```

## Responsividad

El frontend es totalmente responsivo usando Bootstrap 5:
- Breakpoints: xs, sm, md, lg, xl, xxl
- Grid system de 12 columnas
- Componentes adaptables

## Iconos

Se utilizan iconos de **Font Awesome 6.4.0**:
- `<i class="fas fa-hospital"></i>` - Hospital
- `<i class="fas fa-heartbeat"></i>` - Latido del corazón
- `<i class="fas fa-users"></i>` - Usuarios
- etc.

## Notificaciones

El frontend incluye sistema de notificaciones:

```javascript
showSuccessNotification('Mensaje de éxito');
showErrorNotification('Mensaje de error');
```

## Exportación de Datos

### Descargar PDF
```javascript
downloadPDF();
```

### Descargar Excel
```javascript
downloadExcel();
```

### Descargar CSV
```javascript
downloadCSV();
```

## Integración con API

El frontend se conecta con las siguientes APIs:

```
GET  /api/dashboard/kpis/         - Obtener KPIs
GET  /api/dashboard/charts/       - Obtener datos de gráficos
GET  /api/pacientes/              - Listar pacientes
POST /api/etl/run/                - Ejecutar ETL
GET  /api/reportes/               - Obtener reportes
POST /api/predicciones/           - Realizar predicción
```

## Seguridad

- CSRF Protection habilitada
- JWT Token para autenticación
- Validación de entrada en cliente
- Sanitización de datos

## Performance

- Carga lazy de imágenes
- Minificación de CSS/JS
- Cache de localStorage para datos
- Debouncing en búsquedas

## Navegadores Soportados

- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+

## Troubleshooting

### Gráficos no se muestran
- Verificar que Chart.js esté cargado
- Revisar console para errores
- Verificar que el canvas tenga ID correcto

### Estilos no aplican
- Limpiar cache del navegador (Ctrl+Shift+Del)
- Verificar ruta de style.css
- Revisar que Bootstrap esté cargado

### AJAX no funciona
- Verificar CORS en backend
- Revisar que las URLs de API sean correctas
- Revisar token JWT en headers

## Desarrollo

### Agregar nuevo gráfico

1. Añadir canvas en HTML:
```html
<canvas id="newChart"></canvas>
```

2. Inicializar en JavaScript:
```javascript
const ctx = document.getElementById('newChart').getContext('2d');
new Chart(ctx, { /* configuración */ });
```

### Agregar nueva página

1. Crear HTML en `templates/`
2. Crear URLs en Django
3. Enlazar en navbar
4. Importar utils.js si es necesario

## Licencia

HealthAnalytics Platform © 2026

## Autor

Desarrollado para IPS HealthAnalytics

## Soporte

Para soporte técnico, contacta a: info@healthanalytics.com
