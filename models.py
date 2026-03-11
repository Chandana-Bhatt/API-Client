from sqlalchemy import Column, Integer, String, NVARCHAR
from database import Base

class album(Base):
    __tablename__ = "Album"

    AlbumId = Column(Integer, primary_key=True, index = True)
    Title = Column(NVARCHAR)
    ArtistId = Column(Integer, primary_key=True)