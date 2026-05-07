from sqlalchemy import Column, String, Integer, ForeignKey
from sqlalchemy.orm import relationship
from app.config.database_connection import Base



class ToolProduction(Base):
    __tablename__ = "tool_production"

    id = Column(Integer, primary_key=True)
    tool_id = Column(Integer, ForeignKey("tool.id"), nullable=False)
    tool_part_code = Column(String(100))
    cavities = Column(Integer)
    cavity_start = Column(Integer)
    cavity_end = Column(Integer)
    weight_all_parts = Column(Integer)
    weight_runner = Column(Integer)
    weight_shot = Column(Integer)

    tool = relationship("Tool", back_populates="productions")
