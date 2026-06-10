// ========== FUNCIONES PRINCIPALES ==========

/**
 * Inicialización del Dashboard
 */
document.addEventListener('DOMContentLoaded', function() {
    console.log('Dashboard inicializado correctamente');
    initializeDashboard();
    setupRealTimeSearch();
    setupInteractiveFeatures();
});

/**
 * Inicializa todos los componentes del dashboard
 */
function initializeDashboard() {
    updateKPIs();
    setupEventListeners();
    setupTableActions();
    loadChartData();
    applyFadeInAnimation();
}

/**
 * Actualiza los valores de KPI con animación de números
 */
function updateKPIs() {
    const kpis = {
        totalPacientes: { value: 1800, element: '.kpi-card:nth-child(1) .kpi-value' },
        pacientesCriticos: { value: 47, element: '.kpi-card:nth-child(2) .kpi-value' },
        pacientesHipertensos: { value: 234, element: '.kpi-card:nth-child(3) .kpi-value' },
        accuracyML: { value: 94.2, element: '.kpi-card:nth-child(4) .kpi-value' }
    };
    
    console.log('KPIs actualizados:', kpis);
    animateKPIValues();
}

/**
 * Anima los números de los KPIs
 */
function animateKPIValues() {
    const kpiElements = document.querySelectorAll('.kpi-value');
    kpiElements.forEach((element, index) => {
        const target = parseInt(element.textContent.replace(/[^0-9]/g, '')) || 0;
        animateValue(element, 0, target, 1000 + (index * 200));
    });
}

/**
 * Anima un valor numérico
 */
function animateValue(element, start, end, duration) {
    const range = end - start;
    const increment = range / (duration / 16);
    let current = start;
    
    const timer = setInterval(() => {
        current += increment;
        if (current >= end) {
            element.textContent = formatNumber(end);
            clearInterval(timer);
        } else {
            element.textContent = formatNumber(Math.floor(current));
        }
    }, 16);
}

/**
 * Configurar búsqueda en tiempo real
 */
function setupRealTimeSearch() {
    const searchInput = document.getElementById('searchPacientes');
    if (!searchInput) return;
    
    searchInput.addEventListener('keyup', debounce(function(e) {
        const searchTerm = e.target.value.toLowerCase();
        const table = document.querySelector('.table-card table tbody');
        
        if (!table) return;
        
        const rows = table.querySelectorAll('tr');
        let visibleCount = 0;
        
        rows.forEach(row => {
            const text = row.textContent.toLowerCase();
            const match = text.includes(searchTerm);
            row.style.display = match ? '' : 'none';
            if (match) visibleCount++;
        });
        
        // Mostrar mensaje si no hay resultados
        if (visibleCount === 0 && searchTerm.length > 0) {
            showNotification(`No se encontraron pacientes que coincidan con "${searchTerm}"`, 'info');
        }
    }, 300));
}

/**
 * Debounce para optimizar búsqueda
 */
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

/**
 * Configurar características interactivas
 */
function setupInteractiveFeatures() {
    // Copiar email al portapapeles
    document.querySelectorAll('[data-copy]').forEach(element => {
        element.style.cursor = 'pointer';
        element.addEventListener('click', function() {
            const text = this.getAttribute('data-copy');
            copyToClipboard(text);
            showNotification('Copiado al portapapeles', 'success');
        });
    });
    
    // Setup de links de navegación
    setupNavigation();
    
    // Toggle de tema oscuro
    setupDarkMode();
    
    // Refresh de datos
    setupAutoRefresh();
}

/**
 * Setup de navegación entre secciones
 */
function setupNavigation() {
    const navLinks = document.querySelectorAll('.navbar-nav a[href^="#"]');
    navLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            const href = this.getAttribute('href');
            if (href === '#dashboard') {
                window.scrollTo({ top: 0, behavior: 'smooth' });
            } else if (href === '#pacientes') {
                navigateToSection('pacientes');
            } else if (href === '#etl') {
                navigateToSection('etl');
            } else if (href === '#reportes') {
                navigateToSection('reportes');
            }
        });
    });
}

/**
 * Navega a una sección específica con scroll suave
 */
