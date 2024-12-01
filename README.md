# MotoMarket Proyecto Final

**Elaborado Por:**
- Juan Sebastian Rios - 95806
- Ian Marco Arango Velez - 98947

## Descripción

**MotoMarket** es una plataforma de compra y venta de motos desarrollada como proyecto final para un curso universitario. Permite a los usuarios explorar motos disponibles, comprarlas, y a los administradores gestionar los productos y usuarios de la plataforma. El proyecto está construido utilizando **Django** como framework de backend, con **PostgreSQL** gestionado a través de **Google Cloud SQL** como base de datos.

## Características Principales

- **Autenticación de usuarios:** Los usuarios pueden registrarse e iniciar sesión, con acceso diferenciado por roles (Cliente o Administrador).
- **Gestión de motos:** Los administradores pueden agregar, editar y eliminar motos en el inventario.
- **Interfaz moderna y responsive:** Se utiliza **Bootstrap** para garantizar que la aplicación se vea bien en dispositivos móviles y de escritorio.
- **Base de datos en la nube:** PostgreSQL alojado en **Google Cloud SQL** para la gestión de la base de datos.

## Requisitos

### Herramientas necesarias para Windows:

- **Python 3.10 o superior.**
- **PostgreSQL** (gestionado por Google Cloud SQL para este proyecto).
- **Google Cloud SDK** (si trabajas con Google Cloud).
- **Visual Studio Code** como editor de código.
- **Extensiones de VS Code recomendadas:**
  - Python
  - Django
  - GitLens
  - PostgreSQL (para gestionar la base de datos desde VS Code)

### Dependencias del Proyecto:

1. **Django 5.1.3**
2. **psycopg2** (para conectarse a PostgreSQL)
3. **Bootstrap 4** (para la interfaz de usuario)

## Instalación en Windows (VS Code)

### Paso 1: Clonar el repositorio

Primero, clona el repositorio en tu máquina local usando Git.

1. Abre una terminal en VS Code y navega a la carpeta donde quieres clonar el proyecto.
2. Ejecuta el siguiente comando para clonar el repositorio:

   ```bash
   git clone https://gitlab.com/sebas8625348/motomarket_proyectofinal.git
## Paso 2: Cambiar al directorio correcto
Una vez clonado el repositorio, cambia al directorio del proyecto:


cd 'Proyecto Lab 3'
## Paso 3: Activar el entorno virtual
A continuación, activa el entorno virtual creado para el proyecto con el siguiente comando:
    ```bash
    .\motomarket_ambiente\Scripts\activate

## Paso 4: Instalar las dependencias
Con el entorno virtual activado, instala las dependencias necesarias para el proyecto desde el archivo requirements.txt:
    ```bash
    pip install -r requirements.txt

## Paso 5: Cambiar al directorio del proyecto
Asegúrate de estar en el directorio correcto para ejecutar los comandos de Django:
    ```bash
    cd motomarket_proyecto

## Paso 6: Ejecutar el servidor
Finalmente, para ver la aplicación en acción, ejecuta el siguiente comando para iniciar el servidor de desarrollo de Django:

python manage.py runserver
Esto arrancará el servidor en http://127.0.0.1:8000/, y podrás acceder a la plataforma a través de tu navegador web.

## Uso
Acceder a la página principal: Los usuarios pueden ver el listado de motos disponibles y registrarse o iniciar sesión.
Área de administración: Si eres un administrador, podrás acceder al panel de administración de Django en http://127.0.0.1:8000/admin para gestionar las motos y usuarios.
## Soporte
Si tienes problemas o preguntas sobre el proyecto, por favor crea un Issue en GitLab o contacta a los autores.

## Contribuciones
Este proyecto es un trabajo final para un curso universitario y no se está aceptando contribuciones externas en este momento.

## Licencia
Este proyecto es de propiedad de los autores y no tiene licencia abierta.

