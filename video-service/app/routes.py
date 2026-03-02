from fastapi import APIRouter, HTTPException
from app.db import engine
from pydantic import BaseModel
from app.models import videos
from uuid import UUID, uuid4
from sqlalchemy import insert, select
from datetime import date, datetime

router = APIRouter()

class CreateVideoRequest(BaseModel):
    title: str
    description: str | None = None
    uploader_id: UUID
    duration_seconds: int

    @router.post("/videos")
    def create_video(payload:CreateVideoRequest):
            video_id = uuid4()

            stmt = insert(videos).values(
                id=video_id,
                title=payload.title,
                description=payload.description,
                uploader_id=payload.uploader_id,
                duration_seconds=payload.duration_seconds,
                status="uploaded",
                created_at=datetime.utcnow(),
                updated_at=datetime.utcnow())

            try:
                with engine.begin() as connection:
                    connection.execute(stmt)

                return {
                    "id": video_id,
                    "title": payload.title,
                    "status": "uploaded"
                    }

            except Exception as ex:
                raise HTTPException(status_code=500,detail=str(e))


    @router.get("/videos")
    def list_videos():
        stmt = select(videos)

        try: 
            with engine.connect() as connection:
                result = connection.execute(stmt)
                rows = result.fetchall()

                return [
                    {
                        "id": row.id,
                        "title": row.title,
                        "description": row.description,
                        "uploader_id": row.uploader_id,
                        "duration_seconds": row.duration_seconds,
                        "status": row.status,
                        "created_at": row.created_at,
                        "updated_at": row.updated_at
                    }
                    for row in rows
                    ]

        except Exception as ex:
            raise HTTPException(status_code=500, detail=str(ex))