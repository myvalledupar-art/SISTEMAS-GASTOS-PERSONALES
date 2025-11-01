-- Crear base de datos
CREATE DATABASE APPGastosPersonales;
GO
USE APPGastosPersonales;
GO

-- Tabla de roles
CREATE TABLE roles (
    id_rol INT PRIMARY KEY,
    nombre_rol VARCHAR(50) NOT NULL
);

-- Tabla de usuarios
CREATE TABLE usuarios (
    id_usuario INT PRIMARY KEY IDENTITY(1,1),
    nombre VARCHAR(100) NOT NULL,
    correo VARCHAR(100) UNIQUE NOT NULL,
    contraseña VARCHAR(100) NOT NULL,
    id_rol INT FOREIGN KEY REFERENCES roles(id_rol)
);

-- Tabla de categorías
CREATE TABLE categorias (
    id_categoria INT PRIMARY KEY IDENTITY(1,1),
    nombre_categoria VARCHAR(100) NOT NULL
);

-- Tabla de métodos de pago
CREATE TABLE metodos_pago (
    id_metodo INT PRIMARY KEY IDENTITY(1,1),
    nombre_metodo VARCHAR(50) NOT NULL
);

-- Tabla de transacciones
CREATE TABLE transacciones (
    id_transaccion INT PRIMARY KEY IDENTITY(1,1),
    tipo VARCHAR(10) CHECK (tipo IN ('ingreso', 'gasto')),
    monto DECIMAL(10,2) NOT NULL,
    fecha DATE NOT NULL,
    descripcion TEXT,
    id_usuario INT FOREIGN KEY REFERENCES usuarios(id_usuario),
    id_categoria INT FOREIGN KEY REFERENCES categorias(id_categoria),
    id_metodo INT FOREIGN KEY REFERENCES metodos_pago(id_metodo)
);

-- Tabla de historial de login
CREATE TABLE historial_login (
    id_login INT PRIMARY KEY IDENTITY(1,1),
    id_usuario INT FOREIGN KEY REFERENCES usuarios(id_usuario),
    fecha_login DATETIME DEFAULT GETDATE()
);

-- Tabla de presupuestos
CREATE TABLE presupuestos (
    id_presupuesto INT PRIMARY KEY IDENTITY(1,1),
    id_usuario INT FOREIGN KEY REFERENCES usuarios(id_usuario),
    id_categoria INT FOREIGN KEY REFERENCES categorias(id_categoria),
    monto_maximo DECIMAL(10,2) NOT NULL,
    mes INT NOT NULL,
    año INT NOT NULL
);

-- Tabla de alertas
CREATE TABLE alertas (
    id_alerta INT PRIMARY KEY IDENTITY(1,1),
    id_usuario INT FOREIGN KEY REFERENCES usuarios(id_usuario),
    mensaje TEXT NOT NULL,
    fecha DATETIME DEFAULT GETDATE()
);

