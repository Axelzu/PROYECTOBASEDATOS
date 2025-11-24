# backend/catequizando_manager.py

# Importamos la función de conexión desde el módulo local
from conexion import obtener_conexion 
import pyodbc
from datetime import datetime

class CatequizandoManager:
    """
    Clase para gestionar las operaciones CRUD de la tabla Catequizando.
    En una aplicación web, estos métodos pueden ser llamados desde las rutas de Flask.
    """
    def __init__(self):
        print("CatequizandoManager inicializado. Listo para operar con SQL Server.")

    def crear(self, nombres, apellidos, fecha_nacimiento, documento, caso_especial, id_representante, id_padrino=None):
        """Registra un nuevo catequizando en la base de datos."""
        conn = obtener_conexion()
        if not conn:
            print("❌ Error: No se pudo establecer conexión con la base de datos.")
            return False
            
        try:
            cursor = conn.cursor()
            # La fecha de nacimiento debe ser una cadena 'YYYY-MM-DD' o un objeto date
            
            cursor.execute("""
                INSERT INTO catequesis.Catequizando
                (Nombres, Apellidos, FechaNacimiento, DocumentoIdentidad, CasoEspecial, idRepresentante, idPadrino)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (nombres, apellidos, fecha_nacimiento, documento, caso_especial, id_representante, id_padrino))
            
            conn.commit()
            print(f"✔ Catequizando '{nombres} {apellidos}' registrado con éxito.")
            return True
        except pyodbc.IntegrityError as e:
            print(f"❌ Error de integridad de datos (FK, PK, NOT NULL): {e}")
            return False
        except Exception as e:
            print(f"❌ Error al crear el registro: {e}")
            return False
        finally:
            if conn:
                conn.close()

    def consultar_todos(self):
        """Consulta y devuelve todos los catequizandos."""
        conn = obtener_conexion()
        if not conn:
            print("❌ Error: No se pudo establecer conexión con la base de datos.")
            return []
            
        try:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT idCatequizando, Nombres, Apellidos, DocumentoIdentidad, FechaNacimiento
                FROM catequesis.Catequizando
            """)
            
            # Recuperamos los datos
            registros = cursor.fetchall()
            
            # En la CLI, simplemente imprimíamos. Aquí, devolvemos la lista de tuplas.
            return registros
            
        except Exception as e:
            print(f"❌ Error al consultar todos: {e}")
            return []
        finally:
            if conn:
                conn.close()

    # NOTA: Los métodos 'actualizar' y 'eliminar' serían similares,
    # pero para el contexto web, los implementamos directamente en app.py
    # para un manejo más directo de peticiones HTTP.
    
# Ejemplo de uso (opcional, si quisieras probarlo en la terminal)
if __name__ == '__main__':
    manager = CatequizandoManager()
    print("\n--- Prueba de consulta ---")
    lista = manager.consultar_todos()
    if lista:
        print(f"Se encontraron {len(lista)} catequizandos:")
        for r in lista:
            print(f"ID: {r[0]}, Nombre: {r[1]} {r[2]}, Documento: {r[3]}")
    else:
        print("No se encontraron registros.")