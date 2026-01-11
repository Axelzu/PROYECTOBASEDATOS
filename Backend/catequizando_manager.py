from bson.objectid import ObjectId
from conexion import obtener_db

class CatequizandoManager:

    def __init__(self):
        self.col = obtener_db()["Catequizandos"]

    def listar(self):
        return list(self.col.find())

    def obtener(self, id):
        return self.col.find_one({"_id": ObjectId(id)})

    def crear(self, data):
        self.col.insert_one({
            "Nombres": data["Nombres"],
            "Apellidos": data["Apellidos"],
            "FechaNacimiento": data["FechaNacimiento"],
            "id_ref": int(data["id_ref"]),
            "idGrupo": int(data.get("idGrupo", 0))
        })

    def actualizar(self, id, data):
        self.col.update_one(
            {"_id": ObjectId(id)},
            {"$set": {
                "Nombres": data["Nombres"],
                "Apellidos": data["Apellidos"],
                "FechaNacimiento": data["FechaNacimiento"],
                "id_ref": int(data["id_ref"]),
                "idGrupo": int(data.get("idGrupo", 0))
            }}
        )

    def eliminar(self, id):
        self.col.delete_one({"_id": ObjectId(id)})
