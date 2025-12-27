# 🚀 Vercel Deployment Guide

## Deploy Your House Price Predictor to Vercel

---

## ⚠️ Important Note

**Vercel is best for frontend/serverless functions.** Your project has:
- ✅ **Frontend** - Perfect for Vercel
- ⚠️ **Backend** - Needs adaptation (FastAPI → Serverless)
- ⚠️ **ML Model** - Large file (may exceed limits)

**Recommended Approach:**
1. Deploy **Frontend** to Vercel
2. Deploy **Backend** to another service (Railway, Render, or Heroku)
3. Connect them via API

---

## 📋 Prerequisites

### 1. Install Vercel CLI

```powershell
# Install globally
npm install -g vercel

# Verify installation
vercel --version
```

### 2. Create Vercel Account

1. Go to https://vercel.com
2. Sign up with GitHub/GitLab/Bitbucket
3. Verify email

---

## 🎯 Deployment Options

### Option 1: Frontend Only on Vercel (Recommended)

**Best for:** Quick deployment, free tier

**Architecture:**
```
┌─────────────────────────────────────────┐
│  Vercel (Frontend)                      │
│  https://your-app.vercel.app            │
│  - index.html                           │
│  - app.js                               │
│  - styles.css                           │
└─────────────────────────────────────────┘
              ↓ API calls
┌─────────────────────────────────────────┐
│  Railway/Render (Backend)               │
│  https://your-api.railway.app           │
│  - FastAPI                              │
│  - ML Model                             │
└─────────────────────────────────────────┘
```

### Option 2: Full Stack on Vercel (Advanced)

**Best for:** Serverless architecture

**Requires:**
- Convert FastAPI to Vercel serverless functions
- Optimize model size (< 50MB)
- Use external storage for model

---

## 🚀 Option 1: Frontend on Vercel (Easiest)

### Step 1: Prepare Frontend

Create `vercel.json` in project root:

```json
{
  "version": 2,
  "builds": [
    {
      "src": "frontend/**",
      "use": "@vercel/static"
    }
  ],
  "routes": [
    {
      "src": "/(.*)",
      "dest": "/frontend/$1"
    }
  ]
}
```

### Step 2: Update Frontend API URL

Edit `frontend/app.js`:

```javascript
// Change this line:
const API_BASE_URL = 'http://localhost:8000';

// To:
const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'https://your-backend-url.railway.app';
```

Or create `frontend/.env`:
```env
NEXT_PUBLIC_API_URL=https://your-backend-url.railway.app
```

### Step 3: Deploy Frontend to Vercel

```powershell
# Navigate to project
cd your-project

# Login to Vercel
vercel login

# Deploy
vercel

# Follow prompts:
# - Set up and deploy? Yes
# - Which scope? Your account
# - Link to existing project? No
# - Project name? house-price-predictor
# - Directory? ./
# - Override settings? No

# Production deployment
vercel --prod
```

### Step 4: Deploy Backend to Railway

**Why Railway?** Free tier, easy deployment, supports Docker

```powershell
# Install Railway CLI
npm install -g @railway/cli

# Login
railway login

# Initialize
railway init

# Deploy
railway up

# Get URL
railway domain
```

### Step 5: Connect Frontend to Backend

1. Get Railway backend URL: `https://your-app.railway.app`
2. Update Vercel environment variable:
   ```powershell
   vercel env add NEXT_PUBLIC_API_URL
   # Enter: https://your-app.railway.app
   ```
3. Redeploy frontend:
   ```powershell
   vercel --prod
   ```

---

## 🔧 Option 2: Full Stack on Vercel (Advanced)

### Step 1: Convert Backend to Serverless

Create `api/predict.py`:

```python
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
import joblib
import pandas as pd
import numpy as np
from pathlib import Path

app = FastAPI()

# Load model (cached)
model = None

def get_model():
    global model
    if model is None:
        model_path = Path("models/model.pkl")
        model = joblib.load(model_path)
    return model

@app.post("/api/predict")
async def predict(request: Request):
    try:
        data = await request.json()
        
        # Convert to DataFrame
        df = pd.DataFrame([data])
        
        # Get model
        model = get_model()
        
        # Predict
        prediction = model.predict(df)[0]
        predicted_price = np.expm1(np.clip(prediction, 10, 14))
        
        return JSONResponse({
            "predicted_price": float(predicted_price),
            "confidence_interval": {
                "lower": float(predicted_price * 0.9),
                "upper": float(predicted_price * 1.1)
            },
            "model_version": "1.0.0"
        })
    except Exception as e:
        return JSONResponse(
            {"error": str(e)},
            status_code=500
        )

# Vercel serverless handler
def handler(request):
    return app(request)
```

