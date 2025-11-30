from fastapi import APIRouter
from models.estado import Estado
from models.response import ResponseModel
from db import db
from utils import document_to_dict  # Importa la función desde utils.py

router = APIRouter()

@router.get("/list", response_model=ResponseModel)
async def list_estados():
    estados = await db.estados.find().to_list(100)
    return ResponseModel(isValid=True, content=[document_to_dict(estado) for estado in estados])

@router.post("/create", response_model=ResponseModel)
async def create_estado(estado: Estado):
    estado_dict = estado.dict()
    result = await db.estados.insert_one(estado_dict)
    return ResponseModel(isValid=True, content={"id": str(result.inserted_id)})
