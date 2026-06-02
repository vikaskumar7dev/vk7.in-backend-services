import asyncio
from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy import text
from common.config import settings
from infrastructure.db.base import Base
from domain.models import *  # This will import all models and register them with Base

engine = create_async_engine(settings.SQLALCHEMY_DATABASE_URI)

async def init_db():
    async with engine.begin() as conn:
        # Create pgvector extension
        await conn.execute(text("CREATE EXTENSION IF NOT EXISTS vector;"))
        
        # Create all tables
        await conn.run_sync(Base.metadata.create_all)
    
    print("Database tables created successfully.")

if __name__ == "__main__":
    asyncio.run(init_db())
