from conexion import obtener_db

class AuthManager:

    def __init__(self):
        self.db = obtener_db()
        self.col = self.db["usuarios"]

    def validar(self, usuario, clave):
        return self.col.find_one({
            "usuario": usuario,
            "clave": clave
        })
