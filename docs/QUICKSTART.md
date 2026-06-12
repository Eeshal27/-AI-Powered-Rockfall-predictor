# ⚡ Quick Start Guide - Rockfall Sentinel

Get your full stack application running in 5 minutes!

## 🎯 What You'll Get

- ✅ Backend API running on `http://localhost:8000`
- ✅ PostgreSQL database
- ✅ AI prediction with ML model
- ✅ SMS/WhatsApp alert system (simulation mode)
- ✅ Voice assistant (English/Hindi)
- ✅ Mine locations & heatmaps
- ✅ Analytics & leaderboard
- ✅ API documentation at `/docs`

---

## 🚀 Option 1: Docker (Recommended - 2 Minutes)

### Prerequisites
- Docker Desktop installed and running

### Steps

```bash
# 1. Clone the repository
git clone <your-repo-url>
cd rockfall_sentinel_sih

# 2. Start everything with one command
docker-compose up -d

# 3. Wait 10 seconds for services to start
# Then open your browser
```

**That's it!** 🎉

- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs
- Database: localhost:5432

### Test It

```bash
# Check health
curl http://localhost:8000/health

# Or run full test suite
python test_api.py
```

### Stop Services

```bash
docker-compose down
```

---

## 🐍 Option 2: Python (5 Minutes)

### Prerequisites
- Python 3.9+
- PostgreSQL 14+

### Steps

```bash
# 1. Navigate to backend
cd backend

# 2. Create virtual environment
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Set up environment
# Copy .env.example to .env and edit if needed
cp ../.env.example ../.env

# 5. Start the server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**Backend is now running!** 🎉

Open http://localhost:8000/docs to see the API documentation.

---

## 🧪 Test Your Setup

### 1. Health Check

```bash
curl http://localhost:8000/health
```

Expected response:
```json
{
  "status": "healthy",
  "service": "Rockfall Sentinel API"
}
```

### 2. Get Mine Locations

```bash
curl http://localhost:8000/mines/locations
```

Should return 5 Chhattisgarh mines.

### 3. Get Risk Prediction

```bash
curl -X POST http://localhost:8000/predict/ \
  -H "Content-Type: application/json" \
  -d '{
    "vibration_level": 75,
    "rainfall_mm": 35
  }'
```

Should return risk prediction with confidence scores.

### 4. Run Full Test Suite

```bash
python test_api.py
```

This tests all endpoints and displays results.

---

## 🎨 Connect Your Frontend

### 1. Configure API URL

```bash
cd frontend

# Create .env file
cp .env.example .env

# Edit .env
# VITE_API_URL=http://localhost:8000
```

### 2. Install Dependencies

```bash
npm install
```

### 3. Start Frontend

```bash
npm run dev
```

Frontend will be available at http://localhost:5173

### 4. Use API Service

```javascript
import apiService from './services/api';

// Get prediction
const result = await apiService.getPrediction({
  vibration_level: 75,
  rainfall_mm: 35
});

console.log('Risk:', result.risk_percentage + '%');
```

See `frontend/src/examples/DashboardIntegration.jsx` for complete example.

---

## 📡 Key API Endpoints

### Prediction & Alerts
- `POST /predict/` - Get AI risk prediction
- `POST /predict/alert` - Send SMS/WhatsApp alerts
- `GET /predict/history` - Get prediction history

### Voice Assistant
- `POST /voice/query` - Ask questions (English/Hindi)
- `GET /voice/greeting` - Get audio greeting

### Mine Data
- `GET /mines/locations` - All Chhattisgarh mines
- `GET /mines/heatmap/{mine_id}` - Risk zone heatmap
- `GET /mines/sensor-data/{mine_id}` - Live sensor data

### Analytics
- `GET /analytics/mines` - Mine safety scores
- `GET /analytics/leaderboard` - Safety rankings
- `GET /analytics/trends` - Historical data

**Full API docs:** http://localhost:8000/docs

---

## 🔧 Configuration

### SMS/WhatsApp Alerts (Optional)

To enable real SMS/WhatsApp alerts:

1. Sign up at https://www.twilio.com/
2. Get your credentials
3. Add to `.env`:

```env
TWILIO_ACCOUNT_SID=your_account_sid
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_PHONE_NUMBER=+1234567890
```

**Without Twilio:** System works in simulation mode (alerts logged to console).

### Database (Docker handles this automatically)

If running without Docker, ensure PostgreSQL is running:

```bash
# Create database
createdb rockfalldb

