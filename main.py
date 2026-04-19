from fastapi import FastAPI, Depends
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.orm import declarative_base

# ==========================================
# 1. Database Configuration (SQLite)
# ==========================================
# Create a local SQLite database file named 'diary.db'
SQLALCHEMY_DATABASE_URL = "sqlite:///./diary.db"

# Create the database engine
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})

# Set up the session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for Database Models
Base = declarative_base()

# ==========================================
# 2. Database Models (SQLAlchemy)
# ==========================================
class DBDiary(Base):
    __tablename__ = "diaries"

    id = Column(Integer, primary_key=True, index=True)
    writer = Column(String)
    date = Column(String, index=True)
    emotion = Column(String)
    content = Column(String)

# Create tables in the database
Base.metadata.create_all(bind=engine)

# ==========================================
# 3. Data Schemas (Pydantic)
# ==========================================
# Schema for creating a new diary entry
class DiaryCreate(BaseModel):
    writer: str
    date: str
    emotion: str
    content: str

# ==========================================
# 4. API Endpoints
# ==========================================
app = FastAPI()

# Dependency to get the database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Create a new diary (POST)
@app.post("/diaries")
def create_diary(diary: DiaryCreate, db: Session = Depends(get_db)):
    new_diary = DBDiary(
        writer=diary.writer, 
        date=diary.date, 
        emotion=diary.emotion, 
        content=diary.content
    )
    
    db.add(new_diary)
    db.commit()
    db.refresh(new_diary)

    return {
        "resultCode" : 200, 
        "message" : "Success",
        "data" : {
            "diary" : new_diary
        }
     }

# Retrieve all diaries (GET)
@app.get("/diaries")
def get_diaries(db: Session = Depends(get_db)):
    # Query all entries from the 'diaries' table
    diaries = db.query(DBDiary).all()
    return {
        "resultCode" : 200, 
        "message" : "Success",
        "total_count": len(diaries), 
        "diaries": diaries
    }