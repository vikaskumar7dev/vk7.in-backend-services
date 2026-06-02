from fastapi import APIRouter
from api.routes import agent, memory, skills, files
from api.endpoints import documents

api_router = APIRouter()
api_router.include_router(agent.router, prefix="/agents", tags=["agents"])
api_router.include_router(memory.router, prefix="/memory", tags=["memory"])
api_router.include_router(skills.router, prefix="/skills", tags=["skills"])
api_router.include_router(files.router, prefix="/files", tags=["files"])
api_router.include_router(documents.router, prefix="/documents", tags=["documents"])
