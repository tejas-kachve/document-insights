from fastapi import FastAPI
from app.routes.documents import router as DocumentsRouter
from app.routes.users import router as UsersRouter


app=FastAPI(title="Document Insights")


app.include_router(DocumentsRouter, tags=['documents'], prefix='/documents')
app.include_router(UsersRouter, tags=['users'], prefix='/users')

@app.get("/health")
def health():
    return {"status":"ok"}
