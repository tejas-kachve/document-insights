from fastapi import APIRouter
from ..database import documents_collection

router = APIRouter()

@router.get("/users/{user_id}/documents")
def list_user_documents(
    user_id: str,
    page: int = 1,
    page_size: int = 10
):

    query = {
        "user_id": user_id,
        "status": "completed"
    }

    skip = (page - 1) * page_size

    docs = list(
        documents_collection.find(query)
        .skip(skip)
        .limit(page_size)
    )

    for doc in docs:
        doc["_id"] = str(doc["_id"])

    return {
        "page": page,
        "page_size": page_size,
        "documents": docs
    }