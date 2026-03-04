# CRUD Tienda — Python + MySQL

CRUD de gestión de productos con menú interactivo en terminal.  
Desarrollado en Python usando MySQL y variables de entorno para las credenciales.

---

## Archivos del proyecto

```
├── main.py          # Menú y toda la lógica CRUD
├── db_utils.py      # Librería de conexión y consultas
├── schema.sql       # Script para crear la base de datos
├── .env.example     # Plantilla de credenciales
├── requirements.txt # Dependencias
└── README.md
```

---

## Instalación

**1. Clona el repositorio**
```bash
git clone https://github.com/tu-usuario/crud-tienda.git
cd crud-tienda
```

**2. Instala las dependencias**
```bash
pip install -r requirements.txt
```

**3. Configura las credenciales**
```bash
cp .env.example .env
```
Edita el `.env` con tus datos de MySQL:
```
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=tu_contraseña
DB_NAME=tienda_db
```

**4. Crea la base de datos**
```bash
mysql -u root -p < schema.sql
```

**5. Ejecuta el programa**
```bash
python main.py
```

---

## Menú

```
==============================
      GESTIÓN DE TIENDA
==============================
 1. Listar productos
 2. Buscar producto por ID
 3. Añadir producto
 4. Modificar producto
 5. Eliminar producto
------------------------------
 0. Salir
==============================
```

---

## Tecnologías

- Python 3.10+
- MySQL 8.0+
- mysql-connector-python
- python-dotenv
