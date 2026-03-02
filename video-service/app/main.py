from fastapi  import FastAPI
from app.db import engine, metadata
from app.models import videos
from app.routes import router


app = FastAPI()

@app.on_event("startup")
def startup():
    metadata.create_all(engine)

@app.get("/health")
def health():
        return {"status": "ok"}

app.include_router(router)