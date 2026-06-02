from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func
from infrastructure.db.base import Base

class AgentSkill(Base):
    __tablename__ = "agent_skills"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False, unique=True)
    description = Column(String, nullable=True)
    code_content = Column(String, nullable=False) # The python or js script
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now(), server_default=func.now())
