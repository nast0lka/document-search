from app.database import Base

from sqlalchemy import JSON, Column, Date, Integer, String


class Document(Base):
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)
    rubrics = Column(JSON, nullable=False)
    text = Column(String, nullable=False)
    created_date = Column(Date, nullable=False)
    