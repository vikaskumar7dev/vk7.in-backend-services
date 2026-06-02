from infrastructure.repositories.base import CRUDBase
from domain.models.file import AgentFile
from schema.file import AgentFileCreate, AgentFileUpdate

class CRUDFile(CRUDBase[AgentFile, AgentFileCreate, AgentFileUpdate]):
    pass

file = CRUDFile(AgentFile)
