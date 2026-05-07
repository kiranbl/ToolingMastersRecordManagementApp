from sqlalchemy import Column, String, BigInteger, Integer, DateTime, Enum, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.config.database_connection import Base



class Tool(Base):
    __tablename__ = "tool"

    id = Column(Integer, primary_key=True, index=True)
    tool_id = Column(String(50), unique=True, nullable=False)
    tool_type = Column(Enum(
        'injection_mould', 'cnc_tooling', 'die_casting', 'die_press'
    ))
    life_status = Column(Enum('active', 'inactive'))
    asset_owner = Column(Enum('client', 'inhouse', 'third_party'))
    acquired_date = Column(DateTime, server_default=func.now())
    model_id = Column(Integer, ForeignKey("model.id"), nullable=False)
    lifecycle_limit = Column(BigInteger)
    lifecycle_initial_value = Column(BigInteger)
    control_unit = Column(String(50))

    model = relationship("Model", back_populates="tools")
    productions = relationship("ToolProduction", back_populates="tool", cascade="all, delete-orphan")
    performances = relationship("ToolPerformance", back_populates="tool", cascade="all, delete-orphan")