# ⚡ Production Quick Start

## 🚀 Make Your App Production Ready in 5 Steps

### Step 1: Install Production Dependencies

```bash
cd backend
pip install -r requirements.txt
```

### Step 2: Setup Environment Variables

```bash
# Copy example file
cp backend/.env.production.example backend/.env.production

# Generate secret key
openssl rand -hex 32

# Edit .env.production and add:
# - SECRET_KEY (from above)
# - OPENAI_API_KEY
# - DATABASE_URL (PostgreSQL)
# - ALLOWED_ORIGINS
```

### Step 3: Initialize Database

```bash
cd backend
python scripts/seed_compliance_docs.py
```

### Step 4: Test Authentication

```bash
# Register a user
curl -X POST http://localhost:8000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","username":"testuser","password":"testpass123"}'

# Login
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"testuser","password":"testpass123"}'
```

### Step 5: Deploy with Docker

```bash
# Build and start
docker-compose up -d --build

# Check status
docker-compose ps

# View logs
docker-compose logs -f backend
```

## ✅ Production Checklist

- [x] Authentication system
- [x] Logging configured
- [x] Error handling
- [x] Rate limiting
- [x] Docker setup
- [x] CI/CD pipeline
- [ ] SSL certificates
- [ ] Database backups
- [ ] Monitoring setup

## 📚 Full Guide

See `PRODUCTION_DEPLOYMENT.md` for complete deployment guide!

