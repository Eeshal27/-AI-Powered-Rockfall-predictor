from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from ... import schemas, crud
from .. import deps
from ...ml_utils import ml_model
from ...alert_service import alert_service

router = APIRouter()

@router.post("/", response_model=schemas.PredictionResult)
def predict_risk(
    *,
    db: Session = Depends(deps.get_db),
    sensor_data: schemas.PredictionInput
):
    """
    AI-powered rockfall risk prediction with explainability
    """
    # Use ML model for prediction
    risk_level, risk_percentage, confidence, factors = ml_model.predict(
        vibration=sensor_data.vibration_level,
        rainfall=sensor_data.rainfall_mm,
        slope_angle=sensor_data.slope_angle,
        crack_width=sensor_data.crack_width,
        groundwater_level=sensor_data.groundwater_level,
        temperature=sensor_data.temperature,
        humidity=sensor_data.humidity
    )
    
    # Determine if evacuation is needed
    should_evacuate = risk_level in [schemas.RiskLevel.CRITICAL, schemas.RiskLevel.HIGH]
    
    # Get precautionary measures
    precautionary_measures = alert_service.get_precautionary_measures(
        risk_level, 
        should_evacuate
    )
    
    # Determine alert channels based on risk level
    if risk_level == schemas.RiskLevel.CRITICAL:
        alert_channels = [
            schemas.AlertChannel.SIREN,
            schemas.AlertChannel.SMS,
            schemas.AlertChannel.WHATSAPP,
            schemas.AlertChannel.EMAIL
        ]
    elif risk_level == schemas.RiskLevel.HIGH:
        alert_channels = [
            schemas.AlertChannel.SIREN,
            schemas.AlertChannel.SMS,
            schemas.AlertChannel.WHATSAPP
        ]
    elif risk_level == schemas.RiskLevel.MEDIUM:
        alert_channels = [schemas.AlertChannel.SMS]
    else:
        alert_channels = []
    
    # Save the reading to database
    risk_value = 1 if risk_level in [schemas.RiskLevel.HIGH, schemas.RiskLevel.CRITICAL] else 0
    crud.create_sensor_reading(db=db, sensor_data=sensor_data, risk=risk_value)
    
    return schemas.PredictionResult(
        risk_level=risk_level,
        risk_percentage=risk_percentage,
        confidence=confidence,
        factors=factors,
        precautionary_measures=precautionary_measures,
        should_evacuate=should_evacuate,
        alert_channels=alert_channels
    )


@router.get("/history", response_model=List[schemas.SensorReading])
def read_history(db: Session = Depends(deps.get_db)):
    """Get recent sensor readings and predictions"""
    readings = crud.get_recent_readings(db=db)
    return readings


@router.post("/alert", response_model=schemas.AlertResponse)
def send_alert(alert_request: schemas.AlertRequest):
    """
    Send multi-channel alerts to workers
    """
    import datetime
    
    # Send alerts through specified channels
    results = alert_service.send_alerts(
        message=alert_request.message,
        phone_numbers=alert_request.worker_phones,
        channels=alert_request.channels,
        risk_level=alert_request.risk_level
    )
    
    total_sent = results['sms_sent'] + results['whatsapp_sent'] + results['email_sent']
    channels_used = []
    
    if results['sms_sent'] > 0:
        channels_used.append('SMS')
    if results['whatsapp_sent'] > 0:
        channels_used.append('WhatsApp')
    if results['siren_triggered']:
        channels_used.append('Siren')
    
    return schemas.AlertResponse(
        success=total_sent > 0 or results['siren_triggered'],
        alerts_sent=total_sent,
        channels_used=channels_used,
        timestamp=datetime.datetime.utcnow()
    )