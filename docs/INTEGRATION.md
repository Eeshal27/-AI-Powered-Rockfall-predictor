# 🔗 Full Stack Integration Guide

This guide explains how to integrate the backend API with your frontend application.

## 📋 Overview

**Architecture:**
```
Frontend (React/Vite) ←→ Backend API (FastAPI) ←→ PostgreSQL Database
                                ↓
                          ML Model + Twilio SMS
```

---

## 🚀 Quick Start

### 1. Start Backend

```bash
# Option A: Using Docker (Recommended)
docker-compose up -d

# Option B: Using Python directly
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Backend will be available at: `http://localhost:8000`

### 2. Configure Frontend

```bash
cd frontend

# Create environment file
cp .env.example .env

# Edit .env
# VITE_API_URL=http://localhost:8000
```

### 3. Test Connection

```bash
# Test backend health
curl http://localhost:8000/health

# Or run the test script
python test_api.py
```

---

## 🔌 API Integration

### Setup API Service

The API service is already created at `frontend/src/services/api.js`. Import it in your components:

```javascript
import apiService from '../services/api';
```

### Example Usage

#### 1. Get Risk Prediction

```javascript
const getPrediction = async () => {
  try {
    const result = await apiService.getPrediction({
      vibration_level: 75.5,
      rainfall_mm: 35.2,
      mine_id: 'korba_mine_1',
      sector: 'Sector A',
      slope_angle: 42.0,
      crack_width: 1.5
    });
    
    console.log('Risk Level:', result.risk_level);
    console.log('Risk %:', result.risk_percentage);
    console.log('Confidence:', result.confidence);
    console.log('Factors:', result.factors);
    console.log('Measures:', result.precautionary_measures);
    
    // Handle high risk
    if (result.should_evacuate) {
      triggerEvacuationAlert(result);
    }
  } catch (error) {
    console.error('Prediction failed:', error);
  }
};
```

#### 2. Send SMS/WhatsApp Alerts

```javascript
const sendWorkerAlert = async () => {
  try {
    const response = await apiService.sendAlert({
      mine_id: 'korba_mine_1',
      sector: 'Sector A',
      risk_level: 'high',
      message: 'High rockfall risk detected. Evacuate immediately!',
      channels: ['sms', 'whatsapp', 'siren'],
      worker_phones: ['+919876543210', '+919876543211']
    });
    
    console.log('Alerts sent:', response.alerts_sent);
    console.log('Channels used:', response.channels_used);
  } catch (error) {
    console.error('Alert failed:', error);
  }
};
```

#### 3. Voice Assistant

```javascript
const askVoiceAssistant = async (query) => {
  try {
    const response = await apiService.queryVoiceAssistant(
      query,
      'en', // or 'hi' for Hindi
      'korba_mine_1',
      'Sector A'
    );
    
    // Display text response
    console.log('AI Response:', response.text);
    
    // Show risk data if available
    if (response.risk_data) {
      console.log('Risk:', response.risk_data.risk_percentage + '%');
    }
  } catch (error) {
    console.error('Voice query failed:', error);
  }
};

// Example queries
askVoiceAssistant('What is the risk in Sector 3?');
askVoiceAssistant('Am I safe?');
askVoiceAssistant('How to evacuate?');
```

#### 4. Get Mine Locations

```javascript
const loadMines = async () => {
  try {
    const mines = await apiService.getMineLocations();
    
    mines.forEach(mine => {
      console.log(`${mine.name}: Safety Score ${mine.safety_score}`);
    });
  } catch (error) {
    console.error('Failed to load mines:', error);
  }
};
```

#### 5. Get Live Sensor Data

```javascript
const loadSensorData = async (mineId) => {
  try {
    const data = await apiService.getLiveSensorData(mineId);
    
    console.log('Vibration:', data.sensors.vibration.value);
    console.log('Rainfall:', data.sensors.rainfall.value);
    console.log('Seismic:', data.sensors.seismic_activity.value);
    
    // Auto-refresh every 5 seconds
    setInterval(() => loadSensorData(mineId), 5000);
  } catch (error) {
    console.error('Failed to load sensor data:', error);
  }
};
```

