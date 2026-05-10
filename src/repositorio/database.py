"""Conexión y gestión de MongoDB"""
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, ServerSelectionTimeoutError
from src.dependencias.settings import mongo_config
from typing import Optional


class Database:
    """Clase para gestionar la conexión a MongoDB"""
    
    _instance: Optional['Database'] = None
    
    def __init__(self):
        self.client: Optional[MongoClient] = None
        self.db = None
        self.connected = False
    
    @classmethod
    def getInstance(cls) -> 'Database':
        """Patrón Singleton para obtener instancia única"""
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance
    
    def connect(self) -> bool:
        """Conectar a MongoDB"""
        try:
            self.client = MongoClient(
                mongo_config.uri,
                serverSelectionTimeoutMS=5000,
                connectTimeoutMS=5000
            )
            # Verificar conexión
            self.client.admin.command('ping')
            self.db = self.client[mongo_config.database]
            self.connected = True
            print("✓ Conectado a MongoDB")
            return True
        except (ConnectionFailure, ServerSelectionTimeoutError) as e:
            print(f"✗ Error de conexión a MongoDB: {e}")
            self.connected = False
            return False
        except Exception as e:
            print(f"✗ Error inesperado: {e}")
            self.connected = False
            return False
    
    def disconnect(self) -> None:
        """Desconectar de MongoDB"""
        if self.client:
            self.client.close()
            self.connected = False
            print("✓ Desconectado de MongoDB")
    
    def get_collection(self, collection_name: str):
        """Obtener una colección específica"""
        if not self.connected or self.db is None:
            raise Exception("Base de datos no conectada")
        return self.db[collection_name]
    
    def is_connected(self) -> bool:
        """Verificar si está conectado"""
        return self.connected
