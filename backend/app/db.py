from sqlalchemy import create_engine, Column, String, Text
from sqlalchemy.orm import declarative_base, sessionmaker
import uuid

engine = create_engine("sqlite:///meetings.db", connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()

class Meeting(Base):
    __tablename__ = "meetings"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String, index=True)
    transcript = Column(Text)
    documentation = Column(Text)
    video_path = Column(String)
    pdf_path = Column(String)
    docx_path = Column(String)

Base.metadata.create_all(bind=engine)

