# Healthcare ETL Platform - Technical Specifications

## 1. PROJECT OVERVIEW

### Project Name
**Plataforma Inteligente de Analítica Clínica para Detección de Riesgo Médico**
(Intelligent Clinical Analytics Platform for Medical Risk Detection)

### Organization
**HealthAnalytics IPS** - A recognized healthcare institution

### Project Type
Reto Técnico FullStack + Data Analytics + ETL + Machine Learning

### Difficulty Level
Intermediate – Advanced

### Target Audience
- FullStack Developers
- Data Analysts
- SENA Apprentices
- Systems Engineering Students
- AI and Data Science Specialists

---

## 2. PROJECT OBJECTIVES

### General Objective
Design, develop, and implement a FullStack web application using Python, Django, Pandas, and MySQL/PostgreSQL that allows:
- Execute a complete ETL process
- Clean and transform clinical data
- Analyze medical metrics
- Detect critical patients
- Predict disease risks
- Visualize information through interactive dashboards

### Problems to Solve
1. Poor quality of clinical data
2. Patient duplication
3. Inconsistent medical records
4. Lack of clinical indicators
5. Difficulty detecting high-risk patients
6. Absence of automation in predictive analysis

### System Functionality Goals
- Generate simulated clinical datasets
- Execute ETL automatically
- Classify patients by risk level
- Display clinical dashboards
- Execute medical predictions
- Generate reports
- Manage users and roles

---

## 3. TECHNICAL REQUIREMENTS

### Backend Technologies
- **Python** 3.12+
- **Django** Framework
- **Django REST Framework** (for API development)
- **Pandas** (data processing)
- **NumPy** (numerical operations)
- **Scikit-Learn** (machine learning)
- **JWT Authentication** (security)
- **Celery** (optional - task scheduling)

### Database
Choose one:
- **PostgreSQL** (recommended)
- **MySQL**

### Frontend Technologies
- **HTML5**
- **CSS3**
- **Bootstrap 5** (responsive design)
- **JavaScript**
- **Chart.js** or **Plotly** (data visualization)

### Complementary Tools
- **Docker** (optional - containerization)
- **Git/GitHub** (version control)
- **Swagger/OpenAPI** (API documentation)
- **Postman** (API testing)

---

## 4. ARCHITECTURE

### Architecture Type
Decoupled architecture based on:
- Backend API REST
- Frontend administrative interface
- Independent ETL module
- Analytics module
- Machine Learning engine

### System Architecture Diagram
```
┌────────────────────┐
│ Frontend Web       │
│ Dashboard Admin    │
└─────────┬──────────┘
          │
      REST APIs
          │
┌────────────────────────────────┐
│ Django Backend                 │
├────────────────────────────────┤
│ Authentication & Roles         │
│ ETL Engine                     │
│ Analytics Module               │
│ ML Prediction Module           │
│ Reporting Module               │
└────────────────────────────────┘
          │
    PostgreSQL/MySQL
          │
    ┌─────────────────┐
    │ Clinical DB     │
    └─────────────────┘
```

---

## 5. CLINICAL DATA MODEL & DATASET SPECIFICATIONS

### Dataset Overview
- **Total Records**: 1,800 simulated clinical records
- **Source**: Automatically generated with realistic inconsistencies
- **Includes**: Duplicate records, null values, incorrect data types, outliers, and spelling errors

### Required Database Fields

| Field | Data Type | Description |
|-------|-----------|-------------|
| id_paciente | Integer | Patient unique identifier |
| nombres | String | Patient first names |
| apellidos | String | Patient last names |
| edad | Integer | Patient age |
| sexo | String | Patient sex/gender |
| peso | Float | Patient weight (kg) |
| altura | Float | Patient height (m) |
| IMC | Float | Body Mass Index |
| presión_sistólica | Integer | Systolic blood pressure (mmHg) |
| presión_diastólica | Integer | Diastolic blood pressure (mmHg) |
| frecuencia_cardiaca | Integer | Heart rate (bpm) |
| glucosa | Float | Blood glucose (mg/dL) |
| colesterol | Float | Cholesterol level (mg/dL) |
| saturación_oxígeno | Float | Oxygen saturation (%) |
| temperatura | Float | Body temperature (°C) |
| antecedentes_familiares | Boolean | Family medical history |
| fumador | Boolean | Smoking status |
| consumo_alcohol | Boolean | Alcohol consumption |
| actividad_física | String | Physical activity level |
| diagnóstico_preliminar | String | Preliminary diagnosis |
| riesgo_enfermedad | String | Disease risk level |
| fecha_consulta | Date | Consultation date |

