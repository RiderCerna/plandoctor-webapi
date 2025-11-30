from pydantic import BaseModel

class TipoSembrado(BaseModel):
    nombre: str
    descripcion: str
