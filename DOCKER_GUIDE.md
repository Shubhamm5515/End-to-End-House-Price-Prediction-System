# 🐳 Docker Usage Guide

## Complete Guide to Using Docker with Your Project

---

## 📋 Prerequisites

### Install Docker

**Windows:**
1. Download Docker Desktop: https://www.docker.com/products/docker-desktop
2. Install and restart computer
3. Verify installation:
```powershell
docker --version
docker-compose --version
```

**Expected Output:**
```
Docker version 24.0.0+
Docker Compose version v2.20.0+
```

---

## 🚀 Quick Start with Docker

### Option 1: Automated Deployment (Recommended)

```powershell
# One command to deploy everything!
.\deploy.ps1
```

This script will:
1. ✅ Check if .env exists (create if not)
2. ✅ Check if model exists (export if not)
3. ✅ Build Docker images
4. ✅ Start containers
5. ✅ Run health checks
6. ✅ Display access URLs

### Option 2: Manual Docker Commands

```powershell
# 1. Build images
docker-compose build

# 2. Start containers
docker-compose up -d

# 3. Check status
docker-compose ps

# 4. View logs
docker-compose logs -f

# 5. Stop containers
docker-compose down
```

---

## 🏗️ Docker Architecture

### Your Application Stack

```
┌─────────────────────────────────────────────────────┐
│                   Docker Host                        │
│                                                      │
│  ┌────────────────────┐    ┌────────────────────┐  │
│  │  Frontend          │    │  Backend           │  │
│  │  Container         │◄───┤  Container         │  │
│  │                    │    │                    │  │
│  │  nginx:alpine      │    │  python:3.10-slim  │  │
│  │  Port: 3000→80     │    │  Port: 8000        │  │
│  │                    │    │                    │  │
│  │  Files:            │    │  Files:            │  │
│  │  - index.html      │    │  - main.py         │  │
│  │  - app.js          │    │  - security.py     │  │
│  │  - styles.css      │    │  - monitoring.py   │  │
│  └────────────────────┘    └────────────────────┘  │
│           ↓                         ↓               │
│  ┌────────────────────────────────────────────┐    │
│  │         Shared Volume: ./models            │    │
│  │         Contains: model.pkl                │    │
│  └────────────────────────────────────────────┘    │
│                                                      │
│  ┌────────────────────────────────────────────┐    │
│  │         Network: app-network               │    │
│  │         Allows container communication     │    │
│  └────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────┘
```

---

## 📁 Docker Files Explained

### 1. docker-compose.yml

**Purpose:** Orchestrates multiple containers

```yaml
version: '3.8'

services:
  # Backend API Service
  backend:
    build: ./backend
    ports:
      - "8000:8000"      # Host:Container
    volumes:
      - ./models:/app/models  # Share model file
    environment:
      - PYTHONUNBUFFERED=1
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "python", "-c", "import requests; requests.get('http://localhost:8000/health')"]
      interval: 30s
      timeout: 10s
      retries: 3

  # Frontend UI Service
  frontend:
    build: ./frontend
    ports:
      - "3000:80"        # Host:Container
    depends_on:
      - backend          # Start after backend
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "wget", "--quiet", "--tries=1", "--spider", "http://localhost/"]
      interval: 30s
      timeout: 3s
      retries: 3

networks:
  app-network:
    driver: bridge

volumes:
  models:
```

**Key Concepts:**
- **services:** Defines containers to run
- **ports:** Maps host port to container port
- **volumes:** Shares files between host and container
- **networks:** Allows containers to communicate
- **healthcheck:** Monitors container health

---

### 2. backend/Dockerfile

**Purpose:** Builds backend container image

