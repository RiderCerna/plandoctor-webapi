from fastapi import APIRouter, HTTPException
from models.codigo_token import CodigoToken
from models.response import ResponseModel
from db import db
from datetime import datetime

router = APIRouter()

# Registrar un nuevo código
@router.post("/register", response_model=ResponseModel)
async def register_codigo_token(codigo_token: CodigoToken):
    codigo_token_dict = codigo_token.dict()
    codigo_token_dict["fechaRegistro"] = datetime.now().isoformat()  # Añadir fecha actual de registro
    result = await db.codigos_tokens.insert_one(codigo_token_dict)
    return ResponseModel(isValid=True, content={"id": str(result.inserted_id)})

# Listar todos los códigos
@router.get("/list", response_model=ResponseModel)
async def list_codigos_tokens():
    codigos = await db.codigos_tokens.find().to_list(100)
    codigos_list = [document_to_dict(codigo) for codigo in codigos]
    return ResponseModel(isValid=True, content=codigos_list)

# Eliminar un código por ID
@router.delete("/delete/{codigo_id}", response_model=ResponseModel)
async def delete_codigo_token(codigo_id: str):
    result = await db.codigos_tokens.delete_one({"_id": codigo_id})
    if result.deleted_count == 0:
        return ResponseModel(isValid=False, content="CodigoToken not found")
    return ResponseModel(isValid=True, content={"message": "CodigoToken deleted"})
