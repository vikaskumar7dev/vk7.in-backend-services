from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func
from infrastructure.db.base import Base

class Agent(Base):
    __tablename__ = "agents"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False)
    role = Column(String, nullable=True)
    description = Column(String, nullable=True)
    status = Column(String, default="idle") # idle, running, error
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now(), server_default=func.now())
