from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class HistorialCuidado(BaseModel):
    fecha_hora: datetime
    cuidado: str

class PlantaSembrada(BaseModel):
    usuario: str
    planta: str  # Puede ser cualquier nombre
    tipo_sembrado: str  # Este campo almacenará el nombre del tipo de sembrado
    fecha: str
    estado: str
    fecha_ultima_regada: str
    foto_url: str
    historial_cuidado: List[HistorialCuidado] = []  # Historial de cuidados
