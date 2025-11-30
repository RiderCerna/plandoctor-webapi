from fastapi import APIRouter
from models.planta import Planta
from models.response import ResponseModel
from db import db
from utils import document_to_dict  # Importa la función desde utils.py

router = APIRouter()

@router.post("/register", response_model=ResponseModel)
async def register_planta(planta: Planta):
    planta_dict = planta.dict()
    result = await db.plantas.insert_one(planta_dict)
    return ResponseModel(isValid=True, content={"id": str(result.inserted_id)})

@router.get("/list", response_model=ResponseModel)
async def list_plantas():
    plantas = await db.plantas.find().to_list(100)
    return ResponseModel(isValid=True, content=[document_to_dict(planta) for planta in plantas])