### Mandatory Data Quality Issues (For Testing)
The dataset intentionally includes:

#### Null Values
- glucosa = NULL
- peso = NULL
- Other missing values

#### Duplicates
- Repeated patient records

#### Incorrect Data Types
- edad = "Treinta" (should be integer)
- presión_sistólica = "Alta" (should be integer)

#### Atypical Values (Outliers)
- peso = 420 kg
- temperatura = 28°C

#### Spelling Errors
- "hipertensión"
- "hipertencion"
- "hipertensíon"

---

## 6. ETL PROCESS REQUIREMENTS

### Phase 1: EXTRACT (Extraction)

**Requirements:**
- Generate dataset automatically
- Export to CSV format
- Read external CSV files
- Register data source
- Track extraction time
- Generate extraction logs

**Expected Outputs:**
- Generated CSV file
- Extraction logs
- Execution time metrics

---

### Phase 2: TRANSFORM (Transformation)

#### Data Cleaning
- Eliminate duplicates
- Correct inconsistencies
- Validate clinical ranges
- Handle null values

#### Data Type Conversion
- edad → integer
- glucosa → float
- Other type conversions as needed

#### Normalization
Standardize:
- Diagnoses (spelling corrections)
- Gender/Sex values
- Categorical variables
- Activity level codes

#### Null Value Treatment (Choose Appropriate Method)
- Mean imputation
- Median imputation
- Mode imputation
- Clinical rules (domain-specific logic)

#### Risk Classification
Automatic risk classification into categories:
- **Bajo** (Low)
- **Medio** (Medium)
- **Alto** (High)
- **Crítico** (Critical)

#### BMI Calculation
Automatic calculation using formula:
$$IMC = \frac{peso}{altura^2}$$

#### BMI Classification
| BMI Range | Classification |
|-----------|----------------|
| < 18.5 | Bajo peso (Underweight) |
| 18.5–24.9 | Normal |
| 25–29.9 | Sobrepeso (Overweight) |
| > 30 | Obesidad (Obesity) |

---

### Phase 3: LOAD (Load)

**Requirements:**
- Insert cleaned data into database
- Register ETL logs
- Display traceability
- Generate ETL historical records
- Track execution time
- Log status and number of records processed

---

## 7. MACHINE LEARNING REQUIREMENTS

### Objective
Predict disease probability for patient risk assessment

### Mandatory ML Models (Implement at least one)
- Logistic Regression
- Decision Tree
- Random Forest

### Predictive Variables (Features)
- IMC (Body Mass Index)
- Edad (Age)
- Glucosa (Blood glucose)
- Colesterol (Cholesterol)
- Presión arterial (Blood pressure)
- Frecuencia cardiaca (Heart rate)
- Fumador (Smoking status)
- Other clinical indicators

### ML Workflow
```
Dataset Limpio (Clean Dataset)
         ↓
  Preprocesamiento (Preprocessing)
         ↓
  Entrenamiento (Training)
         ↓
  Evaluación (Evaluation)
         ↓
  Predicción (Prediction)
         ↓
  Dashboard Visualization
```

### Mandatory ML Metrics
The system must display:
- **Accuracy**: Percentage of correct predictions
  $$Accuracy = \frac{Predicciones\ Correctas}{Total\ Predicciones}$$
- **Precision**: Ratio of true positives to predicted positives
- **Recall**: Ratio of true positives to actual positives
- **F1-Score**: Harmonic mean of precision and recall
- **Confusion Matrix**: TP, TN, FP, FN breakdown

---

## 8. DATA ANALYTICS REQUIREMENTS

### Descriptive Statistics
Calculate and display:
- Mean (Media)
- Median (Mediana)
- Mode (Moda)
- Standard Deviation (Desviación estándar)

### Medical KPIs (Key Performance Indicators)
- Number of critical patients
- Number of hypertensive patients
- Number of diabetic patients
- Number of smoking patients
- Average risk level

### Patient Segmentation
Segment patients by:
- Age (Edad)
- Sex/Gender (Sexo)
- Risk Level (Riesgo)
- Diagnosis (Diagnóstico)
- BMI Category (Categoría IMC)

### Critical Patient Detection
Flag patients with any of these conditions:
- Systolic Pressure > 180 mmHg
- Glucose > 300 mg/dL
- Oxygen Saturation < 85%

---

## 9. FRONTEND & DASHBOARD REQUIREMENTS

