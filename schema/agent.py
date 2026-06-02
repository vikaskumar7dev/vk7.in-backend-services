from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class AgentBase(BaseModel):
    name: str
    role: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = "idle"

class AgentCreate(AgentBase):
    pass

class AgentUpdate(AgentBase):
    name: Optional[str] = None

class AgentInDBBase(AgentBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class Agent(AgentInDBBase):
    pass
