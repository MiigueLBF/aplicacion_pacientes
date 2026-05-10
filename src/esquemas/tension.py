"""Modelo de Tensión Arterial"""
from dataclasses import dataclass
from datetime import datetime
from typing import Optional

from pymongo import cursor


@dataclass
class Tension:
    """Modelo de datos para una medición de tensión"""
    idPaciente: str
    sistolica: int
    diastolica: int
    metodo: str
    sitio: str
    brazalete: str
    dispositivo: str
    estado: str
    fecha: datetime
    valoracion: str
    valorEnRango: bool
    _id: Optional[str] = None

    @classmethod
    def obtener_tensiones_paciente(self, paciente_id):
        coleccion = self.db.get_collection("tensiones")
        # EL NOMBRE ENTRE COMILLAS DEBE SER IGUAL AL DE COMPASS
        query = {"idPaciente": paciente_id} 
        cursor = list(coleccion.find(query))
    
        # IMPORTANTE: Mira si esto imprime algo en la consola de VS Code
        print(f"DEBUG: Buscando {paciente_id} - Encontrados: {len(cursor)}")
    
        return [Tension.from_dict(t) for t in cursor]

    def from_dict(cls, data: dict) -> "Tension":
        """Crear instancia desde diccionario"""
        fecha = data.get("fecha")
        if isinstance(fecha, dict) and "$date" in fecha:
            fecha = datetime.fromisoformat(fecha["$date"].replace("Z", "+00:00"))
        
        return cls(
            idPaciente=data.get("idPaciente"),
            sistolica=data.get("sistolica"),
            diastolica=data.get("diastolica"),
            metodo=data.get("metodo"),
            sitio=data.get("sitio"),
            brazalete=data.get("brazalete"),
            dispositivo=data.get("dispositivo"),
            estado=data.get("estado"),
            fecha=fecha,
            valoracion=data.get("valoracion"),
            valorEnRango=data.get("valorEnRango"),
            _id=data.get("_id")
        )

    def to_dict(self) -> dict:
        """Convertir a diccionario"""
        return {
            "idPaciente": self.idPaciente,
            "sistolica": self.sistolica,
            "diastolica": self.diastolica,
            "metodo": self.metodo,
            "sitio": self.sitio,
            "brazalete": self.brazalete,
            "dispositivo": self.dispositivo,
            "estado": self.estado,
            "fecha": self.fecha,
            "valoracion": self.valoracion,
            "valorEnRango": self.valorEnRango,
        }
