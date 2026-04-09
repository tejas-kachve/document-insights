from fastapi import APIRouter,HTTPException
from bson import ObjectId
from pydantic import BaseModel
from ..database import documents_collection
from ..services.document_service import create_document
from ..services.rate_limit_service import check_user_limit

router=APIRouter()


class DocumentCreate(BaseModel):
    user_id:str
    title:str
    content:str


@router.post("/documents",status_code=201)
def submit_document(data:DocumentCreate):
    if not check_user_limit(data.user_id):
        raise HTTPException(status_code=429,detail="Too many active documents")
    return create_document(data)


@router.get("/documents/{document_id}")
def get_document(document_id:str):
    doc=documents_collection.find_one({"_id":ObjectId(document_id)})
    if not doc:
        raise HTTPException(status_code=404,detail="Document not found")
    return {
        "status":doc["status"],
        "summary":doc.get("summary")
    }
