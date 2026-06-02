import os
import shutil
from typing import List, Optional
from fastapi import APIRouter, Depends, UploadFile, File, HTTPException, BackgroundTasks
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from pydantic import BaseModel

from infrastructure.db.session import get_db
from domain.models.document import Document, DocumentStatus
from domain.models.chunk import DocumentChunk
from application.tasks.document_tasks import process_document
from application.services.embedder import generate_embedding

router = APIRouter()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

class RetrieveRequest(BaseModel):
    query: str
    top_k: int = 5
    user_id: Optional[str] = None

class ChunkResponse(BaseModel):
    id: int
    document_id: int
    text_content: str
    page_number: Optional[int]
    line_numbers: Optional[str]
    similarity: float

@router.post("/upload")
async def upload_document(
    file: UploadFile = File(...),
    user_id: Optional[str] = None,
    db: AsyncSession = Depends(get_db)
):
    """
    Uploads a file, saves it to disk, creates a Document record,
    and enqueues a Celery task for processing.
    """
    if not file.filename:
        raise HTTPException(status_code=400, detail="Filename not provided")

    file_path = os.path.join(UPLOAD_DIR, file.filename)
    
    # Save file
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
        
    # Create DB record
    doc = Document(
        filename=file.filename,
        file_path=file_path,
        user_id=user_id,
        status=DocumentStatus.PENDING
    )
    db.add(doc)
    await db.commit()
    await db.refresh(doc)
    
    # Enqueue Celery Task
    process_document.delay(doc.id)
    
    return {"message": "Document uploaded and processing started.", "document_id": doc.id}

@router.post("/retrieve", response_model=List[ChunkResponse])
async def retrieve_documents(
    request: RetrieveRequest,
    db: AsyncSession = Depends(get_db)
):
    """
    Retrieves the most relevant chunks for a given query using vector similarity.
    """
    # 1. Embed query
    try:
        query_embedding = generate_embedding(request.query)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating embedding: {str(e)}")

    # 2. Vector search
    # Using L2 distance or cosine distance. cosine distance is usually preferred for OpenAI embeddings
    # In pgvector, cosine distance operator is `<=>`
    # We want to order by cosine distance ascending (smaller distance = higher similarity)
    # We can also compute similarity as 1 - distance
    
    stmt = (
        select(
            DocumentChunk,
            DocumentChunk.embedding.cosine_distance(query_embedding).label("distance")
        )
        .join(Document, Document.id == DocumentChunk.document_id)
    )

    if request.user_id:
        stmt = stmt.where(Document.user_id == request.user_id)
        
    stmt = stmt.order_by("distance").limit(request.top_k)
    
    result = await db.execute(stmt)
    rows = result.all()
    
    response = []
    for chunk, distance in rows:
        similarity = 1 - distance
        response.append(ChunkResponse(
            id=chunk.id,
            document_id=chunk.document_id,
            text_content=chunk.text_content,
            page_number=chunk.page_number,
            line_numbers=chunk.line_numbers,
            similarity=similarity
        ))
        
    return response
