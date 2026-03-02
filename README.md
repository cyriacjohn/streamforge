# 🎥 StreamForge – Video Service

Backend-first video microservice built with FastAPI, PostgreSQL, SQLAlchemy Core, and Docker.

This service is the foundational component of **StreamForge**, a distributed event-driven backend architecture designed to model real-world streaming systems.

---

## 🧠 Purpose

This project is not a CRUD tutorial.

It is an architectural exercise focused on:

- Clean service boundaries  
- Explicit SQL modeling (no ORM magic)  
- Containerized infrastructure  
- Transaction safety  
- Layered backend architecture  
- Production-style project structure  

The goal is to build backend credibility through deliberate system design.

---

## 🏗 Architecture (Current Phase)


FastAPI
↓
Repository Layer
↓
SQLAlchemy Core
↓
PostgreSQL (Dockerized)


### Key Characteristics

- Explicit table definitions
- UUID-based primary keys (distributed-safe)
- Transaction-controlled writes
- Clean separation between HTTP layer and data layer
- Containerized PostgreSQL environment
- SQL echo enabled for query visibility

---

## 📦 Tech Stack

- Python 3.11+
- FastAPI
- SQLAlchemy Core
- PostgreSQL 15
- Docker & Docker Compose
- Pydantic

---

## 📁 Project Structure


video-service/
│
├── app/
│ ├── main.py # FastAPI app entrypoint
│ ├── db.py # Engine + metadata
│ ├── models.py # Table definitions (Core)
│ ├── routes.py # HTTP layer
│ └── repositories/
│ └── video_repository.py
│
├── docker-compose.yml
├── requirements.txt
└── README.md


---

## 🚀 How To Run

### 1️⃣ Start PostgreSQL

```bash
docker compose up -d
2️⃣ Activate Virtual Environment
python -m venv venv
venv\Scripts\activate
3️⃣ Install Dependencies
pip install -r requirements.txt
4️⃣ Start FastAPI
uvicorn app.main:app --reload
🔍 API Endpoints
Health Check
GET /health
Create Video
POST /videos

Example body:

{
  "title": "Test Video",
  "description": "Testing insert",
  "uploader_id": "11111111-1111-1111-1111-111111111111",
  "duration_seconds": 120
}
List Videos
GET /videos
