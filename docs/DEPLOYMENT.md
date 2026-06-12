# 🚀 Deployment Guide - Rockfall Sentinel

This guide covers deploying the full stack application to production.

## 📋 Pre-Deployment Checklist

- [ ] Backend code tested locally
- [ ] Frontend integrated with backend API
- [ ] Environment variables configured
- [ ] Database migrations ready
- [ ] ML model file included (`backend/ml_models/rockfall_model.joblib`)
- [ ] Twilio credentials obtained (optional for SMS/WhatsApp)

---

## 🎯 Deployment Options

### Option 1: Railway (Backend) + Vercel (Frontend) - **RECOMMENDED**

**Best for:** Quick deployment, free tier available, easy scaling

#### Backend Deployment (Railway)

1. **Sign up at [Railway.app](https://railway.app/)**

2. **Install Railway CLI** (optional)
   ```bash
   npm install -g @railway/cli
   railway login
   ```

3. **Deploy via GitHub** (Recommended)
   - Connect your GitHub repository
   - Railway will auto-detect the Dockerfile
   - Set environment variables in Railway dashboard

4. **Or Deploy via CLI**
   ```bash
   cd backend
   railway init
   railway up
   ```

5. **Set Environment Variables in Railway Dashboard**
   ```
   DATABASE_URL=<railway-postgres-url>
   TWILIO_ACCOUNT_SID=<your-twilio-sid>
   TWILIO_AUTH_TOKEN=<your-twilio-token>
   TWILIO_PHONE_NUMBER=<your-twilio-number>
   TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886
   PORT=8000
   ```

6. **Add PostgreSQL Database**
   - In Railway dashboard, click "New" → "Database" → "PostgreSQL"
   - Railway will automatically set `DATABASE_URL`

7. **Get your backend URL**
   - Railway will provide: `https://your-app.railway.app`
   - Test: `https://your-app.railway.app/health`

#### Frontend Deployment (Vercel)

1. **Sign up at [Vercel.com](https://vercel.com/)**

2. **Deploy via GitHub** (Recommended)
   - Import your GitHub repository
   - Select `frontend` as root directory
   - Vercel auto-detects Vite configuration

3. **Or Deploy via CLI**
   ```bash
   npm install -g vercel
   cd frontend
   vercel
   ```

4. **Set Environment Variables in Vercel Dashboard**
   ```
   VITE_API_URL=https://your-backend.railway.app
   ```

5. **Deploy**
   - Vercel will build and deploy automatically
   - Get your URL: `https://your-app.vercel.app`

---

### Option 2: Docker Compose (Single Server)

**Best for:** Self-hosted, full control, single VPS deployment

#### Prerequisites
- VPS with Docker installed (DigitalOcean, AWS EC2, Linode, etc.)
- Domain name (optional)

#### Steps

1. **Clone repository on server**
   ```bash
   git clone <your-repo-url>
   cd rockfall_sentinel_sih
   ```

2. **Configure environment**
   ```bash
   cp .env.example .env
   nano .env  # Edit with your credentials
   ```

3. **Build and start services**
   ```bash
   docker-compose up -d --build
   ```

4. **Check logs**
   ```bash
   docker-compose logs -f backend
   ```

5. **Access application**
   - Backend: `http://your-server-ip:8000`
   - Frontend: Deploy separately or add to docker-compose

6. **Set up Nginx reverse proxy** (optional)
   ```nginx
   server {
       listen 80;
       server_name your-domain.com;

       location /api/ {
           proxy_pass http://localhost:8000/;
           proxy_set_header Host $host;
           proxy_set_header X-Real-IP $remote_addr;
       }

       location / {
           proxy_pass http://localhost:3000;  # Frontend
           proxy_set_header Host $host;
       }
   }
   ```

---

### Option 3: Render (Full Stack)

**Best for:** All-in-one deployment, free tier

#### Backend on Render

1. **Sign up at [Render.com](https://render.com/)**

2. **Create New Web Service**
   - Connect GitHub repository
   - Root directory: `backend`
   - Build command: `pip install -r requirements.txt`
   - Start command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`

3. **Add PostgreSQL Database**
   - Create new PostgreSQL instance
   - Copy internal database URL

4. **Set Environment Variables**
   ```
   DATABASE_URL=<render-postgres-url>
   TWILIO_ACCOUNT_SID=<your-sid>
   TWILIO_AUTH_TOKEN=<your-token>
   ```

#### Frontend on Render

1. **Create New Static Site**
   - Root directory: `frontend`
   - Build command: `npm run build`
   - Publish directory: `dist`

2. **Set Environment Variable**
   ```
   VITE_API_URL=https://your-backend.onrender.com
   ```

---

## 🔧 Post-Deployment Configuration

### 1. Update CORS Origins

Edit `backend/app/main.py`:
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://your-frontend.vercel.app",
        "https://your-domain.com"
    ],  # Replace * with actual origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### 2. Database Migrations

```bash
# If using Alembic (recommended for production)
cd backend
alembic upgrade head
```

### 3. Test Deployment

```bash
# Test backend health
curl https://your-backend-url.railway.app/health

# Test prediction endpoint
curl -X POST https://your-backend-url.railway.app/predict/ \
  -H "Content-Type: application/json" \
  -d '{"vibration_level": 75, "rainfall_mm": 35}'
```

### 4. Monitor Logs

**Railway:**
```bash
railway logs
```

**Vercel:**
- Check dashboard → Your Project → Deployments → Logs

**Docker:**
```bash
docker-compose logs -f
```

---

## 📊 Performance Optimization

### Backend

1. **Enable Gunicorn for production**
   ```bash
   # Update Procfile or start command
   gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:$PORT
   ```

2. **Add Redis for caching** (optional)
   ```python
   # Cache sensor data, predictions
   from redis import Redis
   cache = Redis(host='redis', port=6379)
   ```

3. **Database connection pooling**
   ```python
   # In database.py
   engine = create_engine(
       SQLALCHEMY_DATABASE_URL,
       pool_size=10,
       max_overflow=20
   )
   ```

### Frontend

1. **Enable compression in Vite**
   ```javascript
   // vite.config.js
   import compression from 'vite-plugin-compression';
   
   export default {
     plugins: [compression()]
   }
   ```

2. **Lazy load components**
   ```javascript
   const Dashboard = lazy(() => import('./pages/Dashboard'));
   ```

---

## 🔐 Security Checklist

- [ ] Change default database credentials
- [ ] Use strong passwords
- [ ] Enable HTTPS (Railway/Vercel provide automatically)
- [ ] Set proper CORS origins (not `*`)
- [ ] Store secrets in environment variables, never in code
- [ ] Add rate limiting to API endpoints
- [ ] Enable database backups
- [ ] Set up monitoring and alerts

---

## 🐛 Troubleshooting

### Backend won't start

**Check logs:**
```bash
railway logs  # or docker-compose logs backend
```

**Common issues:**
- Missing environment variables
- Database connection failed
- Port already in use
- ML model file not found

**Solutions:**
- Verify all env vars are set
- Check `DATABASE_URL` format
- Ensure `backend/ml_models/rockfall_model.joblib` exists

### Frontend can't connect to backend

**Check:**
1. `VITE_API_URL` is set correctly
2. Backend is running and accessible
3. CORS is configured properly
4. Network/firewall rules allow connections

**Test backend directly:**
```bash
curl https://your-backend-url/health
```

### SMS/WhatsApp not working

**Verify:**
- Twilio credentials are correct
- Phone numbers are in E.164 format (+919876543210)
- Twilio account has sufficient balance
- WhatsApp sandbox is enabled (for testing)

**Fallback:**
- System works in simulation mode without Twilio
- Alerts will be logged to console

---

## 📈 Monitoring & Maintenance

### Set up monitoring

**Railway:**
- Built-in metrics in dashboard
- Set up alerts for downtime

**External monitoring:**
- [UptimeRobot](https://uptimerobot.com/) - Free uptime monitoring
- [Sentry](https://sentry.io/) - Error tracking

### Database backups

**Railway:**
- Automatic daily backups
- Manual backup: Railway dashboard → Database → Backups

**Docker:**
```bash
# Backup
docker exec postgres pg_dump -U user rockfalldb > backup.sql

# Restore
docker exec -i postgres psql -U user rockfalldb < backup.sql
```

---

## 🎉 Deployment Complete!

Your Rockfall Sentinel platform is now live!

**Next steps:**
1. Share the URL with your team
2. Test all features end-to-end
3. Monitor performance and logs
4. Gather user feedback
5. Iterate and improve

**For SIH Demo:**
- Prepare demo data
- Test on multiple devices
- Have backup plan (local Docker)
- Document any known issues

---

## 📞 Support

For deployment issues:
1. Check logs first
2. Review this guide
3. Search error messages
4. Contact your team lead

**Good luck with your hackathon! 🚀**