### Dashboard Features
Display:
- Total number of records processed
- Clinical risk overview
- KPIs dashboard
- ML predictions results
- ETL processes executed
- Patient statistics

### Mandatory Graphs/Charts
- Bar charts (for distributions)
- Line charts (for trends)
- Pie charts (for proportions)
- Heatmaps (for correlations)
- Trend analysis visualizations

### Additional Frontend Functionality
- **Manual CSV Upload**
  - Allow users to upload new datasets
  - Validate file format
  - Execute ETL automatically on uploaded data

- **Data Export Options**
  - Export to PDF
  - Export to Excel
  - Export to CSV

- **ETL History Tracking**
  - Display execution date
  - Show which user executed
  - Number of records processed
  - Execution time
  - Process status

---

## 10. AUTHENTICATION & SECURITY REQUIREMENTS

### Security Implementation
- **Login System**: User authentication
- **JWT Token Authentication**: Stateless session management
- **Role-Based Access Control**: Different permissions per role
- **Data Validation**: Input sanitization
- **CSRF Protection**: Cross-site request forgery prevention
- **Data Sanitization**: XSS attack prevention

### User Roles & Permissions

| Role | Functions |
|------|-----------|
| **Administrator** | Complete system management, user management, system configuration |
| **Médico** (Doctor) | View clinical data, patient information, predictions |
| **Analista** (Analyst) | ETL execution, data analytics, report generation |

### Role Assignment Rules
- Each user must have one or more roles
- Different roles have different data visibility levels
- Administrators have full system access

---

## 11. API ENDPOINTS (REST)

### Mandatory API Routes

#### Authentication
```
POST /api/auth/login/
GET  /api/auth/logout/
POST /api/auth/refresh/
```

#### Patients
```
GET    /api/pacientes/
GET    /api/pacientes/<id>/
POST   /api/pacientes/
PUT    /api/pacientes/<id>/
DELETE /api/pacientes/<id>/
```

#### ETL Operations
```
POST /api/etl/run/
GET  /api/etl/status/
GET  /api/etl/history/
POST /api/etl/upload/
```

#### Reports
```
GET  /api/reportes/
POST /api/reportes/generar/
GET  /api/reportes/<id>/
```

#### Predictions
```
POST /api/predicciones/
GET  /api/predicciones/<id_paciente>/
```

#### Dashboard
```
GET /api/dashboard/kpis/
GET /api/dashboard/estadisticas/
GET /api/dashboard/riesgos/
```

---

## 12. PROJECT STRUCTURE

```
healthcare-etl-platform/
│
├── backend/
│   ├── config/
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── wsgi.py
│   │   └── asgi.py
│   │
│   ├── apps/
│   │   ├── authentication/
│   │   │   ├── models.py
│   │   │   ├── views.py
│   │   │   ├── serializers.py
│   │   │   └── urls.py
│   │   │
│   │   ├── etl/
│   │   │   ├── etl_process.py
│   │   │   ├── models.py
│   │   │   ├── views.py
│   │   │   └── urls.py
│   │   │
│   │   ├── analytics/
│   │   │   ├── models.py
│   │   │   ├── views.py
│   │   │   ├── serializers.py
│   │   │   └── urls.py
│   │   │
│   │   ├── ml/
│   │   │   ├── train_model.py
│   │   │   ├── models.py
│   │   │   ├── views.py
│   │   │   └── urls.py
│   │   │
│   │   ├── dashboard/
│   │   │   ├── models.py
│   │   │   ├── views.py
│   │   │   └── urls.py
│   │   │
│   │   └── reports/
│   │       ├── models.py
│   │       ├── views.py
│   │       └── urls.py
│   │
│   ├── requirements.txt
│   ├── manage.py
│   └── .env.example
│
├── frontend/
│   ├── templates/
│   │   ├── base.html
│   │   ├── dashboard.html
│   │   ├── login.html
│   │   ├── patients.html
│   │   ├── reports.html
│   │   └── analytics.html
│   │
│   ├── static/
│   │   ├── css/
│   │   │   ├── style.css
│   │   │   └── bootstrap-custom.css
│   │   │
│   │   └── js/
│   │       ├── dashboard.js
│   │       ├── charts.js
│   │       └── etl.js
│   │
│   └── dashboard/
│       └── index.html
│
├── datasets/
│   ├── dataset_clinico.csv
│   └── processed_data.csv
│
├── docs/
│   ├── architecture.md
│   ├── api_documentation.md
│   ├── database.sql
│   └── setup_guide.md
│
├── docker/
│   ├── Dockerfile
│   ├── docker-compose.yml
│   └── nginx.conf
│
├── .github/
│   └── workflows/
│       └── ci-cd.yml
│
├── .gitignore
├── README.md
└── LICENSE
```

