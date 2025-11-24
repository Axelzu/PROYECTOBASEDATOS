# backend/conexion.py
import json
import os
import pyodbc

def obtener_conexion():
    """
    Lee config.json (si existe) o variables de entorno y devuelve una conexión pyodbc.
    """
    try:
        # Intenta cargar desde config.json
        config_path = os.path.join(os.path.dirname(__file__), "config.json")
        if os.path.exists(config_path):
            with open(config_path, "r", encoding="utf-8") as f:
                config = json.load(f)
            server = config.get("name_server")
            database = config.get("database")
            user = config.get("user")
            password = config.get("password")
            driver = config.get("driver", "{ODBC Driver 17 for SQL Server}")
        else:
            # Si config.json no existe, usa variables de entorno
            server = os.environ.get("DB_SERVER")
            database = os.environ.get("DB_NAME")
            user = os.environ.get("DB_USER")
            password = os.environ.get("DB_PASS")
            driver = os.environ.get("DB_DRIVER", "{ODBC Driver 17 for SQL Server}")

        if not all([server, database, user, password]):
            # print("❌ Error: parámetros de conexión incompletos (server/database/user/password).")
            return None

        # Construir connection string
        connection_string = (
            f"DRIVER={driver};"
            f"SERVER={server};"
            f"DATABASE={database};"
            f"UID={user};"
            f"PWD={password};"
            "TrustServerCertificate=yes;" # Para evitar problemas de certificado en entornos de prueba
        )
        conn = pyodbc.connect(connection_string, autocommit=False)
        return conn
    except Exception as e:
        # print("❌ Error al conectar a SQL Server:", e)
        return None

# prueba local opcional
if __name__ == "__main__":
    c = obtener_conexion()
    if c:
        print("Conexión OK")
        c.close()
    else:
        print("Fallo conexión")