```dockerfile
# Base image
FROM python:3.10-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y gcc && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python packages
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY main.py .
RUN mkdir -p models

# Expose port
EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python -c "import requests; requests.get('http://localhost:8000/health')"

# Start application
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

**Build Process:**
1. Start with Python 3.10 base image
2. Install system dependencies (gcc for compiling)
3. Install Python packages
4. Copy application code
5. Configure health check
6. Define startup command

---

### 3. frontend/Dockerfile

**Purpose:** Builds frontend container image

```dockerfile
# Base image
FROM nginx:alpine

# Copy frontend files
COPY index.html /usr/share/nginx/html/
COPY styles.css /usr/share/nginx/html/
COPY app.js /usr/share/nginx/html/

# Copy nginx configuration
COPY nginx.conf /etc/nginx/conf.d/default.conf

# Expose port
EXPOSE 80

# Health check
HEALTHCHECK --interval=30s --timeout=3s \
    CMD wget --quiet --tries=1 --spider http://localhost/ || exit 1

# Start nginx
CMD ["nginx", "-g", "daemon off;"]
```

**Build Process:**
1. Start with Nginx Alpine (lightweight)
2. Copy HTML, CSS, JS files
3. Copy Nginx configuration
4. Configure health check
5. Start Nginx web server

---

## 🔧 Docker Commands Reference

### Basic Commands

```powershell
# Build images
docker-compose build

# Build without cache (fresh build)
docker-compose build --no-cache

# Start containers
docker-compose up

# Start in background (detached mode)
docker-compose up -d

# Stop containers
docker-compose down

# Stop and remove volumes
docker-compose down -v

# Restart containers
docker-compose restart

# View running containers
docker-compose ps

# View all containers (including stopped)
docker ps -a
```

### Logs & Debugging

```powershell
# View logs (all services)
docker-compose logs

# Follow logs (real-time)
docker-compose logs -f

# View logs for specific service
docker-compose logs backend
docker-compose logs frontend

# Last 100 lines
docker-compose logs --tail=100

# Logs with timestamps
docker-compose logs -t

# Execute command in running container
docker-compose exec backend bash
docker-compose exec frontend sh

# View container details
docker inspect house-price-backend
```

### Image Management

```powershell
# List images
docker images

# Remove image
docker rmi house-price-backend

# Remove unused images
docker image prune

# Remove all unused images
docker image prune -a

# Build specific service
docker-compose build backend

# Pull base images
docker-compose pull
```

### Container Management

```powershell
# Start specific service
docker-compose up backend

# Stop specific service
docker-compose stop backend

# Remove stopped containers
docker-compose rm

# Scale service (multiple instances)
docker-compose up --scale backend=3

# View resource usage
docker stats

# View container processes
docker-compose top
```

### Volume Management

```powershell
# List volumes
docker volume ls

# Inspect volume
docker volume inspect end-to-end-house-price-prediction-system_models

# Remove volume
docker volume rm end-to-end-house-price-prediction-system_models

# Remove unused volumes
docker volume prune
```

### Network Management

```powershell
# List networks
docker network ls

# Inspect network
docker network inspect end-to-end-house-price-prediction-system_app-network

# Remove network
docker network rm end-to-end-house-price-prediction-system_app-network

# Remove unused networks
docker network prune
```

---

## 🔍 Troubleshooting

### Problem 1: Port Already in Use

**Error:**
```
Error: bind: address already in use
```

**Solution:**
```powershell
# Option A: Stop existing containers
docker-compose down

# Option B: Find and kill process using port
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Option C: Change port in docker-compose.yml
ports:
  - "8001:8000"  # Use 8001 instead of 8000
```

---

### Problem 2: Container Won't Start

**Check logs:**
```powershell
docker-compose logs backend
```

**Common causes:**
- Missing model file → Run `python export_model.py`
- Missing dependencies → Rebuild: `docker-compose build --no-cache`
- Port conflict → Change port in docker-compose.yml
- Syntax error → Check Dockerfile

**Solution:**
```powershell
# Rebuild from scratch
docker-compose down -v
docker-compose build --no-cache
docker-compose up -d
```

---

### Problem 3: Model Not Found

**Error:**
```
Model file not found. Using mock mode.
```

**Solution:**
```powershell
# Export model
python export_model.py

