from pydantic import BaseModel

class Estado(BaseModel):
    nombre: str
    descripcion: str
