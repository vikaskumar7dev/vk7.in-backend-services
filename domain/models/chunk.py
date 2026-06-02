from sqlalchemy import Column, Integer, String, Text, ForeignKey
from pgvector.sqlalchemy import Vector
from infrastructure.db.base import Base

class DocumentChunk(Base):
    __tablename__ = "document_chunks"

    id = Column(Integer, primary_key=True, index=True)
    document_id = Column(Integer, ForeignKey("documents.id", ondelete="CASCADE"), index=True, nullable=False)
    chunk_index = Column(Integer, nullable=False)
    text_content = Column(Text, nullable=False)
    embedding = Column(Vector(1536)) # Assuming text-embedding-3-small (1536 dimensions)
    
    # Metadata
    page_number = Column(Integer, nullable=True)
    line_numbers = Column(String, nullable=True) # e.g., "10-20"
