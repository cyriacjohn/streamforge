from sqlalchemy import create_engine, MetaData
from app.config import DATABASE_URL

# Create engine
engine = create_engine(DATABASE_URL, echo = True)

# Metadata object for SQLAlchemy Core
metadata = MetaData()