### Step 2: Create Vercel Configuration

Create `vercel.json`:

```json
{
  "version": 2,
  "builds": [
    {
      "src": "api/*.py",
      "use": "@vercel/python"
    },
    {
      "src": "frontend/**",
      "use": "@vercel/static"
    }
  ],
  "routes": [
    {
      "src": "/api/(.*)",
      "dest": "/api/$1"
    },
    {
      "src": "/(.*)",
      "dest": "/frontend/$1"
    }
  ]
}
```

### Step 3: Create Requirements for Serverless

Create `api/requirements.txt`:

```txt
fastapi==0.109.0
pandas==2.2.0
numpy==1.26.4
scikit-learn==1.6.1
joblib==1.3.2
```

### Step 4: Optimize Model Size

```python
# Create lightweight model
import joblib
from sklearn.linear_model import LinearRegression
import numpy as np

# Load original model
model = joblib.load('models/model.pkl')

# Extract only the model (not full pipeline if too large)
# Or use model compression
joblib.dump(model, 'models/model_compressed.pkl', compress=3)
```

### Step 5: Deploy to Vercel

```powershell
# Deploy
vercel

# Production
vercel --prod
```

---

## 🎨 Complete Vercel Setup

### Project Structure for Vercel

```
your-project/
├── api/                    # Serverless functions
│   ├── predict.py
│   └── requirements.txt
├── frontend/               # Static files
│   ├── index.html
│   ├── app.js
│   └── styles.css
├── models/                 # ML model
│   └── model.pkl
├── vercel.json            # Vercel config
└── .vercelignore          # Ignore files
```

### Create `.vercelignore`

```
venv/
venv310/
__pycache__/
*.pyc
.git/
.vscode/
mlruns/
data/
extracted_data/
*.md
tests/
analysis/
```

### Create `vercel.json` (Complete)

```json
{
  "version": 2,
  "name": "house-price-predictor",
  "builds": [
    {
      "src": "api/predict.py",
      "use": "@vercel/python",
      "config": {
        "maxLambdaSize": "50mb"
      }
    },
    {
      "src": "frontend/index.html",
      "use": "@vercel/static"
    }
  ],
  "routes": [
    {
      "src": "/api/predict",
      "dest": "/api/predict.py"
    },
    {
      "src": "/api/health",
      "dest": "/api/health.py"
    },
    {
      "src": "/(.*)",
      "dest": "/frontend/$1"
    }
  ],
  "env": {
    "PYTHON_VERSION": "3.10"
  }
}
```

---

## 🔐 Environment Variables

### Set in Vercel Dashboard

1. Go to https://vercel.com/dashboard
2. Select your project
3. Settings → Environment Variables
4. Add:
   ```
   API_KEY=your-secret-key
   MODEL_PATH=/var/task/models/model.pkl
   ```

### Or via CLI

```powershell
vercel env add API_KEY
vercel env add MODEL_PATH
```

---

## 🚨 Common Issues & Solutions

### Issue 1: Model File Too Large

**Error:** `Lambda size exceeds 50MB`

**Solutions:**

**A. Use External Storage**
```python
# Store model in S3/Google Cloud Storage
import boto3

def get_model():
    s3 = boto3.client('s3')
    s3.download_file('my-bucket', 'model.pkl', '/tmp/model.pkl')
    return joblib.load('/tmp/model.pkl')
```

**B. Compress Model**
```python
joblib.dump(model, 'model.pkl', compress=9)
```

**C. Use Lighter Model**
```python
# Use only essential features
# Reduce model complexity
```

---

### Issue 2: Cold Start Delays

**Problem:** First request takes 5-10 seconds

**Solutions:**

**A. Keep Function Warm**
```javascript
// Ping every 5 minutes
setInterval(() => {
  fetch('https://your-app.vercel.app/api/health');
}, 300000);
```

**B. Use Vercel Pro** (keeps functions warm)

---

### Issue 3: Timeout Errors

**Error:** `Function execution timed out`

**Solutions:**

**A. Increase Timeout (Vercel Pro)**
```json
{
  "functions": {
    "api/predict.py": {
      "maxDuration": 60
    }
  }
}
```

**B. Optimize Model**
- Use faster algorithms
- Reduce features
- Cache predictions

---

### Issue 4: CORS Errors

**Error:** `CORS policy blocked`

**Solution:**

Add to `api/predict.py`:
```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://your-app.vercel.app"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

---

## 📊 Recommended Architecture

### Best Practice: Hybrid Deployment

```
┌─────────────────────────────────────────┐
│  Vercel (Frontend)                      │
│  ✅ Free tier                           │
│  ✅ Fast CDN                            │
│  ✅ Auto SSL                            │
│  https://house-predictor.vercel.app     │
└─────────────────────────────────────────┘
              ↓ API calls
