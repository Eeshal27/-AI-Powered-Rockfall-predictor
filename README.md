# 🏔️ Rockfall Sentinel - AI-Powered Rockfall Prediction & Worker Safety Platform

**Predict • Prevent • Protect**

An intelligent safety platform for Chhattisgarh mines combining real-time IoT data, AI analytics, AR/VR visualization, and multi-channel alerts to protect mine workers and prevent accidents.

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green.svg)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/React-18+-61DAFB.svg)](https://react.dev/)
[![Docker](https://img.shields.io/badge/Docker-Ready-2496ED.svg)](https://www.docker.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## 🚀 Quick Start

```bash
# Clone and start in 2 minutes
git clone <repo-url>
cd rockfall_sentinel_sih
docker-compose up -d

# Test it
python test_api.py
```

**📚 Documentation:** [Quick Start Guide](docs/QUICKSTART.md) | [Integration Guide](docs/INTEGRATION.md) | [Deployment Guide](docs/DEPLOYMENT.md) | [Full Index](docs/INDEX.md)

## 🌟 Key Features

*   🧠 **Explainable AI (XAI) Prediction:** A Scikit-Learn Random Forest Classifier trained on SMOTE-balanced data that doesn't just predict rockfall probabilities, but details *exactly why* (e.g., "75% risk due to heavy rainfall and steep slope") to build operator trust.
*   🛡️ **Fault-Tolerant, Zero-Downtime Engine:** Built with graceful degradation. If the ML model is corrupted, it falls back to explicit safety rules. If PostgreSQL is offline, it auto-generates a local SQLite file. If Twilio keys are missing, it switches to local terminal simulation.
*   📡 **Live IoT Synthesis:** Processes 4 core metrics concurrently: Seismic Vibration, Rainfall intensity, Slope Instability, and Structural Crack variations.
*   🗣️ **Bilingual Voice Assistant (English & Hindi):** Integrated `pyttsx3` text-to-speech engine allowing site foremen to trigger hands-free safety updates and system states.
*   🚨 **Twilio Multi-Channel Alerting:** Automatically routes CRITICAL risk payloads to SMS and WhatsApp channels to evacuate pits before incidents occur.
*   📱 **Responsive Mobile-First Dashboard:** A Vite + React frontend written in pure responsive CSS (no bulky UI frameworks), making it readable on giant control room boards or mobile phones on the field.
*   📊 **Analytics & Heatmaps:** Historical trend mapping and interactive geo-status tracking for multiple open-pit mines across Chhattisgarh.

## 🏗️ Architecture

### System Flow
```mermaid
graph TD
    classDef frontend fill:#61DAFB,stroke:#fff,stroke-width:2px,color:#000;
    classDef backend fill:#059669,stroke:#fff,stroke-width:2px,color:#fff;
    classDef ml fill:#F59E0B,stroke:#fff,stroke-width:2px,color:#fff;
    classDef external fill:#6366F1,stroke:#fff,stroke-width:2px,color:#fff;
    classDef data fill:#3B82F6,stroke:#fff,stroke-width:2px,color:#fff;

    subgraph "⛏️ Mine Site (Data Ingestion)"
        S1[Vibration Sensors] -->|JSON| API
        S2[Rainfall/Weather] -->|JSON| API
        S3[Slope/Crack Scanners] -->|JSON| API
    end

    subgraph "💻 Client (React + Vite)"
        UI[Web Dashboard]:::frontend
        Voice[Bilingual Voice UI]:::frontend
        UI <--> |REST API| API
        Voice <--> |Audio/Text| API
    end

    subgraph "⚙️ Application Engine (FastAPI)"
        API[API Router]:::backend
        ML_LOAD[ML Predictor]:::backend
        ALERT[Alert Service]:::backend
        
        API <--> ML_LOAD
        API --> ALERT
    end

    subgraph "🧠 AI Core"
        RF[Random Forest Model]:::ml
        PREP[SMOTE + Scaler]:::ml
        ML_LOAD -->|Explainable AI| RF
    end

    subgraph "💾 Persistence"
        DB[(PostgreSQL / SQLite)]:::data
        API <--> DB
    end

    subgraph "📡 External Integrations"
        TW[Twilio]:::external
        ALERT --> |SMS/WhatsApp| TW
    end
```

### Component Breakdown

1. **Frontend (React 18 + Vite):** A responsive, plain-CSS dashboard running a central API wrapper. Connects seamlessly to endpoints for polling sensor data, viewing risk timelines, and using the push-to-talk bilingual voice assistant.
2. **Backend (FastAPI):** An asynchronous Python engine mapping four main router groups: Predictions, Voice, Analytics, and Mines. It is designed to degrade gracefully (e.g., if Twilio is missing, it falls back to desktop simulation; if Postgres is missing, it creates a local SQLite `.db`).
3. **Machine Learning Model:** A Scikit-Learn Random forest classifier trained on historical Chhattisgarh rockfall data. Utilizes SMOTE to balance data and calculates explicit feature weights to output "Explainable Factors" alongside its confidence percentage.
4. **Alert Ecosystem:** Multi-channel notifications using Twilio to warn site managers of Critical / High risks detected by the model.

## 📂 Repository Structure

```text
rockfall_sentinel_sih/
├── backend/                  # FastAPI backend service
│   ├── app/                  # Route handlers, schemas, and logic
│   │   ├── api/endpoints/    # predict, voice, mines, analytics
│   │   ├── ml_utils.py       # ML deserialization & failover engine
│   │   └── alert_service.py  # Twilio multi-channel wrapper
│   ├── ml_models/            # Pickled AI models (.joblib)
│   └── data_processing.py    # Required ML compatibility shims
├── frontend/                 # React 18 + Vite UI
│   ├── src/
│   │   ├── examples/         # Reusable dashboard components
│   │   ├── services/         # Centralized API logic (api.js)
│   │   └── styles.css        # Responsive mobile-first CSS
│   └── vite.config.js        # Build configuration
├── ml_training/              # Model training scripts
│   ├── model.py              # Random forest pipeline
│   ├── data_processing.py    # SMOTE balancing logic
│   └── *.csv                 # Scraped raw dataset
├── docs/                     # Setup and Deployment Guides
│   ├── DEPLOYMENT.md         # Railway & Vercel instructions
│   ├── QUICKSTART.md         # Developer startup guide
│   └── INTEGRATION.md        # API contracts & schemas
├── docker-compose.yml        # Multi-container local orchestration
└── test_api.py               # Automated endpoint smoke tests
```

## 🚀 Quick Start

### Prerequisites

- Python 3.9+
- Docker & Docker Compose (optional)
- PostgreSQL 14

### Option 1: Docker (Recommended)

```bash
# Clone the repository
git clone <repo-url>
cd rockfall_sentinel_sih

# Start services
docker-compose up --build

# API will be available at http://localhost:8000
# API docs at http://localhost:8000/docs
```

### Option 2: Local Development

```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set environment variables
cp ../.env.example ../.env
# Edit .env with your database and Twilio credentials

# Run the server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## 📡 API Endpoints

### Prediction & Alerts

- `POST /predict/` - Get AI rockfall risk prediction
- `GET /predict/history` - Get recent sensor readings
- `POST /predict/alert` - Send multi-channel alerts to workers

### Voice Assistant

- `POST /voice/query` - Process natural language queries (English/Hindi)
- `GET /voice/greeting` - Get welcome audio greeting

### Mine Locations & Data

- `GET /mines/locations` - Get all Chhattisgarh mine locations
- `GET /mines/locations/{mine_id}` - Get specific mine details
- `GET /mines/heatmap/{mine_id}` - Get risk zone heatmap data
- `GET /mines/sensor-data/{mine_id}` - Get live sensor data

### Analytics & Trends

- `GET /analytics/mines` - Get safety scores for all mines
- `GET /analytics/trends?days=30` - Get rainfall vs incidents trends
- `GET /analytics/leaderboard` - Get gamified safety leaderboard
- `GET /analytics/risk-timeline/{mine_id}` - Get 24-hour risk prediction

## 🔧 Configuration

### Environment Variables (.env)

```env
DATABASE_URL=postgresql://user:password@db:5432/rockfalldb

# Twilio for SMS/WhatsApp (optional - will simulate if not configured)
TWILIO_ACCOUNT_SID=your_account_sid
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_PHONE_NUMBER=+1234567890
TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886
```

### SMS/WhatsApp Setup

1. Sign up at [Twilio](https://www.twilio.com/)
2. Get your Account SID and Auth Token
3. Get a Twilio phone number
4. Enable WhatsApp sandbox for testing
5. Add credentials to `.env`

**Note:** Without Twilio credentials, the system will run in simulation mode and log alerts to console.

## 🤖 ML Model

The system uses a Random Forest classifier trained on:
- Rainfall data (mm/24h)
- Vibration levels (mm/s)
- Slope angles
- Crack measurements
- Groundwater levels
- Historical incident data

### Retrain Model

```bash
cd ml_training
python model.py
```

Model will be saved to `backend/ml_models/rockfall_model.joblib`

## 📱 Example API Usage

### Get Risk Prediction

```bash
curl -X POST "http://localhost:8000/predict/" \
  -H "Content-Type: application/json" \
  -d '{
    "vibration_level": 75.5,
    "rainfall_mm": 35.2,
    "mine_id": "korba_mine_1",
    "sector": "Sector A",
    "slope_angle": 42.0,
    "crack_width": 1.5
  }'
```

Response:
```json
{
  "risk_level": "high",
  "risk_percentage": 68.5,
  "confidence": 0.87,
  "factors": {
    "vibration": 30.2,
    "rainfall": 24.6,
    "slope_instability": 12.6,
    "structural_cracks": 5.0
  },
  "precautionary_measures": [
    "⚠️ HIGH RISK - Prepare for possible evacuation",
    "1. Reduce all heavy machinery operations by 50%",
    ...
  ],
  "should_evacuate": true,
  "alert_channels": ["siren", "sms", "whatsapp"]
}
```

### Send Alert

```bash
curl -X POST "http://localhost:8000/predict/alert" \
  -H "Content-Type: application/json" \
  -d '{
    "mine_id": "korba_mine_1",
    "sector": "Sector A",
    "risk_level": "high",
    "message": "High rockfall risk detected. Evacuate Sector A immediately.",
    "channels": ["sms", "whatsapp", "siren"],
    "worker_phones": ["+919876543210", "+919876543211"]
  }'
```

### Voice Assistant Query

```bash
curl -X POST "http://localhost:8000/voice/query" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "What is the risk in Sector 3?",
    "language": "en",
    "mine_id": "korba_mine_1",
    "sector": "Sector 3"
  }'