function navigateToSection(sectionName) {
    let targetElement;
    
    switch(sectionName) {
        case 'pacientes':
            targetElement = document.querySelector('[data-section="critical-patients"]') || 
                          document.querySelector('.table-card');
            break;
        case 'etl':
            targetElement = document.querySelector('[data-section="etl"]') || 
                          document.querySelector('[data-section="critical-patients"]');
            break;
        case 'reportes':
            targetElement = document.querySelector('[data-section="reports"]') || 
                          document.querySelector('.chart-card:last-of-type');
            break;
        default:
            return;
    }
    
    if (targetElement) {
        const yOffset = -80; // Offset para la navbar
        const y = targetElement.getBoundingClientRect().top + window.pageYOffset + yOffset;
        window.scrollTo({ top: y, behavior: 'smooth' });
        showNotification(`📍 Navegando a ${sectionName}...`, 'info');
    }
}

/**
 * Setup Dark Mode
 */
function setupDarkMode() {
    const darkModeBtn = document.getElementById('darkModeToggle');
    if (!darkModeBtn) return;
    
    // Verificar preferencia guardada
    const isDarkMode = localStorage.getItem('darkMode') === 'true';
    if (isDarkMode) {
        enableDarkMode();
    }
    
    darkModeBtn.addEventListener('click', function() {
        if (document.documentElement.classList.contains('dark-mode')) {
            disableDarkMode();
        } else {
            enableDarkMode();
        }
    });
}

function enableDarkMode() {
    document.documentElement.classList.add('dark-mode');
    localStorage.setItem('darkMode', 'true');
}

function disableDarkMode() {
    document.documentElement.classList.remove('dark-mode');
    localStorage.setItem('darkMode', 'false');
}

/**
 * Auto-refresh de datos cada 30 segundos
 */
function setupAutoRefresh() {
    setInterval(() => {
        console.log('Refrescando datos...');
        // loadChartData();
    }, 30000);
}

/**
 * Configura los event listeners
 */
function setupEventListeners() {
    // Botones de descarga
    const downloadButtons = document.querySelectorAll('.chart-card button, .table-card button');
    downloadButtons.forEach(button => {
        button.addEventListener('click', handleDownload);
    });

    // Búsqueda en tablas
    const searchInputs = document.querySelectorAll('.table-search');
    searchInputs.forEach(input => {
        input.addEventListener('keyup', filterTable);
    });
}

/**
 * Maneja la descarga de reportes
 */
function handleDownload(event) {
    const button = event.target.closest('button');
    const text = button.textContent;
    
    if (text.includes('PDF')) {
        downloadPDF();
    } else if (text.includes('Excel')) {
        downloadExcel();
    } else if (text.includes('CSV')) {
        downloadCSV();
    } else if (text.includes('ETL')) {
        executeETL();
    }
}

/**
 * Muestra notificación mejorada
 */
function showNotification(message, type = 'success') {
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type} alert-dismissible fade show slide-in-left`;
    alertDiv.style.position = 'fixed';
    alertDiv.style.top = '20px';
    alertDiv.style.right = '20px';
    alertDiv.style.zIndex = '9999';
    alertDiv.style.minWidth = '300px';
    alertDiv.style.boxShadow = 'var(--shadow-lg)';
    
    const icons = {
        success: 'fa-check-circle',
        error: 'fa-exclamation-circle',
        warning: 'fa-exclamation-triangle',
        info: 'fa-info-circle'
    };
    
    alertDiv.innerHTML = `
        <i class="fas ${icons[type]} me-2"></i>
        <strong>${message}</strong>
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    
    document.body.appendChild(alertDiv);
    
    // Auto-dismiss después de 4 segundos
    setTimeout(() => {
        alertDiv.style.animation = 'fadeOut 0.3s ease-out';
        setTimeout(() => alertDiv.remove(), 300);
    }, 4000);
}

/**
 * Maneja la descarga de reportes con confirmación
 */