┌─────────────────────────────────────────┐
│  Railway/Render (Backend + Model)       │
│  ✅ Docker support                      │
│  ✅ No size limits                      │
│  ✅ Always-on                           │
│  https://api.railway.app                │
└─────────────────────────────────────────┘
```

**Why?**
- Frontend on Vercel: Fast, free, global CDN
- Backend on Railway: No limits, Docker support, ML-friendly

---

## 🚀 Step-by-Step: Hybrid Deployment

### Part 1: Deploy Backend to Railway

```powershell
# 1. Install Railway CLI
npm install -g @railway/cli

# 2. Login
railway login

# 3. Initialize project
railway init

# 4. Link to GitHub (optional)
railway link

# 5. Deploy
railway up

# 6. Add domain
railway domain

# 7. Get URL
railway status
# Copy the URL: https://your-app.railway.app
```

### Part 2: Deploy Frontend to Vercel

```powershell
# 1. Update frontend/app.js
# Change API_BASE_URL to Railway URL

# 2. Create vercel.json
{
  "version": 2,
  "builds": [
    {
      "src": "frontend/**",
      "use": "@vercel/static"
    }
  ],
  "routes": [
    {
      "src": "/(.*)",
      "dest": "/frontend/$1"
    }
  ]
}

# 3. Deploy to Vercel
vercel login
vercel

# 4. Set environment variable
vercel env add NEXT_PUBLIC_API_URL
# Enter: https://your-app.railway.app

# 5. Production deployment
vercel --prod
```

### Part 3: Test Deployment

```powershell
# 1. Open Vercel URL
start https://your-app.vercel.app

# 2. Test prediction
# Fill form and click "Predict Price"

# 3. Check if it works
# Should see prediction result
```

---

## 💰 Cost Comparison

| Service | Free Tier | Paid |
|---------|-----------|------|
| **Vercel (Frontend)** | ✅ Unlimited | $20/month |
| **Railway (Backend)** | $5 credit/month | $0.000231/GB-hour |
| **Render (Backend)** | ✅ 750 hours/month | $7/month |
| **Heroku (Backend)** | ❌ None | $7/month |

**Recommended:** Vercel (Frontend) + Railway (Backend) = ~$5-10/month

---

## 🎯 Quick Commands

### Vercel Commands

```powershell
# Login
vercel login

# Deploy preview
vercel

# Deploy production
vercel --prod

# View logs
vercel logs

# List deployments
vercel ls

# Remove deployment
vercel rm <deployment-url>

# Add environment variable
vercel env add

# Pull environment variables
vercel env pull
```

### Railway Commands

```powershell
# Login
railway login

# Initialize
railway init

# Deploy
railway up

# View logs
railway logs

# Add domain
railway domain

# Open dashboard
railway open

# Link to GitHub
railway link
```

---

## 📚 Additional Resources

### Vercel Documentation
- Getting Started: https://vercel.com/docs
- Serverless Functions: https://vercel.com/docs/functions
- Environment Variables: https://vercel.com/docs/environment-variables

### Railway Documentation
- Getting Started: https://docs.railway.app/
- Deploy from GitHub: https://docs.railway.app/deploy/github
- Environment Variables: https://docs.railway.app/develop/variables

---

## ✅ Deployment Checklist

### Before Deployment

- [ ] Model file exists (`models/model.pkl`)
- [ ] Frontend updated with correct API URL
- [ ] Environment variables configured
- [ ] `.vercelignore` created
- [ ] `vercel.json` configured
- [ ] Tested locally

### After Deployment

- [ ] Frontend accessible
- [ ] Backend API responding
- [ ] Health check working
- [ ] Predictions working
- [ ] CORS configured
- [ ] SSL certificate active
- [ ] Custom domain (optional)

---

## 🎉 Success!

**Your app is now live!**

**Frontend:** https://your-app.vercel.app  
**Backend:** https://your-api.railway.app

**Share with users:**
- Send them the Vercel URL
- Provide USER_GUIDE.md
- Monitor usage in dashboards

---

## 🆘 Need Help?

**Vercel Issues:**
- Check logs: `vercel logs`
- Dashboard: https://vercel.com/dashboard
- Support: https://vercel.com/support

**Railway Issues:**
- Check logs: `railway logs`
- Dashboard: https://railway.app/dashboard
- Discord: https://discord.gg/railway

---

**Recommended: Deploy frontend to Vercel + backend to Railway for best results!** 🚀
