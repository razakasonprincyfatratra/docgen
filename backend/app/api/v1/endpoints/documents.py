from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.document import Document

router = APIRouter()

@router.get("/")
def get_documents(db: Session = Depends(get_db)):
    documents = db.query(Document).all()
    return documents

@router.get("/{document_id}")
def get_document(document_id: int, db: Session = Depends(get_db)):
    document = db.query(Document).filter(Document.id == document_id).first()
    if not document:
        raise HTTPException(status_code=404, detail="Document non trouvé")
    return document

@router.post("/")
def create_document(titre: str, contenu: str, type_document: str, user_id: int, db: Session = Depends(get_db)):
    new_doc = Document(
        titre=titre,
        contenu=contenu,
        type_document=type_document,
        user_id=user_id
    )
    db.add(new_doc)
    db.commit()
    db.refresh(new_doc)
    return new_doc