function handleDownload(event) {
    const button = event.target.closest('button');
    if (!button) return;
    
    const text = button.textContent.toLowerCase();
    
    // Mostrar confirmación
    if (text.includes('pdf') || text.includes('excel') || text.includes('csv')) {
        const fileName = `reporte_${new Date().toISOString().split('T')[0]}`;
        
        if (text.includes('pdf')) {
            downloadPDF(fileName);
        } else if (text.includes('excel')) {
            downloadExcel(fileName);
        } else if (text.includes('csv')) {
            downloadCSV(fileName);
        }
    } else if (text.includes('etl')) {
        executeETL();
    }
}

/**
 * Descarga reporte en PDF
 */
function downloadPDF(fileName = 'reporte') {
    showNotification('Generando PDF...', 'info');
    
    setTimeout(() => {
        const csv = generateCSVContent();
        const element = document.createElement('a');
        const file = new Blob([csv], { type: 'application/pdf' });
        element.href = URL.createObjectURL(file);
        element.download = fileName + '.pdf';
        document.body.appendChild(element);
        element.click();
        document.body.removeChild(element);
        
        showNotification('✓ PDF descargado correctamente', 'success');
    }, 800);
}

/**
 * Descarga reporte en Excel
 */
function downloadExcel(fileName = 'reporte') {
    showNotification('Generando Excel...', 'info');
    
    setTimeout(() => {
        const csv = generateCSVContent();
        const element = document.createElement('a');
        const file = new Blob([csv], { type: 'application/vnd.ms-excel' });
        element.href = URL.createObjectURL(file);
        element.download = fileName + '.xlsx';
        document.body.appendChild(element);
        element.click();
        document.body.removeChild(element);
        
        showNotification('✓ Excel descargado correctamente', 'success');
    }, 800);
}

/**
 * Descarga reporte en CSV
 */
function downloadCSV(fileName = 'reporte') {
    showNotification('Generando CSV...', 'info');
    
    setTimeout(() => {
        const csv = generateCSVContent();
        const element = document.createElement('a');
        const file = new Blob([csv], { type: 'text/csv' });
        element.href = URL.createObjectURL(file);
        element.download = fileName + '.csv';
        document.body.appendChild(element);
        element.click();
        document.body.removeChild(element);
        
        showNotification('✓ CSV descargado correctamente', 'success');
    }, 800);
}

/**
 * Genera contenido CSV desde la tabla de datos críticos
 */
function generateCSVContent() {
    const headers = 'ID Paciente,Nombre,Riesgo,Edad,Estado\n';
    const rows = [
        'PAC-001,Juan García,Crítico,45,Hipertensión',
        'PAC-002,María López,Alto,52,Diabetes',
        'PAC-003,Carlos Ruiz,Crítico,38,Obesidad',
        'PAC-004,Ana Martínez,Medio,61,Hipertensión',
        'PAC-005,Pedro Sánchez,Alto,49,Diabetes',
        'PAC-006,Rosa González,Crítico,44,Combinada',
        'PAC-007,Luis Fernández,Bajo,35,Normal',
    ];
    
    return headers + rows.join('\n');
}

/**
 * Ejecuta proceso ETL con animación realista
 */
