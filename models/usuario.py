from pydantic import BaseModel, Field
from typing import Optional
from datetime import date
from bson import ObjectId

class PyObjectId(ObjectId):
    @classmethod
    def __get_validators__(cls):
        yield cls.validate

    @classmethod
    def validate(cls, v):
        if not ObjectId.is_valid(v):
            raise ValueError("Invalid ObjectId")
        return ObjectId(v)

    @classmethod
    def __get_pydantic_json_schema__(cls, schema):
        schema.update(type="string")

class Usuario(BaseModel):
    id: Optional[PyObjectId] = Field(alias="_id")  # Campo MongoDB _id
    usuario: str
    clave: str
    nombres: str
    apellidos: str
    direccion: str
    celular:str
    fecha_nacimiento: date

    class Config:
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}

class Usuario(BaseModel):
    usuario: str
    clave: str
    nombres: str
    apellidos: str
    direccion: str
    celular:str
    fecha_nacimiento: str