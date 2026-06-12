from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean
from .database import Base  # 'Base' ko database.py se import karo
import datetime

class SensorReading(Base):
    __tablename__ = "sensor_readings"

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
    vibration_level = Column(Float, nullable=False)
    rainfall_mm = Column(Float, nullable=False)
    predicted_risk = Column(Integer)

class AlertConfig(Base):
    __tablename__ = "alert_configs"
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    is_active = Column(Boolean, default=True)