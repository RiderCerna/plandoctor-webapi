from fastapi import APIRouter
from models.tipo_sembrado import TipoSembrado
from models.response import ResponseModel
from db import db
from utils import document_to_dict  # Importa la función desde utils.py

router = APIRouter()

@router.get("/list", response_model=ResponseModel)
async def list_tipos_sembrado():
    tipos_sembrado = await db.tipos_sembrado.find().to_list(100)
    return ResponseModel(isValid=True, content=[document_to_dict(tipo) for tipo in tipos_sembrado])

@router.post("/create", response_model=ResponseModel)
async def create_tipo_sembrado(tipo_sembrado: TipoSembrado):
    tipo_sembrado_dict = tipo_sembrado.dict()
    result = await db.tipos_sembrado.insert_one(tipo_sembrado_dict)
    return ResponseModel(isValid=True, content={"id": str(result.inserted_id)})
