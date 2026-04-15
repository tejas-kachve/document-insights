from fastapi import APIRouter, HTTPException
from ..schemas import DocumentCreate
from ..services import create_document, get_document
from bson import ObjectId
from ..database import documents_collection

router = APIRouter()

@router.post("/documents", status_code=201)
def submit_document(data: DocumentCreate):
    result = create_document(data)
    return result


@router.get("/documents/{document_id}")
def get_document_status(document_id: str):
    doc = documents_collection.find_one({"_id": ObjectId(document_id)})
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")
    return {
        "status": doc["status"],
        "summary": doc.get("summary")
    }
