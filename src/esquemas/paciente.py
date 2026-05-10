"""Modelo de Paciente"""
from dataclasses import dataclass, asdict
from datetime import datetime
from typing import Optional


@dataclass
class Paciente:
    """Modelo de datos para un paciente"""
    #id: str
    nombre: str
    apellido: str
    género: str
    fechaNacimiento: datetime
    _id: Optional[str] = None

    @classmethod
    def from_dict(cls, data: dict) -> "Paciente":
        """Crear instancia desde diccionario"""
        fecha = data.get("fechaNacimiento")
        if isinstance(fecha, dict) and "$date" in fecha:
            fecha = datetime.fromisoformat(fecha["$date"].replace("Z", "+00:00"))
        
        return cls(
            #id=data.get("_id"),
            nombre=data.get("nombre"),
            apellido=data.get("apellido"),
            género=data.get("género"),
            fechaNacimiento=fecha,
            _id=data.get("_id")
        )

    def to_dict(self) -> dict:
        """Convertir a diccionario"""
        return {
            #"id": self.id,
            "nombre": self.nombre,
            "apellido": self.apellido,
            "género": self.género,
            "fechaNacimiento": self.fechaNacimiento,
        }

    def edad(self) -> int:
        """Calcular edad del paciente"""
        hoy = datetime.now()
        return hoy.year - self.fechaNacimiento.year - (
            (hoy.month, hoy.day) < (self.fechaNacimiento.month, self.fechaNacimiento.day)
        )
