/**
 * UTILIDADES DEL FRONTEND
 * Funciones auxiliares y helpers
 */

// ========== VALIDACIÓN ==========

/**
 * Valida email
 */
function isValidEmail(email) {
    const regex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return regex.test(email);
}

/**
 * Valida contraseña
 */
function isValidPassword(password) {
    return password && password.length >= 6;
}

/**
 * Valida rango de valores
 */
function isInRange(value, min, max) {
    return value >= min && value <= max;
}

// ========== FORMATO ==========

/**
 * Formatea fecha a formato local
 */
function formatDate(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString('es-ES', {
        year: 'numeric',
        month: 'long',
        day: 'numeric'
    });
}

/**
 * Formatea hora
 */
function formatTime(dateString) {
    const date = new Date(dateString);
    return date.toLocaleTimeString('es-ES', {
        hour: '2-digit',
        minute: '2-digit'
    });
}

/**
 * Formatea datetime
 */
function formatDateTime(dateString) {
    return formatDate(dateString) + ' ' + formatTime(dateString);
}

/**
 * Formatea números con decimales
 */
function formatDecimal(num, decimals = 2) {
    return parseFloat(num).toFixed(decimals);
}

/**
 * Formatea como moneda
 */
function formatCurrency(amount, currency = 'COP') {
    return new Intl.NumberFormat('es-ES', {
        style: 'currency',
        currency: currency
    }).format(amount);
}

/**
 * Formatea temperatura
 */
function formatTemperature(celsius) {
    return celsius.toFixed(1) + '°C';
}

/**
 * Formatea presión arterial
 */
function formatBloodPressure(systolic, diastolic) {
    return `${systolic}/${diastolic} mmHg`;
}

/**
 * Formatea saturación de oxígeno
 */
function formatOxySaturation(percent) {
    return percent.toFixed(1) + '%';
}

// ========== ALMACENAMIENTO ==========

/**
 * Guarda datos en localStorage
 */
function setLocalStorage(key, value) {
    try {
        localStorage.setItem(key, JSON.stringify(value));
        return true;
    } catch (error) {
        console.error('Error guardando en localStorage:', error);
        return false;
    }
}

/**
 * Obtiene datos de localStorage
 */
function getLocalStorage(key) {
    try {
        const item = localStorage.getItem(key);
        return item ? JSON.parse(item) : null;
    } catch (error) {
        console.error('Error leyendo de localStorage:', error);
        return null;
    }
}

/**
 * Elimina datos de localStorage
 */
function removeLocalStorage(key) {
    try {
        localStorage.removeItem(key);
        return true;
    } catch (error) {
        console.error('Error eliminando de localStorage:', error);
        return false;
    }
}

/**
 * Limpia todo localStorage
 */
function clearLocalStorage() {
    try {
        localStorage.clear();
        return true;
    } catch (error) {
        console.error('Error limpiando localStorage:', error);
        return false;
    }
}

// ========== ARRAYS Y OBJETOS ==========

/**
 * Ordena array de objetos
 */
function sortByProperty(array, property, ascending = true) {
    return array.sort((a, b) => {
        if (a[property] < b[property]) return ascending ? -1 : 1;
        if (a[property] > b[property]) return ascending ? 1 : -1;
        return 0;
    });
}

/**
 * Filtra array por propiedad
 */
function filterByProperty(array, property, value) {
    return array.filter(item => item[property] === value);
}

/**
 * Agrupa array por propiedad
 */
function groupByProperty(array, property) {
    return array.reduce((groups, item) => {
        const key = item[property];
        if (!groups[key]) {
            groups[key] = [];
        }
        groups[key].push(item);
        return groups;
    }, {});
}

/**
 * Obtiene valores únicos de array
 */
function getUniqueValues(array, property) {
    return [...new Set(array.map(item => item[property]))];
}

/**
 * Cuenta ocurrencias en array
 */
function countOccurrences(array, property, value) {
    return array.filter(item => item[property] === value).length;
}

// ========== UTILS ==========

/**
 * Genera ID único
 */