---

## 13. NON-FUNCTIONAL REQUIREMENTS

### Scalability
The solution must support:
- Thousands of records
- Concurrent processing
- Multiple simultaneous users
- Horizontal scaling capability

### Performance
- ETL processing should be optimized for large datasets
- Dashboard loading time < 2 seconds
- API response time < 500ms

### Security
- Implement data validation
- CSRF protection enabled
- Data sanitization for all inputs
- Role-based access control (RBAC)
- Encrypted password storage
- Secure authentication tokens

### Code Quality
Apply:
- Clean architecture principles
- Separation of concerns
- Modular code design
- SOLID principles
- Environment variables for configuration
- Code comments and documentation

---

## 14. DELIVERABLES

### Required Deliverables

#### 1. Source Code
- Functional GitHub repository
- Clean, documented code
- Meaningful commit history
- .gitignore properly configured

#### 2. Database
- Complete SQL script for schema creation
- Database model documentation
- Seed data for testing

#### 3. ETL Execution Evidence
- Execution logs
- Screenshots of successful ETL runs
- Performance reports
- Sample data before/after transformation

#### 4. Technical Documentation
- **Installation Guide**: Step-by-step setup instructions
- **Architecture Documentation**: System design and component interactions
- **API Documentation**: Detailed endpoint descriptions with examples
- **Database Schema**: ER diagrams and field specifications
- **Deployment Guide**: Production deployment instructions
- **Dependencies**: List of all required packages and versions

#### 5. Testing Evidence
- Unit test cases
- Integration tests
- ETL validation tests
- ML model evaluation metrics

#### 6. Deployment
- Docker configuration files
- Environment configuration templates
- CI/CD pipeline setup

---

## 15. CRITICAL SUCCESS FACTORS

### Must Have Features (MVP)
1. Complete ETL pipeline working end-to-end
2. Data cleaning and transformation for all identified issues
3. Risk classification system operational
4. At least one ML model trained and evaluated
5. Basic dashboard with key metrics
6. User authentication and role-based access
7. REST API endpoints documented

### Nice to Have Features
1. Celery task scheduling for async ETL
2. Advanced data visualization
3. Email alerts for critical patients
4. Patient historical data tracking
5. Advanced ML models (ensemble methods)
6. Real-time data updates
7. Mobile-responsive dashboard

---

## 16. TESTING REQUIREMENTS

### Unit Testing
- Test individual functions and utilities
- Test data transformation rules
- Test API endpoints

### Integration Testing
- Test ETL pipeline end-to-end
- Test API with database interactions
- Test authentication flow

### Data Validation Testing
- Verify data quality improvements
- Validate risk calculations
- Verify ML predictions

---

## 17. DEPLOYMENT REQUIREMENTS

### Development Environment
- Python 3.12+ with virtual environment
- Django development server
- Local database (PostgreSQL/MySQL)
- Git version control

### Production Environment
- Docker containerization (recommended)
- Gunicorn/WSGI server
- Nginx reverse proxy
- PostgreSQL database
- Static file serving configuration

---

## 18. TIMELINE & MILESTONES

### Phase 1: Setup & Data Preparation (Week 1)
- Project setup and repository creation
- Database schema design
- Dataset generation and analysis

### Phase 2: ETL Implementation (Week 2-3)
- Extract phase
- Transform phase with all data cleaning rules
- Load phase with database integration

### Phase 3: Backend & APIs (Week 3-4)
- Authentication system
- REST API endpoints
- Database models and serializers

### Phase 4: Analytics & ML (Week 4-5)
- Descriptive statistics implementation
- KPI calculations
- ML model training and evaluation

### Phase 5: Frontend & Dashboard (Week 5-6)
- Dashboard templates
- Interactive charts and visualizations
- User interface implementation

### Phase 6: Testing & Documentation (Week 6-7)
- Comprehensive testing
- Bug fixes
- Documentation completion
- Deployment

---

## 19. ADDITIONAL NOTES

- The system must handle real-world data quality issues as specified
- All field validations should have clinical context
- The platform should be extensible for future features
- Code should follow Python and Django best practices
- All APIs should include proper error handling and validation
- The dashboard should be user-friendly for non-technical medical staff

---

**Document Version**: 1.0
**Date**: May 28, 2026
**Source**: Reto Técnico Analítica Datos Desarrollo FullStack.pdf
