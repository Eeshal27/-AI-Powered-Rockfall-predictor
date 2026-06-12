# 📚 Documentation Index - Rockfall Sentinel

Quick navigation to all project documentation.

---

## 🚀 Getting Started

| Document | Description | When to Use |
|----------|-------------|-------------|
| **[QUICKSTART.md](QUICKSTART.md)** | Get running in 5 minutes | First time setup |
| **[README.md](README.md)** | Complete project overview | Understanding the project |
| **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** | Executive summary for judges | SIH presentation prep |

---

## 🔧 Development

| Document | Description | When to Use |
|----------|-------------|-------------|
| **[INTEGRATION.md](INTEGRATION.md)** | Frontend-backend integration guide | Connecting frontend to API |
| **[backend/app/](backend/app/)** | Backend source code | Understanding API structure |
| **[frontend/src/](frontend/src/)** | Frontend source code | Building UI components |
| **[test_api.py](test_api.py)** | API testing script | Testing all endpoints |

---

## 🚀 Deployment

| Document | Description | When to Use |
|----------|-------------|-------------|
| **[DEPLOYMENT.md](DEPLOYMENT.md)** | Complete deployment guide | Deploying to production |
| **[docker-compose.yml](docker-compose.yml)** | Docker configuration | Local/server deployment |
| **[backend/Dockerfile](backend/Dockerfile)** | Backend container config | Containerization |
| **[backend/railway.json](backend/railway.json)** | Railway deployment config | Railway deployment |
| **[frontend/vercel.json](frontend/vercel.json)** | Vercel deployment config | Vercel deployment |

---

## ✅ Testing & Quality

| Document | Description | When to Use |
|----------|-------------|-------------|
| **[CHECKLIST.md](CHECKLIST.md)** | Pre-demo & deployment checklist | Before SIH demo |
| **[test_api.py](test_api.py)** | Automated API tests | Testing backend |
| **[backend/requirements.txt](backend/requirements.txt)** | Python dependencies | Setting up environment |

---

## 📖 API Documentation

| Resource | Description | URL (Local) |
|----------|-------------|-------------|
| **Swagger UI** | Interactive API docs | http://localhost:8000/docs |
| **ReDoc** | Alternative API docs | http://localhost:8000/redoc |
| **Health Check** | API status | http://localhost:8000/health |
| **Root Endpoint** | Feature list | http://localhost:8000/ |

---

## 🎓 Learning Resources

### Code Examples

| File | Description |
|------|-------------|
| **[frontend/src/services/api.js](frontend/src/services/api.js)** | API service wrapper |
| **[frontend/src/examples/DashboardIntegration.jsx](frontend/src/examples/DashboardIntegration.jsx)** | Complete dashboard example |
| **[backend/app/api/endpoints/predict.py](backend/app/api/endpoints/predict.py)** | Prediction endpoint |
| **[backend/app/api/endpoints/voice.py](backend/app/api/endpoints/voice.py)** | Voice assistant endpoint |
| **[backend/app/ml_utils.py](backend/app/ml_utils.py)** | ML model integration |
| **[backend/app/alert_service.py](backend/app/alert_service.py)** | SMS/WhatsApp alerts |

### Configuration Files

| File | Purpose |
|------|---------|
| **[.env.example](.env.example)** | Environment variables template |
| **[backend/requirements.txt](backend/requirements.txt)** | Python dependencies |
| **[docker-compose.yml](docker-compose.yml)** | Docker services |
| **[.gitignore](.gitignore)** | Git ignore rules |

---

## 🎯 Quick Commands

### Start Everything
```bash
# Docker (recommended)
docker-compose up -d

# Or use convenience scripts
./start.sh        # Mac/Linux
start.bat         # Windows
```

### Test API
```bash
python test_api.py
```

### View Logs
```bash
docker-compose logs -f backend
```

### Stop Services
```bash
docker-compose down
```

---

## 📊 Project Structure

