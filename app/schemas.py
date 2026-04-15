from pydantic import BaseModel, Field
from typing import Optional

class DocumentCreate(BaseModel):
    user_id: str = Field(..., min_length=1)
    title: str = Field(..., min_length=1)
    content: str = Field(..., min_length=5)


class DocumentResponse(BaseModel):
    document_id: str
    status: str
    summary: Optional[str] = None