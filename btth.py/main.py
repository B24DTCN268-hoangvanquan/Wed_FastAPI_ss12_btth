from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from schemas import DocumentCreate, DocumentResponse
from services import *

Base.metadata.create_all(bind=engine)
app = FastAPI()

@app.get("/documents")
def get_documents(db: Session = Depends(get_db)):
    return get_all_documents(db)

@app.post("/documents", response_model=DocumentResponse)
def create_document(
    document: DocumentCreate,
    db: Session = Depends(get_db)
):
    return add_document(document, db)

@app.delete("/documents/{document_id}")
def remove_document(
    document_id: int,
    db: Session = Depends(get_db)
):
    return delete_document(document_id, db)