from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import engine, Base
from . import models
from .api.endpoints import predict, voice, mines, analytics

models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Rockfall Sentinel API",
    description="AI-Powered Rockfall Prediction & Worker Safety Platform for Chhattisgarh Mines",
    version="1.0.0"
)

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {
        "message": "Welcome to the Rockfall Sentinel API",
        "tagline": "Predict • Prevent • Protect",
        "features": [
            "AI Rockfall Prediction",
            "Real-time IoT Monitoring",
            "Worker Safety Alerts (SMS/WhatsApp)",
            "AR/VR Danger Zone Visualization",
            "AI Explainability",
            "Gamified Safety Score"
        ],
        "endpoints": {
            "prediction": "/predict",
            "alerts": "/predict/alert",
            "voice_assistant": "/voice/query",
            "mines": "/mines/locations",
            "analytics": "/analytics/mines",
            "docs": "/docs"
        }
    }

@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "Rockfall Sentinel API"}

# Register routers
app.include_router(predict.router, prefix="/predict", tags=["Prediction & Alerts"])
app.include_router(voice.router, prefix="/voice", tags=["Voice Assistant"])
app.include_router(mines.router, prefix="/mines", tags=["Mine Locations & Data"])
app.include_router(analytics.router, prefix="/analytics", tags=["Analytics & trends"])