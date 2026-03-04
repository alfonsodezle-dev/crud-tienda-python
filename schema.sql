-- Crear la base de datos
CREATE DATABASE IF NOT EXISTS tienda_db;
USE tienda_db;

-- Crear la tabla de productos
CREATE TABLE IF NOT EXISTS productos (
    id          INT AUTO_INCREMENT PRIMARY KEY,
    nombre      VARCHAR(100)   NOT NULL,
    precio      DECIMAL(10,2)  NOT NULL,
    stock       INT            NOT NULL DEFAULT 0,
    telefono    VARCHAR(9)
);

-- Datos de ejemplo
INSERT INTO productos (nombre, precio, stock, telefono) VALUES
    ('Auriculares Bluetooth', 49.99, 30, '612345678'),
    ('Camiseta básica',       12.50, 100, NULL),
    ('Aceite de oliva 1L',     6.99, 50, '987654321'),
    ('Lámpara de escritorio', 25.00, 20, NULL);
