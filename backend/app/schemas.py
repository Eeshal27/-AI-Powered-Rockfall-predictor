from pydantic import BaseModel, EmailStr
from typing import Optional, List, Dict
import datetime
from enum import Enum

# --- Enums ---
class RiskLevel(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

class AlertChannel(str, Enum):
    SMS = "sms"
    WHATSAPP = "whatsapp"
    EMAIL = "email"
    SIREN = "siren"

# --- Schemas for Sensor Readings & Predictions ---

class PredictionInput(BaseModel):
    vibration_level: float
    rainfall_mm: float
    mine_id: Optional[str] = None
    sector: Optional[str] = None
    slope_angle: Optional[float] = None
    crack_width: Optional[float] = None
    groundwater_level: Optional[float] = None
    temperature: Optional[float] = None
    humidity: Optional[float] = None

class PredictionResult(BaseModel):
    risk_level: RiskLevel
    risk_percentage: float
    confidence: float
    factors: Dict[str, float]  # AI Explainability
    precautionary_measures: List[str]
    should_evacuate: bool
    alert_channels: List[AlertChannel]

class SensorReading(BaseModel):
    id: int
    timestamp: datetime.datetime
    vibration_level: float
    rainfall_mm: float

# --- Schemas for Alert Configurations ---

class AlertConfigCreate(BaseModel):
    email: EmailStr

class AlertConfig(BaseModel):
    id: int
    email: EmailStr
    is_active: bool

    class Config:
        from_attributes = True

# --- Mine Location Schemas ---

class MineLocation(BaseModel):
    id: str
    name: str
    district: str
    latitude: float
    longitude: float
    total_sectors: int
    active_workers: int
    safety_score: float

class HeatmapData(BaseModel):
    mine_id: str
    sector: str
    risk_zones: List[Dict]  # [{"lat": float, "lng": float, "risk": float}]

# --- Voice Assistant Schemas ---

class VoiceQuery(BaseModel):
    query: str
    language: Optional[str] = "en"  # en, hi, or local
    mine_id: Optional[str] = None
    sector: Optional[str] = None

class VoiceResponse(BaseModel):
    text: str
    audio_url: Optional[str] = None
    risk_data: Optional[Dict] = None

# --- Alert Schemas ---

class AlertRequest(BaseModel):
    mine_id: str
    sector: str
    risk_level: RiskLevel
    message: str
    channels: List[AlertChannel]
    worker_phones: List[str]

class AlertResponse(BaseModel):
    success: bool
    alerts_sent: int
    channels_used: List[str]
    timestamp: datetime.datetime

# --- Analytics Schemas ---

class MineAnalytics(BaseModel):
    mine_id: str
    mine_name: str
    safety_score: float
    total_incidents: int
    incidents_this_week: int
    average_risk: float
    badge: str  # "Safe Star ⭐", "Caution ⚠", "Critical ❌"

class TrendData(BaseModel):
    date: str
    rainfall: float
    incidents: int
    average_risk: float

# --- Incident Reporting Schemas ---

class IncidentReport(BaseModel):
    mine_id: str
    sector: str
    description: str
    severity: RiskLevel
    reporter_name: str
    reporter_phone: str
    photo_url: Optional[str] = None

class IncidentResponse(BaseModel):
    id: int
    mine_id: str
    sector: str
    description: str
    severity: RiskLevel
    timestamp: datetime.datetime
    status: str  # "reported", "investigating", "resolved"

    class Config:
        from_attributes = True