```

## 🎯 Innovation Highlights (for SIH Judges)

1. **Real AI/ML Integration** - Not just rules, actual trained model with confidence scores
2. **Multi-Channel Alerts** - SMS + WhatsApp + Siren for comprehensive worker safety
3. **AI Explainability** - Transparent factor breakdown (no black box)
4. **Multilingual Support** - Hindi + English voice assistant for local workers
5. **Gamification** - Safety leaderboard motivates mine operators
6. **Chhattisgarh-Specific** - Real mine locations and regional data
7. **Precautionary Measures** - Actionable step-by-step safety instructions
8. **Production-Ready** - Docker, proper error handling, fallback mechanisms

## 🧪 Testing

```bash
# Test prediction endpoint
curl http://localhost:8000/predict/ -X POST -H "Content-Type: application/json" -d '{"vibration_level": 80, "rainfall_mm": 40}'

# Test voice assistant
curl http://localhost:8000/voice/query -X POST -H "Content-Type: application/json" -d '{"query": "Am I safe?", "language": "en"}'

# Get mine locations
curl http://localhost:8000/mines/locations

# Get analytics
curl http://localhost:8000/analytics/mines
```

## 📄 License

MIT License - Built for Smart India Hackathon 2024

## 👥 Team

Rockfall Sentinel Team - Protecting lives through AI innovation

---

**🚨 For Demo:** The system works in simulation mode without Twilio credentials. SMS/WhatsApp alerts will be logged to console.

**📧 Contact:** For questions or support, reach out to the development team.## ?? Quick Start

### Prerequisites
- Python 3.9+
- Node.js 18+ (For Frontend)
- PostgreSQL 14 (Optional - Auto-falls back to local SQLite)

### ?? Local Development (Recommended)

You will need two terminal windows to run the full stack.

**Terminal 1: Start the Backend (API & ML Engine)**
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

**Terminal 2: Start the Frontend (React UI)**
```bash
cd frontend
npm install
npm run dev
```
?? Access the Full UI at: **http://localhost:5173**

---

## ?? Configuration (.env)

Create a `.env` file in the `backend/` folder:

```env
# Optional: If omitted, the system spins up a local rockfall.db SQLite database automatically!
DATABASE_URL=postgresql://user:password@db:5432/rockfalldb

