# ⚡ Quick Deploy Reference

## 🚀 Deploy in 3 Commands

```powershell
# 1. Configure
copy .env.example .env
# Edit .env: Change API_KEY to a random string

# 2. Deploy
.\deploy.ps1

# 3. Access
start http://localhost:3000
```

**Done!** Your app is running with security and monitoring.

---

## 🌐 Share with Users

### On Your Network
```powershell
# Find your IP
ipconfig | findstr IPv4

# Share this URL
http://YOUR_IP:3000
```

### On the Internet (Choose One)

#### Heroku (Easiest)
```powershell
heroku create my-house-predictor
heroku container:push web
heroku container:release web
heroku open
```

#### Google Cloud (Best Value)
```powershell
gcloud run deploy house-price-api --source ./backend --allow-unauthenticated
```

#### AWS (Most Scalable)
```powershell
eb init -p docker house-price-predictor
eb create production-env
eb open
```

---

## 🔧 Common Commands

```powershell
# Start
docker-compose up -d

# Stop
docker-compose down

# View logs
docker-compose logs -f

# Rebuild
docker-compose up --build

# Check health
curl http://localhost:8000/health

# Get stats (requires API key)
curl -H "X-API-Key: your-key" http://localhost:8000/stats
```

---

## 📁 Key Files

- **PRODUCTION_READY_SUMMARY.md** - What's been done
- **PRODUCTION_GUIDE.md** - Full deployment guide
- **USER_GUIDE.md** - Share with end users
- **.env** - Your configuration (create from .env.example)
- **deploy.ps1** - Automated deployment

---

## 💡 Quick Tips

1. **Always change API_KEY** in .env before deploying
2. **Test locally first** before cloud deployment
3. **Share USER_GUIDE.md** with your users
4. **Monitor /health** endpoint regularly
5. **Check logs** if something goes wrong

---

## 🆘 Troubleshooting

| Problem | Solution |
|---------|----------|
| Model not loaded | Run `python export_model.py` |
| Port in use | Run `docker-compose down` |
| API key error | Only /stats needs key, /predict doesn't |
| Rate limit | Wait 1 minute |
| CORS error | Add domain to .env CORS_ORIGINS |

---

## 📊 URLs

- **Frontend:** http://localhost:3000
- **Backend:** http://localhost:8000
- **API Docs:** http://localhost:8000/docs
- **Health:** http://localhost:8000/health

---

**Need more details?** See PRODUCTION_GUIDE.md

**Ready to deploy?** Run `.\deploy.ps1`
