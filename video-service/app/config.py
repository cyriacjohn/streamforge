import os

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://streamforge:streamforge@localhost:5432/streamforge_video")