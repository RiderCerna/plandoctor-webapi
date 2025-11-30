from fastapi import APIRouter
from models.tipo_cuidado import TipoCuidado
from models.response import ResponseModel
from db import db
from utils import document_to_dict  # Importa la función desde utils.py

router = APIRouter()

@router.get("/list", response_model=ResponseModel)
async def list_tipos_cuidado():
    tipos_cuidado = await db.tipos_cuidado.find().to_list(100)
    return ResponseModel(isValid=True, content=[document_to_dict(tipo) for tipo in tipos_cuidado])
