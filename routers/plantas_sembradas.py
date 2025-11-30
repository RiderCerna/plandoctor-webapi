from fastapi import APIRouter, HTTPException
from models.planta_sembrada import PlantaSembrada
from models.response import ResponseModel
from db import db
from bson import ObjectId
from utils import document_to_dict  # Importa la función desde utils.py
from pydantic import BaseModel
from datetime import datetime

router = APIRouter()

def document_to_dict(doc):
    doc["_id"] = str(doc["_id"])
    return doc


class CareInput(BaseModel):
    cuidado: str  # Tipo de cuidado, como "Riego" o "Abono"
    fecha_hora: datetime  # Fecha y hora del cuidado

@router.post("/register", response_model=ResponseModel)
async def register_planted_plant(planted_plant: PlantaSembrada):
    # Solo verifica si el tipo de sembrado existe
    tipo_sembrado = await db.tipos_sembrado.find_one({"nombre": planted_plant.tipo_sembrado})
    if not tipo_sembrado:
        raise HTTPException(status_code=400, detail="No se encontró el tipo de sembrado")

    # Insertar la planta sembrada con el nombre personalizado
    planted_plant_dict = planted_plant.dict()
    result = await db.plantas_sembradas.insert_one(planted_plant_dict)
    return ResponseModel(isValid=True, content={"id": str(result.inserted_id)})

@router.get("/list", response_model=ResponseModel)
async def list_plantas_sembradas():
    plantas_sembradas = await db.plantas_sembradas.find().to_list(100)
    return ResponseModel(isValid=True, content=[document_to_dict(planta) for planta in plantas_sembradas])

@router.get("/list/{usuario}", response_model=ResponseModel)
async def list_planted_plants(usuario: str):
    pipeline = [
        {"$match": {"usuario": usuario}},
        {
            "$lookup": {
                "from": "tipos_sembrado",
                "localField": "tipo_sembrado",
                "foreignField": "nombre",
                "as": "tipo_sembrado_info"
            }
        },
        {"$unwind": "$tipo_sembrado_info"},
        {
            "$project": {
                "usuario": 1,
                "planta": 1,
                "fecha": 1,
                "estado": 1,
                "fecha_ultima_regada": 1,
                "foto_url": 1,
                "tipo_sembrado": "$tipo_sembrado_info.nombre"  # Usar el nombre del tipo de sembrado
            }
        }
    ]
    planted_plants = await db.plantas_sembradas.aggregate(pipeline).to_list(100)
    return ResponseModel(isValid=True, content=[document_to_dict(planted_plant) for planted_plant in planted_plants])

@router.post("/planted_plants/add_care/{planted_plant_id}", response_model=ResponseModel)
async def add_care_to_planted_plant(planted_plant_id: str, care_entry: CareInput):
    care_data = care_entry.dict()
    
    # Convertir el ID a ObjectId
    try:
        planted_plant_object_id = ObjectId(planted_plant_id)
    except Exception:
        return ResponseModel(isValid=False, content="ID de planta inválido")
    
    # Agregar la entrada de cuidado al campo `historialCuidado`
    result = await db.plantas_sembradas.update_one(
        {"_id": planted_plant_object_id},
        {"$push": {"historialCuidado": {"$each": [care_data], "$position": 0}}}
    )
    
    if result.modified_count == 0:
        return ResponseModel(isValid=False, content="No se encontró la planta")
    
    return ResponseModel(isValid=True, content={"message": "Se registró correctamente"})


@router.get("/planted_plants/{planted_plant_id}", response_model=ResponseModel)
async def get_planted_plant(planted_plant_id: str):
    # Buscar la planta sembrada por su ID
    planted_plant = await db.plantas_sembradas.find_one({"_id": ObjectId(planted_plant_id)})
    
    if not planted_plant:
        return ResponseModel(isValid=False, content="Planted plant not found")
    
    # Convertir el documento a diccionario y devolverlo
    planted_plant_dict = document_to_dict(planted_plant)
    return ResponseModel(isValid=True, content=planted_plant_dict)







