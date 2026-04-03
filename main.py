from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Diary(BaseModel):
    id: int         # identifier
    date: str       # date (YYYY-MM-dd)
    emotion: str    # Emotion Emoji
    content: str    # diary content


# temp Database
# TODO: Test Code
db = []

# Create Diary (POST)
@app.post("/diaries")
def create_diary(diary: Diary):
    db.append(diary)    # save diary in db
    return {"message" : "Success to save diary", "data" : diary}


# Read Diary (GET)
@app.get("/diaries")
def get_diary():
    return {"total_count" : len(db), "diaries" : db}