#### 6. Get Heatmap Data

```javascript
const loadHeatmap = async (mineId) => {
  try {
    const heatmap = await apiService.getMineHeatmap(mineId);
    
    // Use risk_zones to display on map
    heatmap.risk_zones.forEach(zone => {
      console.log(`Zone ${zone.sector}: Risk ${zone.risk}`);
      // Add marker to map at (zone.lat, zone.lng)
    });
  } catch (error) {
    console.error('Failed to load heatmap:', error);
  }
};
```

#### 7. Get Analytics

```javascript
const loadAnalytics = async () => {
  try {
    const analytics = await apiService.getMineAnalytics();
    
    analytics.forEach(mine => {
      console.log(`${mine.mine_name}: ${mine.badge}`);
      console.log(`Safety Score: ${mine.safety_score}`);
      console.log(`Incidents this week: ${mine.incidents_this_week}`);
    });
  } catch (error) {
    console.error('Failed to load analytics:', error);
  }
};
```

#### 8. Get Safety Leaderboard

```javascript
const loadLeaderboard = async () => {
  try {
    const data = await apiService.getLeaderboard();
    
    console.log(data.motivational_message);
    
    data.leaderboard.forEach(entry => {
      console.log(`${entry.rank}. ${entry.mine_name} - ${entry.badge}`);
      console.log(`   ${entry.achievement}`);
    });
  } catch (error) {
    console.error('Failed to load leaderboard:', error);
  }
};
```

---

## 🎨 React Component Example

See `frontend/src/examples/DashboardIntegration.jsx` for a complete working example.

**Key features:**
- Real-time sensor data updates
- AI prediction with explainability
- Voice assistant integration
- Alert system
- Mine selector
- Risk visualization

**To use in your app:**

```javascript
import DashboardIntegration from './examples/DashboardIntegration';

function App() {
  return <DashboardIntegration />;
}
```

---

## 🔄 Real-Time Updates

### Polling Strategy

```javascript
useEffect(() => {
  // Load initial data
  loadSensorData(mineId);
  
  // Poll every 5 seconds
  const interval = setInterval(() => {
    loadSensorData(mineId);
  }, 5000);
  
  return () => clearInterval(interval);
}, [mineId]);
```

### WebSocket (Future Enhancement)

For true real-time updates, consider adding WebSocket support:

```python
# Backend: Add WebSocket endpoint
from fastapi import WebSocket

@app.websocket("/ws/sensor-data/{mine_id}")
async def websocket_endpoint(websocket: WebSocket, mine_id: str):
    await websocket.accept()
    while True:
        data = get_sensor_data(mine_id)
        await websocket.send_json(data)
        await asyncio.sleep(5)
```

---

## 🎯 Best Practices

### 1. Error Handling

```javascript
const fetchWithRetry = async (apiCall, retries = 3) => {
  for (let i = 0; i < retries; i++) {
    try {
      return await apiCall();
    } catch (error) {
      if (i === retries - 1) throw error;
      await new Promise(resolve => setTimeout(resolve, 1000 * (i + 1)));
    }
  }
};

// Usage
const data = await fetchWithRetry(() => 
  apiService.getPrediction(sensorData)
);
```

### 2. Loading States

```javascript
const [loading, setLoading] = useState(false);
const [error, setError] = useState(null);

const loadData = async () => {
  setLoading(true);
  setError(null);
  try {
    const data = await apiService.getMineLocations();
    // Process data
  } catch (err) {
    setError(err.message);
  } finally {
    setLoading(false);
  }
};
```

### 3. Caching

