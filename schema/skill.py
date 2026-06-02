from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class AgentSkillBase(BaseModel):
    name: str
    description: Optional[str] = None
    code_content: str

class AgentSkillCreate(AgentSkillBase):
    pass

class AgentSkillUpdate(AgentSkillBase):
    name: Optional[str] = None
    code_content: Optional[str] = None

class AgentSkillInDBBase(AgentSkillBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class AgentSkill(AgentSkillInDBBase):
    pass
