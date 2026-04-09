from fastapi import APIRouter
from ..database import documents_collection

router=APIRouter()

@router.get("/users/{user_id}/documents")
def list_documents(user_id:str,page:int=1,page_size:int=10,status:str|None=None):
    query={"user_id":user_id}
    if status:
        query["status"]=status

    skip=(page-1)*page_size
    docs=list(
        documents_collection.find(query)
        .skip(skip)
        .limit(page_size)
    )
    for d in docs:
        d["_id"]=str(d["_id"])
    return docs
