# 🚀 Production Deployment Guide

## Full-Stack House Price Prediction System

✅ **NOW PRODUCTION-READY!** Your app includes:
- **FastAPI Backend** - High-performance REST API with security
- **Modern Frontend** - Responsive UI with real-time predictions
- **Docker Deployment** - Containerized for easy deployment
- **Security Features** - API keys, rate limiting, validation
- **Monitoring** - Health checks, logging, analytics
- **Documentation** - Complete user and deployment guides

---

## 📚 Documentation Quick Links

- **[QUICK_DEPLOY.md](QUICK_DEPLOY.md)** - Deploy in 3 commands ⚡
- **[PRODUCTION_READY_SUMMARY.md](PRODUCTION_READY_SUMMARY.md)** - What's been added ✅
- **[PRODUCTION_GUIDE.md](PRODUCTION_GUIDE.md)** - Complete deployment guide 📖
- **[USER_GUIDE.md](USER_GUIDE.md)** - Share with end users 👥

---

## ⚡ Quick Start (3 Steps)

```powershell
# 1. Configure
copy .env.example .env
# Edit .env and change API_KEY

# 2. Deploy
.\deploy.ps1

# 3. Access
start http://localhost:3000
```

**Done!** Your app is running with security and monitoring.

---

## 📁 Project Structure

```
├── backend/
│   ├── main.py              # FastAPI application
│   ├── requirements.txt     # Python dependencies
│   └── Dockerfile          # Backend container
├── frontend/
│   ├── index.html          # Main UI
│   ├── styles.css          # Styling
│   ├── app.js              # Frontend logic
│   ├── nginx.conf          # Nginx config
│   └── Dockerfile          # Frontend container
├── models/
│   └── model.pkl           # Trained model
├── docker-compose.yml      # Orchestration
└── export_model.py         # Model export script
```

---

## 🚀 Quick Start

### Option 1: Docker (Recommended)

```powershell
# 1. Export the trained model
python export_model.py

# 2. Start all services
docker-compose up --build

# 3. Access the application
# Frontend: http://localhost:3000
# Backend API: http://localhost:8000
# API Docs: http://localhost:8000/docs
```

### Option 2: Local Development

**Backend:**
```powershell
cd backend
pip install -r requirements.txt
python main.py
```

**Frontend:**
```powershell
cd frontend
# Serve with any static server
python -m http.server 3000
```

---

## 🔧 API Endpoints

### Health Check
```bash
GET /health
```

### Single Prediction
```bash
POST /predict
Content-Type: application/json

{
  "order": 1,
  "pid": 526301100,
  "ms_subclass": 60,
  "lot_frontage": 65.0,
  "lot_area": 8450,
  "overall_qual": 7,
  "overall_cond": 5,
  ...
}
```

### Batch Prediction
```bash
POST /predict/batch
Content-Type: application/json

[
  { /* house 1 features */ },
  { /* house 2 features */ }
]
```

---

## 🧪 Testing

### Test Backend API
```powershell
# Health check
curl http://localhost:8000/health

# Prediction
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d @test_data.json
```

### Test Frontend
Open browser: http://localhost:3000

---

## 📊 Model Export

The `export_model.py` script tries three methods:

1. **Export from MLflow** - If you have trained runs
2. **Run training pipeline** - Trains and exports
3. **Create mock model** - For testing without training

```powershell
python export_model.py
```

---

## 🐳 Docker Commands

```powershell
# Build and start
docker-compose up --build

# Start in background
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down

# Rebuild specific service
docker-compose build backend
docker-compose up backend
```

---

## 🌐 Production Deployment

### AWS Deployment

1. **Push to ECR:**
```bash
aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin <account>.dkr.ecr.us-east-1.amazonaws.com
docker tag house-price-backend:latest <account>.dkr.ecr.us-east-1.amazonaws.com/house-price-backend:latest
docker push <account>.dkr.ecr.us-east-1.amazonaws.com/house-price-backend:latest
```

2. **Deploy to ECS/EKS** or use **AWS App Runner**

### Azure Deployment

```bash
az acr login --name <registry-name>
docker tag house-price-backend:latest <registry-name>.azurecr.io/house-price-backend:latest
docker push <registry-name>.azurecr.io/house-price-backend:latest
```

### Google Cloud

```bash
gcloud auth configure-docker
docker tag house-price-backend:latest gcr.io/<project-id>/house-price-backend:latest
docker push gcr.io/<project-id>/house-price-backend:latest
```

---

## 🔒 Security Considerations

1. **CORS**: Update `allow_origins` in `backend/main.py` for production
2. **API Keys**: Add authentication middleware
3. **Rate Limiting**: Implement rate limiting
4. **HTTPS**: Use SSL certificates in production
5. **Environment Variables**: Use `.env` files for secrets

---

## 📈 Monitoring

### Health Checks
- Backend: `http://localhost:8000/health`
- Frontend: `http://localhost:3000`

### Logs
```powershell
docker-compose logs -f 