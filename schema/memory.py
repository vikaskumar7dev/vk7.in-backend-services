from pydantic import BaseModel
from typing import Dict, Any, Optional
from datetime import datetime

class AgentMemoryBase(BaseModel):
    agent_id: int
    memory_type: str = "short_term"
    content: Dict[str, Any]

class AgentMemoryCreate(AgentMemoryBase):
    pass

class AgentMemoryInDBBase(AgentMemoryBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

class AgentMemory(AgentMemoryInDBBase):
    pass
