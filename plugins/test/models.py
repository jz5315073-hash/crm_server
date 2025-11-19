from sqlalchemy import Column, Integer, String
from app.core.db import Base

class Report(Base):
    __tablename__ = "reports"
    id = Column(Integer, primary_key=True)
    title = Column(String(100))
