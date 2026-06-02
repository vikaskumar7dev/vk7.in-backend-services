from infrastructure.repositories.base import CRUDBase
from domain.models.agent import Agent
from schema.agent import AgentCreate, AgentUpdate

class CRUDAgent(CRUDBase[Agent, AgentCreate, AgentUpdate]):
    pass

agent = CRUDAgent(Agent)