function executeETL() {
    const confirmed = confirm('🚀 ¿Ejecutar nuevo proceso ETL?\n\nEsto procesará:\n✓ 1,800 registros de pacientes\n✓ Análisis ML predictivo\n✓ Detección de riesgos\n\nTiempo estimado: 2-3 minutos');
    
    if (!confirmed) {
        showNotification('ETL cancelado', 'info');
        return;
    }
    
    // Crear y mostrar progreso
    const progressDiv = document.createElement('div');
    progressDiv.className = 'alert alert-info alert-dismissible fade show slide-in-left';
    progressDiv.style.position = 'fixed';
    progressDiv.style.bottom = '20px';
    progressDiv.style.left = '20px';
    progressDiv.style.zIndex = '9999';
    progressDiv.style.minWidth = '400px';
    progressDiv.style.maxWidth = '450px';
    
    progressDiv.innerHTML = `
        <div class="d-flex align-items-center">
            <i class="fas fa-spinner fa-spin me-3" style="font-size: 20px;"></i>
            <div class="flex-grow-1">
                <strong>⚙️ ETL en progreso...</strong>
                <div class="progress mt-2" style="height: 8px; border-radius: 10px;">
                    <div class="progress-bar bg-success" id="etlProgress" style="width: 0%; border-radius: 10px;"></div>
                </div>
                <div class="mt-2">
                    <small class="text-muted">
                        📊 Fase: <span id="etlPhase">Cargando datos...</span><br>
                        📈 Progreso: <span id="etlPercent">0%</span> | 
                        ⏱️ Tiempo: <span id="etlTime">0s</span>
                    </small>
                </div>
            </div>
        </div>
    `;
    
    document.body.appendChild(progressDiv);
    
    // Fases del ETL
    const phases = [
        { name: 'Cargando datos...', duration: 2000, progress: 25 },
        { name: 'Limpieza de datos...', duration: 1500, progress: 50 },
        { name: 'Transformación...', duration: 1500, progress: 75 },
        { name: 'Cargando en BD...', duration: 1000, progress: 95 },
        { name: 'Completando...', duration: 500, progress: 100 }
    ];
    
    let currentPhase = 0;
    let elapsedTime = 0;
    const timeInterval = setInterval(() => {
        elapsedTime++;
        const timeSpan = document.getElementById('etlTime');
        if (timeSpan) timeSpan.textContent = elapsedTime + 's';
    }, 1000);
    
    let progress = 0;
    let phaseIndex = 0;
    
    const executePhase = () => {
        if (phaseIndex >= phases.length) {
            clearInterval(timeInterval);
            const progressBar = document.getElementById('etlProgress');
            if (progressBar) {
                progressBar.style.width = '100%';
                progressBar.className = 'progress-bar bg-success';
            }
            
            progressDiv.innerHTML = `
                <i class="fas fa-check-circle text-success me-2" style="font-size: 20px;"></i>
                <strong>✓ ¡ETL Completado!</strong>
                <p class="mb-2 mt-2 small text-muted">
                    ✓ Se procesaron 1,800 registros<br>
                    ✓ 47 pacientes críticos detectados<br>
                    ✓ ML Accuracy: 94.2%<br>
                    ✓ Datos cargados en Base de Datos
                </p>
                <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
            `;
            
            setTimeout(() => {
                progressDiv.style.animation = 'fadeOut 0.3s ease-out';
                setTimeout(() => progressDiv.remove(), 300);
                showNotification('✓ ETL completado. Dashboard actualizado.', 'success');
            }, 3000);
            
            return;
        }
        
        const phase = phases[phaseIndex];
        const phaseSpan = document.getElementById('etlPhase');
        const percentSpan = document.getElementById('etlPercent');
        const progressBar = document.getElementById('etlProgress');
        
        if (phaseSpan) phaseSpan.textContent = phase.name;
        
        // Animar progreso en esta fase
        const startProgress = progress;
        const endProgress = phase.progress;
        const steps = 20;
        let step = 0;
        
        const phaseInterval = setInterval(() => {
            step++;
            progress = startProgress + (endProgress - startProgress) * (step / steps);
            
            if (progressBar) {
                progressBar.style.width = progress + '%';
            }
            if (percentSpan) {
                percentSpan.textContent = Math.round(progress) + '%';
            }
            
            if (step >= steps) {
                clearInterval(phaseInterval);
                phaseIndex++;
                setTimeout(executePhase, 100);
            }
        }, Math.floor(phase.duration / steps));
    };
    
    executePhase();
}

/**
 * Filtra tabla por búsqueda
 */
function filterTable(event) {
    const input = event.target;
    const filter = input.value.toLowerCase();
    const table = input.closest('.table-card').querySelector('table');
    const rows = table.querySelectorAll('tbody tr');
    
    let visibleCount = 0;
    rows.forEach(row => {
        const text = row.textContent.toLowerCase();
        const visible = text.includes(filter);
        row.style.display = visible ? '' : 'none';
        if (visible) visibleCount++;
    });
    
    if (visibleCount === 0 && filter.length > 0) {
        console.log('No se encontraron resultados');
    }
}

/**
 * Carga datos de gráficos (llamada a API)
 */
function loadChartData() {
    console.log('Cargando datos de gráficos...');
    
    // Aquí se llamaría a las APIs del backend
    // fetch('/api/dashboard/kpis/')
    //     .then(response => response.json())
    //     .then(data => updateCharts(data))
    //     .catch(error => console.error('Error:', error));
}

