from pydantic import BaseModel
from typing import Optional

class CodigoToken(BaseModel):
    codigo: str
    descripcion: Optional[str] = None
    fechaRegistro: str
