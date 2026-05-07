from sqlalchemy import Column, String, Integer, ForeignKey
from app.config.database_connection import Base
from sqlalchemy.orm import relationship

class Model(Base):
    __tablename__ = "model"

    id = Column(Integer, primary_key=True, index=True)
    model_name = Column(String(100), nullable=False)
    make_id = Column(Integer, ForeignKey("make.id"), nullable=False)
    
    make = relationship("Make", back_populates="models")
    tools = relationship("Tool", back_populates="model")