# ⚡ Vercel Quick Start

## Deploy in 5 Minutes

---

## 🎯 Recommended: Hybrid Deployment

**Frontend → Vercel** (Free, Fast)  
**Backend → Railway** (ML-friendly)

---

## 📋 Step 1: Deploy Backend to Railway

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
# Copy this URL: https://your-app.railway.app
```

---

## 📋 Step 2: Update Frontend

Edit `frontend/app.js`:

```javascript
// Replace this URL with your Railway URL
const API_BASE_URL = 'https://your-app.railway.app';
```

---

## 📋 Step 3: Deploy Frontend to Vercel

```powershell
# Install Vercel CLI
npm install -g vercel

# Login
vercel login

# Deploy
vercel

# Production
vercel --prod
```

**Done!** Your app is live at: `https://your-app.vercel.app`

---

## 🚀 Automated Deployment

```powershell
# Run automated script
.\deploy-vercel.ps1

# Follow the prompts
```

---

## 🔧 Quick Commands

```powershell
# Deploy preview
vercel

# Deploy production
vercel --prod

# View logs
vercel logs

# List deployments
vercel ls
```

---

## 🌐 Your URLs

**Frontend (Vercel):**  
`https://your-app.vercel.app`

**Backend (Railway):**  
`https://your-app.railway.app`

**API Docs:**  
`https://your-app.railway.app/docs`

---

## ⚠️ Important Notes

1. **Model Size:** Railway handles large ML models better than Vercel
2. **Free Tier:** Vercel frontend is free, Railway gives $5/month credit
3. **CORS:** Make sure backend allows Vercel domain
4. **Environment Variables:** Set in both Vercel and Railway dashboards

---

## 🆘 Troubleshooting

**Frontend can't connect to backend:**
- Check backend URL in `frontend/app.js`
- Verify backend is running: `curl https://your-app.railway.app/health`
- Check CORS settings in backend

**Deployment fails:**
- Check `vercel logs`
- Verify `vercel.json` exists
- Check `.vercelignore` excludes unnecessary files

---

## 💰 Cost

**Free Tier:**
- Vercel: Unlimited frontend hosting
- Railway: $5 credit/month (enough for small projects)

**Total: $0-5/month** 🎉

---

## 📚 Full Documentation

- Complete Guide: [VERCEL_DEPLOYMENT.md](VERCEL_DEPLOYMENT.md)
- Railway Guide: [PRODUCTION_GUIDE.md](PRODUCTION_GUIDE.md)
- User Guide: [USER_GUIDE.md](USER_GUIDE.md)

---

**Quick Start:** Run `.\deploy-vercel.ps1` 🚀