# Verify model exists
dir models\model.pkl

# Restart containers
docker-compose restart backend
```

---

### Problem 4: Cannot Connect to Backend

**Check health:**
```powershell
curl http://localhost:8000/health
```

**Solution:**
```powershell
# Check if container is running
docker-compose ps

# Check logs
docker-compose logs backend

# Restart backend
docker-compose restart backend

# Access container
docker-compose exec backend bash
curl http://localhost:8000/health
```

---

### Problem 5: Frontend Shows Error

**Check browser console:**
- F12 → Console tab
- Look for CORS errors or network errors

**Solution:**
```powershell
# Check if backend is accessible
curl http://localhost:8000/health

# Update CORS in .env
CORS_ORIGINS=http://localhost:3000

# Restart
docker-compose restart
```

---

### Problem 6: Slow Build Times

**Solution:**
```powershell
# Use BuildKit for faster builds
$env:DOCKER_BUILDKIT=1
docker-compose build

# Or in docker-compose.yml, add:
# DOCKER_BUILDKIT=1 docker-compose build
```

---

### Problem 7: Out of Disk Space

**Check disk usage:**
```powershell
docker system df
```

**Clean up:**
```powershell
# Remove stopped containers
docker container prune

# Remove unused images
docker image prune -a

# Remove unused volumes
docker volume prune

# Remove everything unused
docker system prune -a --volumes
```

---

## 📊 Monitoring Containers

### Health Checks

```powershell
# Check container health
docker-compose ps

# Expected output:
# NAME                    STATUS
# house-price-backend     Up (healthy)
# house-price-frontend    Up (healthy)

# Manual health check
curl http://localhost:8000/health
curl http://localhost:3000
```

### Resource Usage

```powershell
# Real-time stats
docker stats

# Output shows:
# - CPU usage
# - Memory usage
# - Network I/O
# - Block I/O

# Specific container
docker stats house-price-backend
```

### Container Logs

```powershell
# Follow logs
docker-compose logs -f

# Filter by service
docker-compose logs -f backend

# Search logs
docker-compose logs | findstr "error"
docker-compose logs | findstr "prediction"
```

---

## 🚀 Advanced Usage

### Production Deployment

**Use production docker-compose:**
```powershell
docker-compose -f docker-compose.production.yml up -d
```

**Features:**
- Resource limits
- Restart policies
- Health checks
- Logging configuration

### Environment Variables

**Create .env file:**
```env
API_KEY=your-secret-key
LOG_LEVEL=INFO
CORS_ORIGINS=https://yourdomain.com
```

**Use in docker-compose.yml:**
```yaml
services:
  backend:
    env_file:
      - .env
```

### Multi-Stage Builds

**Optimize Dockerfile:**
```dockerfile
# Build stage
FROM python:3.10 as builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --user -r requirements.txt

# Runtime stage
FROM python:3.10-slim
WORKDIR /app
COPY --from=builder /root/.local /root/.local
COPY . .
CMD ["uvicorn", "main:app", "--host", "0.0.0.0"]
```

### Docker Compose Override

**Create docker-compose.override.yml:**
```yaml
version: '3.8'
services:
  backend:
    volumes:
      - ./backend:/app  # Live code reload
    environment:
      - DEBUG=true
```

---

## 🔐 Security Best Practices

### 1. Don't Run as Root

**In Dockerfile:**
```dockerfile
RUN useradd -m appuser
USER appuser
```

### 2. Use Specific Image Tags

**Bad:**
```dockerfile
FROM python:latest
```

**Good:**
```dockerfile
FROM python:3.10-slim
```

### 3. Scan for Vulnerabilities

```powershell
docker scan house-price-backend
```

### 4. Use Secrets

**Don't:**
```yaml
environment:
  - API_KEY=hardcoded-key
