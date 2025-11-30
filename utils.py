# utils.py
from bson import ObjectId

def document_to_dict(doc):
    """Convierte el campo _id de ObjectId a string para serialización."""
    doc['_id'] = str(doc['_id'])  # Convertir ObjectId a string
    return doc
