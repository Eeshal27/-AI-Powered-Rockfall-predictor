from sqlalchemy.orm import Session
from . import models, schemas

# Function to CREATE a new sensor reading in the database
def create_sensor_reading(db: Session, sensor_data: schemas.PredictionInput, risk: int):
    db_reading = models.SensorReading(
        vibration_level=sensor_data.vibration_level,
        rainfall_mm=sensor_data.rainfall_mm,
        predicted_risk=risk
    )
    db.add(db_reading)
    db.commit()
    db.refresh(db_reading)
    return db_reading

# Function to READ recent sensor readings from the database
def get_recent_readings(db: Session, limit: int = 10):
    return db.query(models.SensorReading).order_by(models.SensorReading.timestamp.desc()).limit(limit).all()