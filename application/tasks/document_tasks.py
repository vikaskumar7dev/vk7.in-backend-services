import asyncio
from sqlalchemy.ext.asyncio import AsyncSession
from infrastructure.celery.app import celery_app
from infrastructure.db.session import SessionLocal
from domain.models.document import Document, DocumentStatus
from domain.models.chunk import DocumentChunk
from application.services.parser import process_file_into_chunks
from application.services.embedder import generate_embeddings

async def process_document_async(document_id: int):
    """
    Async implementation of the document processing pipeline.
    """
    async with SessionLocal() as db:
        # Fetch document
        doc = await db.get(Document, document_id)
        if not doc:
            print(f"Document {document_id} not found.")
            return

        try:
            # Mark processing
            doc.status = DocumentStatus.PROCESSING
            await db.commit()

            # 1. Parse and chunk
            chunks_data = process_file_into_chunks(doc.file_path)
            
            if not chunks_data:
                raise ValueError("No text extracted from document.")

            # 2. Extract texts for embedding
            texts = [c["text_content"] for c in chunks_data]
            
            # 3. Generate embeddings
            embeddings = generate_embeddings(texts)
            
            # 4. Save chunks to DB
            db_chunks = []
            for i, chunk_data in enumerate(chunks_data):
                db_chunk = DocumentChunk(
                    document_id=doc.id,
                    chunk_index=chunk_data["chunk_index"],
                    text_content=chunk_data["text_content"],
                    embedding=embeddings[i],
                    page_number=chunk_data.get("page_number"),
                    line_numbers=chunk_data.get("line_numbers")
                )
                db_chunks.append(db_chunk)
                
            db.add_all(db_chunks)
            
            # 5. Mark completed
            doc.status = DocumentStatus.COMPLETED
            await db.commit()
            print(f"Successfully processed document {document_id}.")

        except Exception as e:
            print(f"Failed to process document {document_id}: {e}")
            doc.status = DocumentStatus.FAILED
            await db.commit()
            raise e

@celery_app.task
def process_document(document_id: int):
    """
    Celery task wrapper to run the async pipeline.
    """
    asyncio.run(process_document_async(document_id))
