from sqlalchemy import Column, String, Integer
from app.config.database_connection import Base
from sqlalchemy.orm import relationship

class Make(Base):
    __tablename__ = "make"

    id = Column(Integer, primary_key=True, index=True)
    make_name = Column(String(100), unique=True, nullable=False)

    models = relationship("Model", back_populates="make")