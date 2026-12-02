'''
CREATE DATABASE IF NOT EXISTS cecytem
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

USE cecytem;

CREATE TABLE IF NOT EXISTS usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(150) NOT NULL,
    usuario VARCHAR(100) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    rol VARCHAR(20) NOT NULL,
    debe_cambiar_password BOOLEAN NOT NULL DEFAULT FALSE,
    password_actualizado_en TIMESTAMP NULL DEFAULT NULL,
    creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS grupos_escolares (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(30) NOT NULL UNIQUE,
    creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS docente_grupos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    docente VARCHAR(100) NOT NULL,
    grupo_id INT NOT NULL,
    UNIQUE KEY asignacion_unica (docente, grupo_id),
    FOREIGN KEY (grupo_id)
        REFERENCES grupos_escolares(id)
        ON DELETE CASCADE
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS alumnos_escolares (
    id INT AUTO_INCREMENT PRIMARY KEY,
    grupo_id INT NOT NULL,
    numero_lista INT NOT NULL,
    nombre VARCHAR(100) NOT NULL,
    apellido_paterno VARCHAR(100) NOT NULL,
    apellido_materno VARCHAR(100) NOT NULL DEFAULT '',
    activo BOOLEAN DEFAULT TRUE,

    UNIQUE KEY alumno_lista (grupo_id, numero_lista),

    INDEX idx_alumnos_apellidos (
        apellido_paterno,
        apellido_materno
    ),

    INDEX idx_alumnos_nombre (nombre),

    FOREIGN KEY (grupo_id)
        REFERENCES grupos_escolares(id)
        ON DELETE CASCADE
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS asistencias_escolares (
    id INT AUTO_INCREMENT PRIMARY KEY,
    alumno_id INT NOT NULL,
    grupo_id INT NOT NULL,
    fecha DATE NOT NULL,
    estado VARCHAR(30) NOT NULL,
    docente VARCHAR(100) NOT NULL,
    observaciones TEXT,
    creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    UNIQUE KEY asistencia_diaria (alumno_id, fecha),

    FOREIGN KEY (alumno_id)
        REFERENCES alumnos_escolares(id),

    FOREIGN KEY (grupo_id)
        REFERENCES grupos_escolares(id)
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS registros_escolares (
    id INT AUTO_INCREMENT PRIMARY KEY,
    tipo VARCHAR(50) NOT NULL,
    alumno VARCHAR(150) NOT NULL,
    grupo VARCHAR(50),
    fecha DATE NOT NULL,
    hora TIME NULL,
    detalle TEXT,
    accion VARCHAR(150),
    evidencia VARCHAR(500),
    seguimiento BOOLEAN DEFAULT FALSE,
    gravedad VARCHAR(20) NOT NULL DEFAULT 'Baja',
    estado VARCHAR(40) DEFAULT 'Pendiente',
    registrado_por VARCHAR(100) NOT NULL,
    creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS decisiones_directivas (
    id INT AUTO_INCREMENT PRIMARY KEY,
    registro_id INT NULL,
    alumno VARCHAR(150) NOT NULL,
    accion VARCHAR(100) NOT NULL,
    justificacion TEXT,
    estado VARCHAR(40) DEFAULT 'Pendiente',
    director VARCHAR(100) NOT NULL,
    creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (registro_id)
        REFERENCES registros_escolares(id)
        ON DELETE SET NULL
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS cartas_compromiso (
    id INT AUTO_INCREMENT PRIMARY KEY,
    alumno VARCHAR(150) NOT NULL,
    alumno_id INT NULL,
    grupo_id INT NULL,
    tutor VARCHAR(150),
    motivo TEXT,
    compromisos TEXT,
    fecha DATE,
    director VARCHAR(100) NOT NULL,
    pdf_ruta VARCHAR(500),
    creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (alumno_id)
        REFERENCES alumnos_escolares(id)
        ON DELETE SET NULL,

    FOREIGN KEY (grupo_id)
        REFERENCES grupos_escolares(id)
        ON DELETE SET NULL
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS preferencias_usuario (
    usuario VARCHAR(100) PRIMARY KEY,
    colores JSON NOT NULL,
    actualizado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        ON UPDATE CURRENT_TIMESTAMP
) ENGINE=InnoDB;

INSERT IGNORE INTO grupos_escolares (id, nombre) VALUES
(1, '1 - Primero'),
(2, '2 - Segundo'),
(3, '3 - Tercero'),
(4, '4 - Cuarto'),
(5, '5 - Quinto'),
(6, '6 - Sexto');

INSERT IGNORE INTO usuarios
(nombre, usuario, password_hash, rol)
VALUES
(
    'Director General',
    'DIRECTOR',
    '9743',
    'director'
);
'''

'''
ESTE CODIGO FUE REALIZADO POR DENISE GERALDIN

'''