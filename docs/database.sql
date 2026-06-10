
CREATE TABLE pacientes (
    id SERIAL PRIMARY KEY,
    nombres VARCHAR(100),
    apellidos VARCHAR(100),
    edad INT,
    sexo VARCHAR(20),
    peso FLOAT,
    altura FLOAT,
    imc FLOAT,
    glucosa FLOAT,
    colesterol FLOAT,
    riesgo_enfermedad VARCHAR(30)
);
