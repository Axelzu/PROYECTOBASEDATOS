# Proyecto: Sistema de Gestión de Catequesis - Fase 4

## Introducción

La Fase 4 del proyecto consiste en implementar una **interfaz web funcional** para interactuar con la base de datos SQL Server. Utilizamos **Python** con el *framework* **Flask** para el *backend* y el *driver* `pyodbc` para la comunicación directa con la base de datos. El objetivo principal es ofrecer una interfaz simple y usable que permita la gestión completa (CRUD) de los registros de `Catequizando`, garantizando la seguridad mediante un proceso de autenticación de usuario.

--------------------------------------------------

## Requisitos Implementados

* **Autenticación de Usuario:** 
Rutas protegidas mediante `Flask-Login` (requiere `Username` y `Password` de la tabla `catequesis.Usuario`).

* **Conexión a SQL Server:** 
Implementada con `pyodbc` y configurada mediante `Backend/config.json`.

* **EndPoints Web (CRUD):** 
Rutas configuradas en `app.py` para Listar, Crear, Ver Detalle, Editar y Eliminar catequizandos.

* **Diseño Frontend:** 
Plantillas HTML con *Jinja2* para las vistas de Login, Formularios y Listado.
* **Feedback al Usuario:** Uso de mensajes *Flash* para notificar el éxito o error de las operaciones.

--------------------------------------------------

## 💻 Instalación Local y Ejecución (Guía Rápida)

Sigue estos pasos en la terminal de Visual Studio Code para poner el proyecto en marcha.

-------------------------------------------------

### 1. Preparación del Entorno Virtual (`venv`)

Asegúrate de que el script SQL (`catequesis_schema.sql`) se haya ejecutado en tu SQL Server y que la tabla `catequesis.Usuario` contenga al menos un usuario (ej. `admin1` / `pass123`).

1.  **Moverse al Directorio `Backend`:** (Donde está `app.py`)

    ```bash
    cd Backend
    ```

2.  **Activar el Entorno Virtual:** 
    * **Windows (PowerShell):**

        ```bash
        .\venv\Scripts\Activate.ps1
        ```

    * **Otros SO / CMD:**
        ```bash
        source venv/bin/activate
        ```

    *(Verifica que aparezca `(venv)` al inicio de tu línea de comandos.)*

3.  **Instalar Dependencias:**

    ```bash
    pip install -r requirements.txt
    ```

---------------------------------------------------

### 2. Verificar Conexión y Ejecución

1.  **Configurar Credenciales:** Verifica que el archivo `Backend/config.json` tenga los datos de conexión correctos para tu instancia de SQL Server.

2.  **Ejecutar el Backend (Flask):** 

    ```bash
    python app.py
    ```

    *(El servidor mostrará la URL, generalmente `http://127.0.0.1:5000/`)*

-----------------------------------------------------

## 3. Manual de Usuario y Funcionalidades

### A. Autenticación

1.  **Acceso:** 
Abre el navegador en la URL proporcionada.

2.  **Credenciales de Prueba (DB):**

    * **Usuario:** `admin1`
    * **Contraseña:** `pass123`

### B. Gestión de Registros (CRUD)

| Acción | Endpoint Web | Descripción |
|  :---: |    :---:     |     :---    |

| **Listar** | `/` | Muestra todos los registros existentes de Catequizandos. |
| **Nuevo Catequizando** | `/crear` | Crea un nuevo registro en la base de datos. |
| **Ver Detalle** | `/detalle/<id>` | Visualiza todos los campos del registro. |
| **Editar** | `/editar/<id>` | Modifica campos no clave (Nombres, Apellidos). |
| **Eliminar** | `/eliminar/<id>` (POST) | Borra permanentemente el registro de la base de datos. |

---------------------------------------------------------

### 4. Finalizar Sesión de Trabajo

1.  **Detener el Servidor Flask:** 
Vuelve a la terminal y presiona **`Ctrl + C`**.

2.  **Desactivar `venv`:** 
(Opcional, pero recomendado)

    ```bash
    deactivate
    ```

## Contribución y Despliegue (Git / GitHub)

Esta sección detalla los comandos necesarios para preparar el repositorio e subir el código a GitHub. 
**Asegúrate de ejecutar estos comandos desde la carpeta raíz de tu proyecto.**

1.  **Inicializar Git y Configurar Ignorados:**

    * Asegúrate de tener el archivo `.gitignore` con las entradas `venv/` y `config.json`.

    ```bash
    git init
    ```

2.  **Añadir Archivos:** El punto (`.`) añade todos los archivos nuevos o modificados, excluyendo los listados en `.gitignore`.

    ```bash
    git add .
    ```

3.  **Crear Commit (Guardar el Estado):**

    ```bash
    git commit -m "Fase 4: Implementación inicial de CRUD con Flask y SQL Server"
    ```

---------------------------------------------------------------------

4.  **Conectar con el Repositorio Remoto (Solo la primera vez):**

    * **Reemplaza `[URL_DEL_REPOSITORIO]`** con la dirección que te dio GitHub.

    ```bash
    git remote add origin [URL_DEL_REPOSITORIO]
    git branch -M main
    ```

5.  **Subir el Código a GitHub (Push):**

    ```bash
    git push -u origin main
    ```

6.  **Subir cambios a GitHub (Push):**

    ```bash
    git add .
    ```

    ```bash
    git commit -m "Correcciones de rutas y finalización de documentación README y .gitignore."
    ```

    ```bash
    git push origin main
    ```
------------------------------------------------------------------