```
rockfall_sentinel_sih/
├── 📄 README.md                    # Main documentation
├── 📄 QUICKSTART.md                # Quick setup guide
├── 📄 INTEGRATION.md               # Frontend integration
├── 📄 DEPLOYMENT.md                # Deployment guide
├── 📄 CHECKLIST.md                 # Pre-demo checklist
├── 📄 PROJECT_SUMMARY.md           # Executive summary
├── 📄 INDEX.md                     # This file
│
├── 🐳 docker-compose.yml           # Docker orchestration
├── 🔧 .env.example                 # Environment template
├── 🧪 test_api.py                  # API test script
├── 🚀 start.sh / start.bat         # Startup scripts
│
├── 📁 backend/                     # Backend API
│   ├── 🐳 Dockerfile
│   ├── 📦 requirements.txt
│   ├── 🚂 railway.json
│   ├── 📝 Procfile
│   ├── 📁 app/
│   │   ├── main.py                 # FastAPI app
│   │   ├── models.py               # Database models
│   │   ├── schemas.py              # Pydantic schemas
│   │   ├── database.py             # DB connection
│   │   ├── crud.py                 # Database operations
│   │   ├── ml_utils.py             # ML model loader
│   │   ├── alert_service.py        # Alert system
│   │   └── 📁 api/
│   │       └── 📁 endpoints/
│   │           ├── predict.py      # Prediction API
│   │           ├── voice.py        # Voice assistant
│   │           ├── mines.py        # Mine data
│   │           └── analytics.py    # Analytics
│   └── 📁 ml_models/
│       └── rockfall_model.joblib   # Trained model
│
├── 📁 frontend/                    # Frontend UI
│   ├── 📦 package.json
│   ├── 🔧 .env.example
│   ├── 🚀 vercel.json
│   └── 📁 src/
│       ├── 📁 services/
│       │   └── api.js              # API service
│       └── 📁 examples/
│           └── DashboardIntegration.jsx
│
└── 📁 ml_training/                 # ML training
    ├── model.py                    # Model training
    ├── data_processing.py          # Data preprocessing
    ├── config.py                   # Configuration
    └── chhattisgarh_rockfall_combined.csv
```

---

## 🎯 Workflows

### First Time Setup
1. Read **[QUICKSTART.md](QUICKSTART.md)**
2. Run `docker-compose up -d`
3. Test with `python test_api.py`
4. Read **[INTEGRATION.md](INTEGRATION.md)** for frontend

### Development
1. Start services: `docker-compose up -d`
2. Make code changes
3. Test: `python test_api.py`
4. Check logs: `docker-compose logs -f`

### Pre-Demo Preparation
1. Complete **[CHECKLIST.md](CHECKLIST.md)**
2. Review **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)**
3. Practice demo flow
4. Test all features

### Deployment
1. Read **[DEPLOYMENT.md](DEPLOYMENT.md)**
2. Choose platform (Railway/Vercel/Docker)
3. Set environment variables
4. Deploy and test

---

## 🔗 External Resources

### Services
- **Twilio** - https://www.twilio.com/ (SMS/WhatsApp)
- **Railway** - https://railway.app/ (Backend hosting)
- **Vercel** - https://vercel.com/ (Frontend hosting)
- **Render** - https://render.com/ (Alternative hosting)

### Documentation
- **FastAPI** - https://fastapi.tiangolo.com/
- **React** - https://react.dev/
- **Docker** - https://docs.docker.com/
- **PostgreSQL** - https://www.postgresql.org/docs/

---

## 📞 Support

### Common Issues
- **Can't start backend** → Check [QUICKSTART.md](QUICKSTART.md) troubleshooting
- **Frontend can't connect** → Check [INTEGRATION.md](INTEGRATION.md) CORS section
- **Deployment fails** → Check [DEPLOYMENT.md](DEPLOYMENT.md) troubleshooting
- **Tests failing** → Check logs and API docs

### Getting Help
1. Check relevant documentation
2. Review error messages in logs
3. Test with `curl` or Postman
4. Consult API docs: http://localhost:8000/docs
5. Ask your team

---

## 🎉 Quick Links

**Essential:**
- 🚀 [Quick Start](QUICKSTART.md)
- 📖 [Main README](README.md)
- 🔗 [Integration Guide](INTEGRATION.md)
- 🚢 [Deployment Guide](DEPLOYMENT.md)

**Testing:**
- ✅ [Checklist](CHECKLIST.md)
- 🧪 [Test Script](test_api.py)
- 📡 [API Docs](http://localhost:8000/docs)

**Presentation:**
- 📊 [Project Summary](PROJECT_SUMMARY.md)
- 🎯 [Feature List](README.md#features)
- 🏆 [Innovation Points](PROJECT_SUMMARY.md#key-innovations)

---

## 📝 Document Status

| Document | Status | Last Updated |
|----------|--------|--------------|
| README.md | ✅ Complete | 2025-10-03 |
| QUICKSTART.md | ✅ Complete | 2025-10-03 |
| INTEGRATION.md | ✅ Complete | 2025-10-03 |
| DEPLOYMENT.md | ✅ Complete | 2025-10-03 |
| CHECKLIST.md | ✅ Complete | 2025-10-03 |
| PROJECT_SUMMARY.md | ✅ Complete | 2025-10-03 |
| INDEX.md | ✅ Complete | 2025-10-03 |

---

**Predict • Prevent • Protect** 🏔️

*All documentation is up-to-date and ready for SIH 2024*
