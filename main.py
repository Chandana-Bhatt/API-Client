from fastapi import FastAPI
from database import SessionLocal
from models import album

app = FastAPI()

@app.post("/add_album")
def add_album(
    Title: str,
    ArtistId: int
):
    db = SessionLocal()

    new_record = album(
        Title = Title,
        ArtistId = ArtistId
    )

    db.add(new_record)
    db.commit()
    db.close()

    return {"message":"Record Inserted Successfully"}

@app.get("/albums")
def get_albums():
    db = SessionLocal()
    records = db.query(album).all()
    db.close()
    return records