```

**Do:**
```yaml
secrets:
  - api_key
```

### 5. Limit Resources

```yaml
deploy:
  resources:
    limits:
      cpus: '1.0'
      memory: 1G
```

---

## 📈 Performance Optimization

### 1. Layer Caching

**Optimize Dockerfile order:**
```dockerfile
# Copy requirements first (changes less often)
COPY requirements.txt .
RUN pip install -r requirements.txt

# Copy code last (changes more often)
COPY . .
```

### 2. Multi-Stage Builds

Reduce final image size by 50%+

### 3. Use .dockerignore

**Create .dockerignore:**
```
venv/
venv310/
__pycache__/
*.pyc
.git/
.vscode/
*.md
tests/
```

### 4. Minimize Layers

**Bad:**
```dockerfile
RUN apt-get update
RUN apt-get install -y gcc
RUN rm -rf /var/lib/apt/lists/*
```

**Good:**
```dockerfile
RUN apt-get update && \
    apt-get install -y gcc && \
    rm -rf /var/lib/apt/lists/*
```

---

## 🎯 Common Workflows

### Development Workflow

```powershell
# 1. Make code changes
# Edit backend/main.py

# 2. Rebuild and restart
docker-compose up --build -d

# 3. View logs
docker-compose logs -f backend

# 4. Test changes
curl http://localhost:8000/health
```

### Testing Workflow

```powershell
# 1. Run tests in container
docker-compose exec backend pytest

# 2. Or run test container
docker-compose run --rm backend pytest

# 3. View coverage
docker-compose exec backend pytest --cov
```

### Deployment Workflow

```powershell
# 1. Build production images
docker-compose -f docker-compose.production.yml build

# 2. Tag images
docker tag house-price-backend:latest myregistry/house-price-backend:v1.0

# 3. Push to registry
docker push myregistry/house-price-backend:v1.0

# 4. Deploy on server
docker-compose -f docker-compose.production.yml up -d
```

---

## 📚 Quick Reference

### Essential Commands

| Task | Command |
|------|---------|
| **Build** | `docker-compose build` |
| **Start** | `docker-compose up -d` |
| **Stop** | `docker-compose down` |
| **Logs** | `docker-compose logs -f` |
| **Status** | `docker-compose ps` |
| **Restart** | `docker-compose restart` |
| **Shell** | `docker-compose exec backend bash` |
| **Clean** | `docker system prune -a` |

### URLs

| Service | URL |
|---------|-----|
| **Frontend** | http://localhost:3000 |
| **Backend** | http://localhost:8000 |
| **API Docs** | http://localhost:8000/docs |
| **Health** | http://localhost:8000/health |

---

## 🎓 Learning Resources

### Docker Documentation
- Official Docs: https://docs.docker.com/
- Docker Compose: https://docs.docker.com/compose/
- Best Practices: https://docs.docker.com/develop/dev-best-practices/

### Your Project Files
- `docker-compose.yml` - Service orchestration
- `backend/Dockerfile` - Backend image
- `frontend/Dockerfile` - Frontend image
- `.dockerignore` - Exclude files from build

---

## ✅ Success Checklist

You've mastered Docker when you can:

- [ ] Build images with `docker-compose build`
- [ ] Start containers with `docker-compose up -d`
- [ ] View logs with `docker-compose logs -f`
- [ ] Check health with `docker-compose ps`
- [ ] Stop containers with `docker-compose down`
- [ ] Debug with `docker-compose exec backend bash`
- [ ] Understand docker-compose.yml structure
- [ ] Troubleshoot common issues
- [ ] Monitor resource usage
- [ ] Deploy to production

---

**You're now a Docker expert for this project!** 🐳🚀

**Quick Start:** Run `docker-compose up -d` and access http://localhost:3000
