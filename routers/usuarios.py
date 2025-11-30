from fastapi import APIRouter, HTTPException
from models.usuario import Usuario
from models.response import ResponseModel
from db import db
from utils import document_to_dict  # Importa la función desde utils.py

router = APIRouter()

@router.post("/register", response_model=ResponseModel)
async def register_user(user: Usuario):
    # Verificar si el usuario ya existe
    existing_user = await db.usuarios.find_one({"usuario": user.usuario})
    if existing_user:
        raise HTTPException(status_code=400, detail="Usuario ya existe")

    # Insertar el nuevo usuario en la base de datos
    user_dict = user.dict()
    result = await db.usuarios.insert_one(user_dict)
    return ResponseModel(isValid=True, content={"id": str(result.inserted_id)})

@router.get("/list", response_model=ResponseModel)
async def list_users():
    users = await db.usuarios.find().to_list(100)
    users_list = [document_to_dict(user) for user in users]
    return ResponseModel(isValid=True, content=users_list)

@router.put("/change-password/{user_id}", response_model=ResponseModel)
async def change_password(user_id: str, new_password: str):
    result = await db.usuarios.update_one({"_id": user_id}, {"$set": {"clave": new_password}})
    if result.modified_count == 0:
        return ResponseModel(isValid=False, content="User not found")
    return ResponseModel(isValid=True, content={"message": "Clave incorrecta"})

@router.post("/login", response_model=ResponseModel)
async def login_user(usuario: str, clave: str):
    user = await db.usuarios.find_one({"usuario": usuario, "clave": clave})
    print("---------------------------------------------------------------------------------")
    print(db.usuarios)
    print(user)

    if user is None:
        return ResponseModel(isValid=False, content="Usuario o clave incorrecta")
    
    # Devuelve el código actual del usuario (TokenActual)
    return ResponseModel(isValid=True, content={
        "usuario": user["usuario"],
        "nombres": user["nombres"],
        "apellidos": user["apellidos"],
        "celular": user["celular"],
        "direccion": user["direccion"],
        "codigo": user.get("TokenActual", "No code assigned")
    })


@router.post("/assign-code/{user_id}/{codigo_id}", response_model=ResponseModel)
async def assign_code_to_user(user_id: str, codigo_id: str):
    # Verifica que el código exista en `CodigosTokens`
    codigo = await db.codigos_tokens.find_one({"_id": codigo_id})
    if not codigo:
        raise HTTPException(status_code=404, detail="Code not found")

    # Asigna el código al usuario
    result = await db.usuarios.update_one(
        {"_id": user_id},
        {"$set": {"TokenActual": codigo["codigo"]}}
    )
    
    if result.modified_count == 0:
        return ResponseModel(isValid=False, content="User not found or code assignment failed")
    
    return ResponseModel(isValid=True, content={"message": "Code assigned to user", "code": codigo["codigo"]})