from pydantic import BaseModel
from typing import Union, List, Dict

class ResponseModel(BaseModel):
    isValid: bool
    content: Union[List[Dict], Dict, str]  # Puede ser lista, objeto o mensaje de error
