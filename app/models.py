from sqlalchemy import Column, Integer, String, Float, DateTime, Enum, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base
import enum

class StatusEnum(str, enum.Enum):
    in_progress = "в обработке"
    completed = "выполнен"
    canceled = "отменен"

class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    client = Column(String, index=True)
    items = Column(String)
    amount = Column(Float)
    status = Column(Enum(StatusEnum), default=StatusEnum.in_progress)
    created_at = Column(DateTime, default=datetime.utcnow)
