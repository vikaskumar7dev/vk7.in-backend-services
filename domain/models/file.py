from sqlalchemy import Column, Integer, String, DateTime, Text
from sqlalchemy.sql import func
from infrastructure.db.base import Base

class AgentFile(Base):
    __tablename__ = "agent_files"

    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String, index=True, nullable=False)
    file_type = Column(String, default="md")
    content = Column(Text, nullable=False) # Storing raw MD content
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now(), server_default=func.now())
