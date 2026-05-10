from pymongo import MongoClient

try:
    client = MongoClient("mongodb://localhost:27017/", serverSelectionTimeoutMS=2000)
    client.admin.command('ping')
    print("¡Conexión exitosa desde el script de test!")
except Exception as e:
    print(f"Error: No se pudo conectar a MongoDB. Detalle: {e}")