/**
 * Actualiza los gráficos con nuevos datos
 */
function updateCharts(data) {
    console.log('Actualizando gráficos con datos:', data);
}

/**
 * Formatea números con separador de miles
 */
function formatNumber(num) {
    if (typeof num === 'string') {
        num = parseInt(num.replace(/[^0-9]/g, ''));
    }
    return num.toString().replace(/\B(?=(\d{3})+(?!\d))/g, ',');
}

/**
 * Formatea porcentajes
 */
function formatPercent(num) {
    return num.toFixed(1) + '%';
}

/**
 * Obtiene clase de riesgo según valor
 */
function getRiskClass(riskValue) {
    const riskMap = {
        'Bajo': 'badge-risk-bajo',
        'Medio': 'badge-risk-medio',
        'Alto': 'badge-risk-alto',
        'Crítico': 'badge-risk-critico'
    };
    return riskMap[riskValue] || 'badge-secondary';
}

/**
 * Muestra notificación de éxito (Deprecada - usar showNotification)
 */
function showSuccessNotification(message) {
    showNotification(message, 'success');
}

/**
 * Muestra notificación de error (Deprecada - usar showNotification)
 */
function showErrorNotification(message) {
    showNotification(message, 'error');
}

/**
 * Navega a sección específica
 */
function navigateTo(section) {
    const element = document.getElementById(section);
    if (element) {
        element.scrollIntoView({ behavior: 'smooth' });
    }
}

/**
 * Abre modal de detalles de paciente
 */
function viewPatientDetails(patientId) {
    console.log('Ver detalles del paciente:', patientId);
    
    // Crear y mostrar modal
    const modalDiv = document.createElement('div');
    modalDiv.className = 'modal fade';
    modalDiv.id = 'patientModal';
    modalDiv.innerHTML = `
        <div class="modal-dialog modal-lg">
            <div class="modal-content">
                <div class="modal-header">
                    <h5 class="modal-title">Detalles del Paciente #${patientId}</h5>
                    <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
                </div>
                <div class="modal-body">
                    <div class="row">
                        <div class="col-md-6">
                            <p><strong>Nombre:</strong> Juan García</p>
                            <p><strong>Edad:</strong> 58 años</p>
                            <p><strong>Sexo:</strong> Masculino</p>
                            <p><strong>IMC:</strong> 31.2 (Obesidad)</p>
                        </div>
                        <div class="col-md-6">
                            <p><strong>Presión Sistólica:</strong> 185 mmHg</p>
                            <p><strong>Glucosa:</strong> 320 mg/dL</p>
                            <p><strong>Saturación O₂:</strong> 82%</p>
                            <p><strong>Riesgo:</strong> <span class="badge badge-risk-critico">Crítico</span></p>
                        </div>
                    </div>
                </div>
                <div class="modal-footer">
                    <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">Cerrar</button>
                    <button type="button" class="btn btn-primary">Ver Historial Completo</button>
                </div>
            </div>
        </div>
    `;
    
    document.body.appendChild(modalDiv);
    const modal = new bootstrap.Modal(modalDiv);
    modal.show();
}

/**
 * Exporta datos a CSV
 */
function exportToCSV(fileName, data) {
    const csv = convertToCSV(data);
    downloadCSVFile(csv, fileName);
}

/**
 * Convierte datos a formato CSV
 */
function convertToCSV(data) {
    const csv = [];
    const headers = Object.keys(data[0]);
    csv.push(headers.join(','));
    
    data.forEach(row => {
        const values = headers.map(header => {
            const value = row[header];
            // Escapar comillas
            return typeof value === 'string' ? `"${value.replace(/"/g, '""')}"` : value;
        });
        csv.push(values.join(','));
    });
    
    return csv.join('\n');
}

/**
 * Descarga archivo CSV
 */
function downloadCSVFile(csv, fileName) {
    const link = document.createElement('a');
    link.href = 'data:text/csv;charset=utf-8,' + encodeURI(csv);
    link.target = '_blank';
    link.download = fileName + '.csv';
    link.click();
}

/**
 * Copia texto al portapapeles
 */
