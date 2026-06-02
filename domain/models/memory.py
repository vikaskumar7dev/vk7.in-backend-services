from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, JSON
from sqlalchemy.sql import func
from infrastructure.db.base import Base

class AgentMemory(Base):
    __tablename__ = "agent_memories"

    id = Column(Integer, primary_key=True, index=True)
    agent_id = Column(Integer, ForeignKey("agents.id", ondelete="CASCADE"), nullable=False)
    memory_type = Column(String, default="short_term") # short_term, long_term
    content = Column(JSON, nullable=False) # JSON blob for conversation or context
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
