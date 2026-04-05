from sqlmodel import create_engine
from core.config import settings

engine = create_engine(settings.get_database_url, echo=settings.DEBUG, pool_pre_ping=True)