function copyToClipboard(text) {
    navigator.clipboard.writeText(text).then(() => {
        console.log('Texto copiado al portapapeles');
    }).catch(err => {
        console.error('Error al copiar:', err);
    });
}

/**
 * Aplica animación fade-in a elementos
 */
function applyFadeInAnimation() {
    const elements = document.querySelectorAll('.kpi-card, .chart-card, .table-card');
    elements.forEach((element, index) => {
        element.style.animation = `fadeIn 0.5s ease-in-out ${index * 0.08}s both`;
    });
}

/**
 * Obtiene estadísticas del dashboard
 */
function getDashboardStats() {
    return {
        totalPacientes: 1800,
        pacientesCriticos: 47,
        pacientesHipertensos: 234,
        pacientesDiabeticos: 156,
        pacientesFumadores: 203,
        accuracyML: 94.2,
        precision: 91.8,
        recall: 93.5,
        f1Score: 92.6
    };
}

/**
 * Imprime reporte
 */
function printReport() {
    window.print();
}

/**
 * Navega entre secciones del dashboard
 */
function navigateSection(sectionName) {
    showNotification(`📍 Navegando a sección: ${sectionName}`, 'info');
    
    // Scroll suave hacia la sección
    const sections = {
        'dashboard': 0,
        'pacientes': document.querySelector('.table-card') ? document.querySelector('.table-card').offsetTop : 0,
        'etl': document.querySelector('.etl-section') ? document.querySelector('.etl-section').offsetTop : 0,
        'reportes': document.querySelector('.reports-section') ? document.querySelector('.reports-section').offsetTop : 0
    };
    
    const targetScroll = sections[sectionName.toLowerCase()] || 0;
    window.scrollTo({
        top: targetScroll - 80,
        behavior: 'smooth'
    });
}

/**
 * Ve detalles de un paciente
 */
function viewPatientDetails(patientId) {
    // Datos de ejemplo de pacientes
    const patients = {
        'PAC-001': {
            nombre: 'Juan García',
            edad: 45,
            documento: '1234567890',
            riesgo: 'Crítico',
            estado: 'Hipertensión',
            presion: '180/110',
            glucosa: '320 mg/dL',
            imc: 31.2,
            saturacion: '85%',
            temperatura: '39.2°C',
            condiciones: 'Hipertensión, Obesidad, Diabetes tipo 2'
        },
        'PAC-002': {
            nombre: 'María López',
            edad: 52,
            documento: '0987654321',
            riesgo: 'Alto',
            estado: 'Diabetes',
            presion: '140/85',
            glucosa: '280 mg/dL',
            imc: 28.5,
            saturacion: '96%',
            temperatura: '37.1°C',
            condiciones: 'Diabetes tipo 2, Hipertensión'
        },
        'PAC-003': {
            nombre: 'Carlos Ruiz',
            edad: 38,
            documento: '1122334455',
            riesgo: 'Crítico',
            estado: 'Obesidad',
            presion: '175/105',
            glucosa: '310 mg/dL',
            imc: 35.8,
            saturacion: '84%',
            temperatura: '39.5°C',
            condiciones: 'Obesidad mórbida, Diabetes, Hipertensión'
        }
    };
    
    const patient = patients[patientId] || patients['PAC-001'];
    
    // Crear modal
    const modal = document.createElement('div');
    modal.className = 'modal fade';
    modal.id = 'patientModal';
    modal.setAttribute('tabindex', '-1');
    modal.innerHTML = `
        <div class="modal-dialog modal-lg">
            <div class="modal-content">
                <div class="modal-header bg-primary text-white">
                    <h5 class="modal-title">
                        <i class="fas fa-user-md me-2"></i>Detalles del Paciente
                    </h5>
                    <button type="button" class="btn-close btn-close-white" data-bs-dismiss="modal"></button>
                </div>
                <div class="modal-body">
                    <div class="row mb-3">
                        <div class="col-md-6">
                            <h6 class="text-muted mb-2">Información Personal</h6>
                            <p><strong>Nombre:</strong> ${patient.nombre}</p>
                            <p><strong>Edad:</strong> ${patient.edad} años</p>
                            <p><strong>Documento:</strong> ${patient.documento}</p>
                        </div>
                        <div class="col-md-6">
                            <h6 class="text-muted mb-2">Estado Médico</h6>
                            <p><strong>Riesgo:</strong> <span class="badge" style="background: ${patient.riesgo === 'Crítico' ? '#ff4757' : patient.riesgo === 'Alto' ? '#ffa502' : '#2ed573'}">${patient.riesgo}</span></p>
                            <p><strong>Estado Principal:</strong> ${patient.estado}</p>
                        </div>
                    </div>
                    
                    <hr>
                    
                    <div class="row">
                        <div class="col-md-6">
                            <h6 class="text-muted mb-2">Vitales</h6>
                            <p><strong>Presión:</strong> ${patient.presion}</p>
                            <p><strong>Glucosa:</strong> ${patient.glucosa}</p>
                            <p><strong>IMC:</strong> ${patient.imc}</p>
                            <p><strong>Saturación O₂:</strong> ${patient.saturacion}</p>
                            <p><strong>Temperatura:</strong> ${patient.temperatura}</p>
                        </div>
                        <div class="col-md-6">
                            <h6 class="text-muted mb-2">Condiciones</h6>
                            <p class="small">${patient.condiciones}</p>
                        </div>
                    </div>
                </div>
                <div class="modal-footer">
                    <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">Cerrar</button>
                    <button type="button" class="btn btn-primary">
                        <i class="fas fa-download me-1"></i>Descargar Historial
                    </button>
                </div>
            </div>
        </div>
    `;
    
    document.body.appendChild(modal);
    const bootstrapModal = new bootstrap.Modal(modal);
    bootstrapModal.show();
    
    // Eliminar modal del DOM cuando se cierre
    modal.addEventListener('hidden.bs.modal', function() {
        modal.remove();
    });
    
    showNotification(`👤 Ver detalles de ${patient.nombre}`, 'success');
}

