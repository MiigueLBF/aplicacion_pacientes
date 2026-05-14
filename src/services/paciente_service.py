"""Servicio para gestionar pacientes"""
from typing import List, Optional
from src.esquemas import Paciente, Tension
from src.dependencias.settings import mongo_config
from src.repositorio.database import Database
from bson import ObjectId

class PacienteService:
    """Servicio para operaciones CRUD de pacientes"""
    
    def __init__(self):
        self.db = Database.getInstance()
        self.pacientes_col = None
        self.tensiones_col = None
    
    def _ensure_connection(self) -> bool:
        """Asegurar que la DB está conectada"""
        if not self.db.is_connected():
            return self.db.connect()
        return True
    
    def _init_collections(self):
        """Inicializar referencias a colecciones"""
        if self._ensure_connection():
            self.pacientes_col = self.db.get_collection(mongo_config.pacientes_collection)
            self.tensiones_col = self.db.get_collection(mongo_config.tensiones_collection)
    
    def crear_paciente(self, paciente: Paciente) -> bool:
        """Crear nuevo paciente"""
        try:
            self._init_collections()
            # Verificar si ya existe
            if self.pacientes_col.find_one({"id": paciente.id}):
                print(f"✗ Paciente {paciente.id} ya existe")
                return False
            
            self.pacientes_col.insert_one(paciente.to_dict())
            print(f"✓ Paciente {paciente.id} creado")
            return True
        except Exception as e:
            print(f"✗ Error al crear paciente: {e}")
            return False
    
    def obtener_paciente(self, paciente_id: str) -> Optional[Paciente]:
        """Obtener paciente por ID"""
        try:
            self._init_collections()
            data = self.pacientes_col.find_one({"id": paciente_id})
            return Paciente.from_dict(data) if data else None
        except Exception as e:
            print(f"✗ Error al obtener paciente: {e}")
            return None
    
    def listar_pacientes(self) -> List[Paciente]:
        """Listar todos los pacientes"""
        try:
            self._init_collections()
            pacientes = []
            for doc in self.pacientes_col.find():
                pacientes.append(Paciente.from_dict(doc))
            return pacientes
        except Exception as e:
            print(f"✗ Error al listar pacientes: {e}")
            return []
    
    def actualizar_paciente(self, paciente: Paciente) -> bool:
        """Actualizar datos de paciente"""
        try:
            self._init_collections()
            result = self.pacientes_col.update_one(
                {"id": paciente.id},
                {"$set": paciente.to_dict()}
            )
            if result.modified_count > 0:
                print(f"✓ Paciente {paciente.id} actualizado")
                return True
            else:
                print(f"✗ Paciente {paciente.id} no encontrado")
                return False
        except Exception as e:
            print(f"✗ Error al actualizar paciente: {e}")
            return False
    
    def eliminar_paciente(self, paciente_id: str) -> bool:
        """Eliminar paciente (y sus tensiones asociadas)"""
        try:
            self._init_collections()
            # Eliminar tensiones del paciente
            self.tensiones_col.delete_many({"idPaciente": paciente_id})
            
            # Eliminar paciente
            result = self.pacientes_col.delete_one({"id": paciente_id})
            if result.deleted_count > 0:
                print(f"✓ Paciente {paciente_id} eliminado")
                return True
            else:
                print(f"✗ Paciente {paciente_id} no encontrado")
                return False
        except Exception as e:
            print(f"✗ Error al eliminar paciente: {e}")
            return False
    
    def obtener_tensiones_paciente(self, paciente_id: str) -> List[Tension]:
        """Obtener todas las tensiones de un paciente."""
        try:
            self._init_collections()

            # DIAGNÓSTICO: muestra la estructura real de un documento de tensión
            primer_doc = self.tensiones_col.find_one()
            if primer_doc:
                claves = {k: v for k, v in primer_doc.items() if "paciente" in k.lower() or k == "_id"}
                print(f"DEBUG ESTRUCTURA tensiones: {claves}")
            else:
                print("DEBUG: La colección de tensiones está VACÍA")

            tensiones = []
            query = {"$or": [{"idPaciente": paciente_id}, {"id_paciente": paciente_id}]}
            for doc in self.tensiones_col.find(query).sort("fecha", -1):
                tensiones.append(Tension.from_dict(doc))
            print(f"DEBUG - Buscado: {paciente_id} | Encontrados: {len(tensiones)}")
            return tensiones
        except Exception as e:
            print(f"✗ Error al obtener tensiones: {e}")
            return []
    
    def agregar_tension(self, tension: Tension) -> bool:
        """Agregar nueva medición de tensión"""
        try:
            self._init_collections()
            self.tensiones_col.insert_one(tension.to_dict())
            print(f"✓ Tensión agregada para paciente {tension.idPaciente}")
            return True
        except Exception as e:
            print(f"✗ Error al agregar tensión: {e}")
            return False
    
    def cargar_datos_json(self, pacientes_json: list, tensiones_json: list) -> bool:
        """Cargar datos desde archivos JSON"""
        try:
            self._init_collections()
            
            # Limpiar colecciones existentes
            self.pacientes_col.delete_many({})
            self.tensiones_col.delete_many({})
            
            # Insertar pacientes
            if pacientes_json:
                self.pacientes_col.insert_many(pacientes_json)
            
            # Insertar tensiones
            if tensiones_json:
                self.tensiones_col.insert_many(tensiones_json)
            
            print(f"✓ Se cargaron {len(pacientes_json)} pacientes y {len(tensiones_json)} registros de tensión")
            return True
        except Exception as e:
            print(f"✗ Error al cargar datos: {e}")
            return False