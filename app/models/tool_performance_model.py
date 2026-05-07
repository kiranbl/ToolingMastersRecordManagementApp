from sqlalchemy import Column, Integer, Date,DateTime, Enum, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.config.database_connection import Base

class ToolPerformance(Base):
    __tablename__ = "tool_performance"

    id = Column(Integer, primary_key=True)
    tool_id = Column(Integer, ForeignKey("tool.id"), nullable=False)
    start_date = Column(Date)
    end_date = Column(Date)
    performance = Column(Integer)
    cumulative = Column(Integer)
    uom = Column(Enum('shots', 'microns'))
    created_at = Column(DateTime, server_default=func.now())
    
    tool = relationship("Tool", back_populates="performances")



    