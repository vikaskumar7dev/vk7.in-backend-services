from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class AgentFileBase(BaseModel):
    filename: str
    file_type: str = "md"
    content: str

class AgentFileCreate(AgentFileBase):
    pass

class AgentFileUpdate(AgentFileBase):
    filename: Optional[str] = None
    content: Optional[str] = None

class AgentFileInDBBase(AgentFileBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class AgentFile(AgentFileInDBBase):
    pass
