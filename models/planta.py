from pydantic import BaseModel
from typing import List


class Planta(BaseModel):
    nombre: str
    tipo_sembrado: List[str]  # Ahora es una lista de cadenas
    descripcion: str
    url_foto: str = None
    descripcion_como_sembrar: str
    descripcion_como_cuidar: str
    videos: List[str] = []  # Lista de URLs para los videos