function generateUUID() {
    return 'xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx'.replace(/[xy]/g, function(c) {
        const r = Math.random() * 16 | 0;
        const v = c === 'x' ? r : (r & 0x3 | 0x8);
        return v.toString(16);
    });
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
 * Abre URL en nueva pestaña
 */
function openNewTab(url) {
    window.open(url, '_blank');
}

/**
 * Desplaza a la parte superior
 */
function scrollToTop() {
    window.scrollTo({
        top: 0,
        behavior: 'smooth'
    });
}

/**
 * Desplaza a elemento específico
 */
function scrollToElement(elementId) {
    const element = document.getElementById(elementId);
    if (element) {
        element.scrollIntoView({ behavior: 'smooth' });
    }
}

/**
 * Espera (async)
 */
function sleep(ms) {
    return new Promise(resolve => setTimeout(resolve, ms));
}

/**
 * Reintentos con delay
 */
async function retryWithDelay(fn, maxAttempts = 3, delay = 1000) {
    for (let i = 0; i < maxAttempts; i++) {
        try {
            return await fn();
        } catch (error) {
            if (i === maxAttempts - 1) throw error;
            await sleep(delay);
        }
    }
}

// ========== DEBUGGING ==========

/**
 * Log con timestamp
 */
function logWithTime(message) {
    const time = new Date().toLocaleTimeString();
    console.log(`[${time}] ${message}`);
}

/**
 * Log de tabla
 */
function logTable(data) {
    console.table(data);
}

/**
 * Log de grupo
 */
function logGroup(groupName, fn) {
    console.group(groupName);
    fn();
    console.groupEnd();
}

// ========== CÁLCULOS MÉDICOS ==========

/**
 * Calcula IMC
 */
function calculateIMC(peso, altura) {
    // peso en kg, altura en metros
    return peso / (altura * altura);
}

/**
 * Clasifica IMC
 */
function classifyIMC(imc) {
    if (imc < 18.5) return 'Bajo peso';
    if (imc < 25) return 'Normal';
    if (imc < 30) return 'Sobrepeso';
    return 'Obesidad';
}

/**
 * Calcula edad desde fecha de nacimiento
 */
function calculateAge(birthDate) {
    const today = new Date();
    const birth = new Date(birthDate);
    let age = today.getFullYear() - birth.getFullYear();
    const monthDiff = today.getMonth() - birth.getMonth();
    
    if (monthDiff < 0 || (monthDiff === 0 && today.getDate() < birth.getDate())) {
        age--;
    }
    
    return age;
}

/**
 * Clasifica presión arterial
 */
function classifyBloodPressure(systolic, diastolic) {
    if (systolic < 120 && diastolic < 80) return 'Normal';
    if (systolic < 130 && diastolic < 80) return 'Elevada';
    if (systolic < 140 || diastolic < 90) return 'Etapa 1 Hipertensión';
    if (systolic >= 140 || diastolic >= 90) return 'Etapa 2 Hipertensión';
    return 'Crisis Hipertensiva';
}

/**
 * Clasifica glucosa
 */
function classifyGlucose(glucose) {
    if (glucose < 100) return 'Normal';
    if (glucose < 126) return 'Prediabetes';
    return 'Diabetes';
}

/**
 * Detecta paciente crítico
 */
function isCriticalPatient(patient) {
    return (
        patient.presion_sistolica > 180 ||
        patient.glucosa > 300 ||
        patient.saturacion_oxigeno < 85 ||
        patient.temperatura > 39 ||
        patient.temperatura < 35
    );
}

// ========== ESTADÍSTICAS ==========

/**
 * Calcula media
 */
function calculateMean(array) {
    return array.reduce((a, b) => a + b, 0) / array.length;
}

/**
 * Calcula mediana
 */
function calculateMedian(array) {
    const sorted = [...array].sort((a, b) => a - b);
    const mid = Math.floor(sorted.length / 2);
    return sorted.length % 2 ? sorted[mid] : (sorted[mid - 1] + sorted[mid]) / 2;
}

/**
 * Calcula desviación estándar
 */
function calculateStdDev(array) {
    const mean = calculateMean(array);
    const squareDiffs = array.map(x => Math.pow(x - mean, 2));
    const avgSquareDiff = calculateMean(squareDiffs);
    return Math.sqrt(avgSquareDiff);
}

/**
 * Calcula percentil
 */
function calculatePercentile(array, percentile) {
    const sorted = [...array].sort((a, b) => a - b);
    const index = (percentile / 100) * (sorted.length - 1);
    const lower = Math.floor(index);
    const upper = Math.ceil(index);
    const weight = index % 1;
    
    return sorted[lower] * (1 - weight) + sorted[upper] * weight;
}

console.log('utils.js cargado correctamente');
