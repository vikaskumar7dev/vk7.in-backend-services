from infrastructure.repositories.base import CRUDBase
from domain.models.skill import AgentSkill
from schema.skill import AgentSkillCreate, AgentSkillUpdate

class CRUDSkill(CRUDBase[AgentSkill, AgentSkillCreate, AgentSkillUpdate]):
    pass

skill = CRUDSkill(AgentSkill)
