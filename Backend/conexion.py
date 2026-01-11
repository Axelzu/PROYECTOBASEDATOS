from pymongo import MongoClient

def obtener_db():
    client = MongoClient(
        "mongodb+srv://alexanderky08_db_user:UDLA@admin.cfd2elr.mongodb.net/"
    )
    return client["CatequezisBD"]