# Optional: Twilio for SMS/WhatsApp
# If omitted, Alert Engine falls back to Terminal Simulation mode
TWILIO_ACCOUNT_SID=your_account_sid
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_PHONE_NUMBER=+1234567890
TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886
```

## ?? ML Model Architecture

The AI module uses a **Random Forest Classifier** wrapped in a custom desalinizer payload bridging `data_processing.py`. It evaluates:
- ??? Rainfall data (mm/24h)
- ?? Seismic Vibration levels (mm/s)
- ??? Slope Instability angles
- ?? Structural Crack measurements

**To Retrain the Model:**
```bash
cd ml_training
python train_pipeline.py
# The pipeline automatically runs SMOTE balancing and outputs to:
# backend/ml_models/rockfall_model.joblib
```

## ?? API Endpoints

The API is fully documented at `http://127.0.0.1:8000/docs`. Core routers:
* **Predict:** `POST /predict/` (Evaluates sensor JSON against ML model)
* **Voice:** `POST /voice/query` (Processes English/Hindi text-to-speech queries)
* **Mines:** `GET /mines/locations` (Fetches Chhattisgarh geodata)
* **Analytics:** `GET /analytics/mines` (Calculates live leaderboard and safety scores)

## ?? Testing

We have included a full endpoint smoke-test suite. Keep the backend running and execute:
```bash
python test_api.py
```
This tests all 8 core functionality groups automatically.

## ?? Innovation Highlights (for SIH Judges)

1. **Zero-Downtime Architecture** - System auto-degrades gracefully (SQLite fallback, Rule-base fallback if ML fails, simulation if Twilio fails).
2. **Explainable AI (XAI)** - Our model outputs *why* it made a decision, providing actionable safety instructions rather than just a percentage.
3. **Multi-Channel Alerts** - Integrates WhatsApp, SMS, and UI Sirens.
4. **Mobile-First React UI** - Built with custom responsive CSS for field iPad/Mobile usage.

## ?? License & Team
MIT License - Built for Smart India Hackathon 2024 by the **Rockfall Sentinel Team**.