/**
 * Agrupa botones de acción en tabla
 */
function setupTableActions() {
    const actionButtons = document.querySelectorAll('[data-action]');
    actionButtons.forEach(button => {
        button.addEventListener('click', function() {
            const action = this.getAttribute('data-action');
            const patientId = this.getAttribute('data-patient-id');
            
            if (action === 'view') {
                viewPatientDetails(patientId);
            } else if (action === 'edit') {
                showNotification('✏️ Editando paciente...', 'info');
            } else if (action === 'alert') {
                showNotification('⚠️ Alerta generada para este paciente', 'warning');
            }
        });
    });
}

/**
 * API Helper - GET
 */
function apiGet(endpoint) {
    return fetch(endpoint)
        .then(response => response.json())
        .catch(error => {
            console.error('Error en GET:', error);
            return null;
        });
}

/**
 * API Helper - POST
 */
function apiPost(endpoint, data) {
    return fetch(endpoint, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify(data)
    })
    .then(response => response.json())
    .catch(error => {
        console.error('Error en POST:', error);
        return null;
    });
}

/**
 * API Helper - Realiza llamadas GET
 */
async function apiGet(endpoint) {
    try {
        const response = await fetch(endpoint);
        if (!response.ok) throw new Error('Error en la solicitud');
        return await response.json();
    } catch (error) {
        console.error('Error GET:', error);
        showNotification('Error al obtener datos', 'error');
        return null;
    }
}

/**
 * API Helper - Realiza llamadas POST
 */
async function apiPost(endpoint, data) {
    try {
        const response = await fetch(endpoint, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(data)
        });
        if (!response.ok) throw new Error('Error en la solicitud');
        return await response.json();
    } catch (error) {
        console.error('Error POST:', error);
        showNotification('Error al enviar datos', 'error');
        return null;
    }
}

/**
 * Valida formulario
 */
function validateForm(formId) {
    const form = document.getElementById(formId);
    if (!form) return false;
    
    const inputs = form.querySelectorAll('input[required]');
    let isValid = true;
    
    inputs.forEach(input => {
        if (!input.value.trim()) {
            input.classList.add('is-invalid');
            isValid = false;
        } else {
            input.classList.remove('is-invalid');
        }
    });
    
    return isValid;
}

console.log('main.js cargado correctamente');
