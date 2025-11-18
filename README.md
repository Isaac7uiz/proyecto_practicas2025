Sistema de Gestión Modular para la Recepción de Equipos

 Descripción del Proyecto

Este sistema es una aplicación modular desarrollada con Django que tiene como objetivo gestionar los procesos de un servicio técnico. Está diseñado para registrar clientes, técnicos y, fundamentalmente, la recepción de equipos de soporte (Laptops, Impresoras, Equipos de Escritorio/Otro) de manera segura y con integridad de datos.

La característica central del sistema es el Módulo de Recepción de Equipo, el cual garantiza que el registro de un nuevo caso (Caso, Equipo y Detalle Específico) se realice como una única transacción atómica en la base de datos.

 Estructura del Proyecto y Módulos

El sistema está dividido en tres aplicaciones de Django para mantener una estructura modular:

Aplicación

Entidades Principales

Funcionalidad

clientesApp

Cliente

CRUD para la gestión de la información de los clientes.

personalApp

Tecnico

CRUD para la gestión de los técnicos asignados.

soporteApp

Caso, Equipo, Detalle...

Módulo principal de registro de casos y recepción de equipos.

 Configuración e Instalación
 

Sigue estos pasos para levantar el proyecto en tu entorno local.

1. Clonar el Repositorio

git clone [URL_DEL_REPOSITORIO]
cd [NOMBRE_DEL_PROYECTO]


2. Configurar y Activar el Entorno Virtual (venv)

Es obligatorio el uso de un entorno virtual para aislar las dependencias del proyecto.

a. Creación del Entorno

python3 -m venv venv


b. Activación del Entorno

En Linux/macOS:

source venv/bin/activate


En Windows (CMD):

venv\Scripts\activate


En Windows (PowerShell):

.\venv\Scripts\Activate


3. Instalar Dependencias

Asegúrate de tener un archivo requirements.txt con Django y otras dependencias listadas.

pip install -r requirements.txt


4. Configuración de la Base de Datos (SQLite)

Debido a que el archivo db.sqlite3 está excluido del control de versiones (ver .gitignore), es necesario aplicar las migraciones para crear la estructura de la base de datos a partir de los modelos de Django.

# Aplica las migraciones de todas las aplicaciones (clientesApp, personalApp, soporteApp, etc.)
python manage.py makemigrations
python manage.py migrate


Una vez ejecutados estos comandos, se creará el archivo db.sqlite3 con todas las tablas necesarias.

5. Crear Superusuario (Opcional)

Para acceder al panel de administración de Django y cargar datos iniciales (Clientes, Técnicos), crea un superusuario:

python manage.py createsuperuser


6. Ejecutar el Servidor de Desarrollo

python manage.py runserver
