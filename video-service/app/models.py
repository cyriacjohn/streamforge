from sqlalchemy import Table, Column, String, Integer, Text, TIMESTAMP
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy import func
from app.db import metadata

videos = Table(
    "videos",
    metadata,
    Column("id", UUID(as_uuid=True), primary_key=True),
    Column("title", String(255), nullable=False),
    Column("description", Text),
    Column("uploader_id", UUID(as_uuid=True), nullable=False),
    Column("duration_seconds", Integer, nullable=False),
    Column("status", String(50), nullable=False),
    Column("created_at", TIMESTAMP, nullable=False, server_default=func.now()),
    Column("updated_at", TIMESTAMP, nullable=False, server_default=func.now())
    )