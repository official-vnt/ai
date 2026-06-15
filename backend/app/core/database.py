from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, declarative_base
import chromadb
from app.core.config import settings

# --- SQLite Setup ---
engine = create_async_engine(settings.DATABASE_URL, echo=False)
AsyncSessionLocal = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)
Base = declarative_base()

async def get_db():
    async with AsyncSessionLocal() as session:
        yield session

# --- Redis Setup (Mocked for now) ---
# We use a simple local dict since we are skipping Docker
class MockRedis:
    def __init__(self):
        self.data = {}
    def set(self, k, v): self.data[k] = v
    def get(self, k): return self.data.get(k)
redis_client = MockRedis()

# --- ChromaDB Setup (Local persistent) ---
chroma_client = chromadb.PersistentClient(path=settings.CHROMA_PERSIST_DIR)