# Update .env
DATABASE_URL=postgresql://user:password@localhost:5432/rockfalldb
```

---

## 🐛 Troubleshooting

### Backend won't start

**Error:** `ModuleNotFoundError`
```bash
# Solution: Install dependencies
pip install -r requirements.txt
```

**Error:** `Database connection failed`
```bash
# Solution: Check PostgreSQL is running
docker-compose ps  # If using Docker
# Or start PostgreSQL manually
```

**Error:** `Port 8000 already in use`
```bash
# Solution: Use different port
uvicorn app.main:app --port 8001
```

### Frontend can't connect

**Error:** `Failed to fetch`
```bash
# Solution: Check VITE_API_URL in .env
# Make sure backend is running
curl http://localhost:8000/health
```

### Docker issues

**Error:** `Cannot connect to Docker daemon`
```bash
# Solution: Start Docker Desktop
```

**Error:** `Port already allocated`
```bash
# Solution: Stop conflicting services
docker-compose down
# Or change ports in docker-compose.yml
```

---

## 📚 Next Steps

1. ✅ **Test all endpoints** - Run `python test_api.py`
2. 📖 **Read integration guide** - See `INTEGRATION.md`
3. 🚀 **Deploy to production** - See `DEPLOYMENT.md`
4. ✅ **Complete checklist** - See `CHECKLIST.md`
5. 🎯 **Prepare demo** - Practice your presentation

---

## 🎓 Learning Resources

### API Documentation
- Interactive docs: http://localhost:8000/docs
- ReDoc format: http://localhost:8000/redoc

### Code Examples
- Frontend integration: `frontend/src/examples/DashboardIntegration.jsx`
- API service: `frontend/src/services/api.js`
- Test script: `test_api.py`

### Guides
- `README.md` - Full project documentation
- `INTEGRATION.md` - Frontend-backend integration
- `DEPLOYMENT.md` - Production deployment
- `CHECKLIST.md` - Pre-demo checklist

---

## 💡 Pro Tips

### 1. Use API Docs for Testing

Visit http://localhost:8000/docs and use the "Try it out" feature to test endpoints interactively.

### 2. Monitor Logs

```bash
# Docker
docker-compose logs -f backend

# Python
# Logs appear in terminal where uvicorn is running
```

### 3. Auto-reload on Code Changes

Both backend (uvicorn) and frontend (Vite) auto-reload when you save files.

### 4. Database GUI

Use a tool like pgAdmin or DBeaver to view database:
- Host: localhost
- Port: 5432
- Database: rockfalldb
- User: user
- Password: password

---

## 🎉 You're All Set!

Your Rockfall Sentinel platform is now running locally. 

**Test it:**
```bash
python test_api.py
```

**Explore it:**
- API Docs: http://localhost:8000/docs
- Try predictions, voice assistant, analytics

**Build on it:**
- Connect your frontend
- Customize features
- Deploy to production

---

## 📞 Need Help?

1. Check logs: `docker-compose logs -f`
2. Review error messages
3. Consult documentation files
4. Test with `curl` or Postman
5. Ask your team

**Good luck with your hackathon! 🚀**

---

## 🏆 Quick Commands Reference

```bash
# Start everything
docker-compose up -d

# Stop everything
docker-compose down

# View logs
docker-compose logs -f backend

# Restart backend
docker-compose restart backend

# Test API
python test_api.py

# Start backend (without Docker)
cd backend && uvicorn app.main:app --reload

# Start frontend
cd frontend && npm run dev
```

**Predict • Prevent • Protect** 🏔️
