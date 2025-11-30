from pydantic import BaseModel

class TipoCuidado(BaseModel):
    nombre_cuidado: str
    descripcion: str
