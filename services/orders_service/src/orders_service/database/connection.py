from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from orders_service.core.config import settings

DATABASE_URL = str(settings.database_url)
engine = create_engine(DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, class_=Session, autoflush=False, bind=engine)

def get_db():
    Session = SessionLocal()

    try:
        yield Session
    finally:
        Session.close()  