```javascript
// Simple cache implementation
const cache = new Map();

const getCachedData = async (key, fetchFn, ttl = 60000) => {
  const cached = cache.get(key);
  if (cached && Date.now() - cached.timestamp < ttl) {
    return cached.data;
  }
  
  const data = await fetchFn();
  cache.set(key, { data, timestamp: Date.now() });
  return data;
};

// Usage
const mines = await getCachedData(
  'mine-locations',
  () => apiService.getMineLocations(),
  300000 // 5 minutes
);
```

### 4. Alert Notifications

```javascript
// Browser notifications for high risk
const showNotification = (title, body) => {
  if ('Notification' in window && Notification.permission === 'granted') {
    new Notification(title, {
      body,
      icon: '/logo.png',
      badge: '/badge.png',
      vibrate: [200, 100, 200]
    });
  }
};

// Request permission on mount
useEffect(() => {
  if ('Notification' in window && Notification.permission === 'default') {
    Notification.requestPermission();
  }
}, []);

// Use when high risk detected
if (prediction.should_evacuate) {
  showNotification(
    '🚨 EVACUATION ALERT',
    prediction.precautionary_measures[0]
  );
}
```

---

## 🐛 Troubleshooting

### CORS Errors

**Problem:** Frontend can't connect to backend

**Solution:**
1. Check `VITE_API_URL` in `.env`
2. Verify backend CORS settings in `backend/app/main.py`
3. Ensure backend is running

```javascript
// Test connection
fetch('http://localhost:8000/health')
  .then(res => res.json())
  .then(data => console.log('Backend is up:', data))
  .catch(err => console.error('Backend is down:', err));
```

### API Not Responding

**Check:**
1. Backend is running: `docker-compose ps`
2. Port 8000 is not blocked
3. Database is connected

```bash
# Check backend logs
docker-compose logs backend

# Test directly
curl http://localhost:8000/health
```

### Prediction Errors

**Common issues:**
- Missing required fields in request
- Invalid data types
- ML model not loaded

**Solution:**
```javascript
// Ensure all required fields are present
const sensorData = {
  vibration_level: parseFloat(vibration) || 0,
  rainfall_mm: parseFloat(rainfall) || 0,
  mine_id: mineId || 'korba_mine_1',
  sector: sector || 'Sector A'
};
```

---

## 📊 Performance Tips

### 1. Debounce API Calls

```javascript
import { debounce } from 'lodash';

const debouncedPrediction = debounce(async (data) => {
  const result = await apiService.getPrediction(data);
  setPrediction(result);
}, 500);

// Use in onChange handlers
onChange={(e) => {
  setVibration(e.target.value);
  debouncedPrediction({ vibration_level: e.target.value, ... });
}}
```

### 2. Lazy Load Components

```javascript
import { lazy, Suspense } from 'react';

const Analytics = lazy(() => import('./pages/Analytics'));

<Suspense fallback={<div>Loading...</div>}>
  <Analytics />
</Suspense>
```

### 3. Optimize Re-renders

```javascript
import { memo } from 'react';

const SensorCard = memo(({ sensor, value }) => {
  return <div>{sensor}: {value}</div>;
});
```

---

## ✅ Integration Checklist

- [ ] Backend running on port 8000
- [ ] Database connected
- [ ] Frontend `.env` configured with `VITE_API_URL`
- [ ] API service imported in components
- [ ] Error handling implemented
- [ ] Loading states added
- [ ] Real-time updates working
- [ ] Alerts system tested
- [ ] Voice assistant functional
- [ ] Heatmap data displaying
- [ ] Analytics charts showing
- [ ] Mobile responsive
- [ ] Cross-browser tested

---

## 🎉 You're Ready!

Your full stack is now integrated. Test everything with:

```bash
# Start backend
docker-compose up -d

# Test API
python test_api.py

# Start frontend (in another terminal)
cd frontend
npm run dev
```

Visit `http://localhost:5173` (or your Vite port) to see the integrated application!

---

## 📞 Need Help?

- Check backend logs: `docker-compose logs -f backend`
- Check API docs: `http://localhost:8000/docs`
- Test endpoints: `python test_api.py`
- Review examples: `frontend/src/examples/`

**Happy coding! 🚀**
