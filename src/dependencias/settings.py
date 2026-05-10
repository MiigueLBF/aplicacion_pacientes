"""
Configuración de la aplicación
"""
from dataclasses import dataclass
from typing import Optional
import os
from dotenv import load_dotenv

load_dotenv()

@dataclass
class MongoConfig:
    """Configuración de MongoDB"""
    uri: str = "mongodb://localhost:27017"
    database: str = "myapp"
    pacientes_collection: str = "pacientes"
    tensiones_collection: str = "tensiones"


@dataclass
class AppConfig:
    """Configuración general de la aplicación"""
    title: str = "Sistema de Gestión de Pacientes"
    version: str = "1.0.0"
    window_width: int = 1200
    window_height: int = 700
    theme: str = "light"


mongo_config = MongoConfig()
app_config = AppConfig()




