# 🐳 Docker Cheat Sheet

## Quick Reference for Your Project

---

## ⚡ Most Used Commands

```powershell
# Deploy everything (automated)
.\deploy.ps1

# Start containers
docker-compose up -d

# Stop containers
docker-compose down

# View logs
docker-compose logs -f

# Check status
docker-compose ps

# Restart
docker-compose restart
```

---

## 🏗️ Build & Start

```powershell
# Build images
docker-compose build

# Build without cache
docker-compose build --no-cache

# Build specific service
docker-compose build backend

# Start containers
docker-compose up

# Start in background
docker-compose up -d

# Start and rebuild
docker-compose up --build -d
```

---

## 🛑 Stop & Clean

```powershell
# Stop containers
docker-compose down

# Stop and remove volumes
docker-compose down -v

# Stop specific service
docker-compose stop backend

# Remove stopped containers
docker-compose rm

# Clean everything
docker system prune -a --volumes
```

---

## 📊 Monitor & Debug

```powershell
# View logs (all)
docker-compose logs -f

# View logs (backend only)
docker-compose logs -f backend

# Last 100 lines
docker-compose logs --tail=100

# Check status
docker-compose ps

# Resource usage
docker stats

# Container processes
docker-compose top

# Execute command in container
docker-compose exec backend bash
docker-compose exec frontend sh
```

---

## 🔍 Inspect & Troubleshoot

```powershell
# Check health
curl http://localhost:8000/health

# View container details
docker inspect house-price-backend

# List images
docker images

# List volumes
docker volume ls

# List networks
docker network ls

# Check disk usage
docker system df
```

---

## 🔧 Common Fixes

### Port Already in Use
```powershell
docker-compose down
# Or change port in docker-compose.yml
```

### Container Won't Start
```powershell
docker-compose logs backend
docker-compose down -v
docker-compose up --build -d
```

### Model Not Found
```powershell
python export_model.py
docker-compose restart backend
```

### Out of Space
```powershell
docker system prune -a --volumes
```

---

## 📁 Your Docker Files

```
docker-compose.yml          # Main orchestration
docker-compose.production.yml  # Production config
backend/Dockerfile          # Backend image
frontend/Dockerfile         # Frontend image
.dockerignore              # Exclude files
.env                       # Environment variables
```

---

## 🌐 Access URLs

```
Frontend:  http://localhost:3000
Backend:   http://localhost:8000
API Docs:  http://localhost:8000/docs
Health:    http://localhost:8000/health
```

---

## 🎯 Typical Workflow

```powershell
# 1. Make changes to code
# Edit files...

# 2. Rebuild and restart
docker-compose up --build -d

# 3. Check logs
docker-compose logs -f

# 4. Test
curl http://localhost:8000/health

# 5. Stop when done
docker-compose down
```

---

## 🚀 Production Deployment

```powershell
# Use production config
docker-compose -f docker-compose.production.yml up -d

# View logs
docker-compose -f docker-compose.production.yml logs -f

# Stop
docker-compose -f docker-compose.production.yml down
```

---

## 💡 Pro Tips

```powershell
# Follow logs for specific service
docker-compose logs -f backend | findstr "error"

# Execute Python in container
docker-compose exec backend python

# Copy file from container
docker cp house-price-backend:/app/models/model.pkl ./

# Copy file to container
docker cp ./model.pkl house-price-backend:/app/models/

# View environment variables
docker-compose exec backend env

# Check container IP
docker inspect house-price-backend | findstr IPAddress
```

---

## 🔐 Security Commands

```powershell
# Scan for vulnerabilities
docker scan house-price-backend

# View container user
docker-compose exec backend whoami

# Check running processes
docker-compose exec backend ps aux
```

---

## 📈 Performance

```powershell
# Real-time stats
docker stats

# Specific container
docker stats house-price-backend

# Limit resources (in docker-compose.yml)
deploy:
  resources:
    limits:
      cpus: '1.0'
      memory: 1G
```

---

## 🎓 Learn More

- Full Guide: [DOCKER_GUIDE.md](DOCKER_GUIDE.md)
- Official Docs: https://docs.docker.com/
- Compose Docs: https://docs.docker.com/compose/

---

**Quick Start:** `docker-compose up -d` → http://localhost:3000 🚀
