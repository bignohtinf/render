# Part 6: Final Project — Production AI Agent

> Hoàn thiện tất cả concepts từ Day 12

---

## 📋 Checklist

### Phase 1: Validate Locally ✅

```bash
# 1. Check production readiness
python check_production_ready.py

# Expected: 20/20 checks passed (100%)
```

### Phase 2: Test Endpoints Locally ✅

```bash
# 1. Start services
docker compose up

# 2. In another terminal, test endpoints
python test_local.py

# Expected: All endpoints respond correctly
```

### Phase 3: Test Rate Limiting

```bash
# Send 25 requests quickly
for i in {1..25}; do
  curl -X POST http://localhost:8000/ask \
    -H "X-API-Key: dev-key-change-me" \
    -H "Content-Type: application/json" \
    -d '{"question": "Test '$i'"}'
  echo ""
done

# Expected: First ~20 succeed, then 429 (Too Many Requests)
```

### Phase 4: Test Authentication

```bash
# Without API key (should fail)
curl -X POST http://localhost:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "Hello"}'

# Expected: 401 Unauthorized

# With API key (should work)
curl -X POST http://localhost:8000/ask \
  -H "X-API-Key: dev-key-change-me" \
  -H "Content-Type: application/json" \
  -d '{"question": "Hello"}'

# Expected: 200 OK with response
```

### Phase 5: Test Graceful Shutdown

```bash
# 1. Start services
docker compose up -d

# 2. Send a request in background
curl -X POST http://localhost:8000/ask \
  -H "X-API-Key: dev-key-change-me" \
  -H "Content-Type: application/json" \
  -d '{"question": "Long task"}' &

# 3. Immediately stop container
docker compose kill -s TERM agent

# 4. Check logs
docker compose logs agent

# Expected: See "graceful shutdown" message
```

### Phase 6: Deploy to Cloud

#### Option A: Railway

```bash
# 1. Install Railway CLI
npm i -g @railway/cli

# 2. Login
railway login

# 3. Initialize
railway init

# 4. Set environment variables
railway variables set AGENT_API_KEY=your-secret-key
railway variables set ENVIRONMENT=production

# 5. Deploy
railway up

# 6. Get URL
railway domain

# 7. Test
curl https://your-app.railway.app/health
```

#### Option B: Render

```bash
# 1. Push to GitHub
git push origin main

# 2. Go to render.com
# 3. New → Blueprint
# 4. Connect GitHub repo
# 5. Render reads render.yaml automatically
# 6. Set environment variables in dashboard
# 7. Deploy!

# 8. Test
curl https://your-app.onrender.com/health
```

---

## 📁 Project Structure

```
06-lab-complete/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI app
│   ├── config.py            # Config from env vars
│   ├── auth.py              # API key authentication
│   ├── rate_limiter.py      # Rate limiting
│   └── cost_guard.py        # Cost tracking
├── Dockerfile               # Multi-stage build
├── docker-compose.yml       # Full stack
├── requirements.txt         # Dependencies
├── .env.example             # Example env vars
├── .dockerignore            # Docker ignore
├── railway.toml             # Railway config
├── render.yaml              # Render config
├── check_production_ready.py # Validation script
└── test_local.py            # Local test script
```

---

## 🔑 Key Features

### ✅ Configuration Management
- All config from environment variables
- No hardcoded secrets
- `.env.example` for reference

### ✅ API Security
- API key authentication (X-API-Key header)
- Rate limiting (20 req/min per user)
- Cost guard ($5/day budget)

### ✅ Reliability
- `/health` endpoint (liveness probe)
- `/ready` endpoint (readiness probe)
- Graceful shutdown (SIGTERM handler)
- Structured JSON logging

### ✅ Scalability
- Stateless design (state in Redis)
- Load balancing with Nginx
- Multi-instance support

### ✅ Docker
- Multi-stage build (optimized image)
- Non-root user (security)
- Health check instruction
- Slim base image

---

## 🧪 Testing

### Local Testing

```bash
# 1. Start services
docker compose up

# 2. Run tests
python test_local.py

# 3. Check production readiness
python check_production_ready.py
```

### Production Testing

```bash
# After deploying to Railway/Render
python validate_deployment.py <public_url> <api_key>
```

---

## 📊 Endpoints

### Public Endpoints

```
GET  /              # Info
GET  /health        # Liveness probe
GET  /ready         # Readiness probe
POST /ask           # Main endpoint (requires API key)
```

### Protected Endpoints

```
GET  /metrics       # Metrics (requires API key)
```

---

## 🔐 Environment Variables

```bash
# Server
HOST=0.0.0.0
PORT=8000
ENVIRONMENT=production
DEBUG=false

# App
APP_NAME=Production AI Agent
APP_VERSION=1.0.0

# LLM
OPENAI_API_KEY=sk-...  # Optional, uses mock if not set
LLM_MODEL=gpt-4o-mini

# Security
AGENT_API_KEY=your-secret-key
JWT_SECRET=your-jwt-secret
ALLOWED_ORIGINS=*

# Rate Limiting
RATE_LIMIT_PER_MINUTE=20

# Budget
DAILY_BUDGET_USD=5.0

# Storage
REDIS_URL=redis://localhost:6379
```

---

## 📈 Validation Results

```
✅ Dockerfile exists
✅ docker-compose.yml exists
✅ .dockerignore exists
✅ .env.example exists
✅ requirements.txt exists
✅ railway.toml or render.yaml exists
✅ .env in .gitignore
✅ No hardcoded secrets in code
✅ /health endpoint defined
✅ /ready endpoint defined
✅ Authentication implemented
✅ Rate limiting implemented
✅ Graceful shutdown (SIGTERM)
✅ Structured logging (JSON)
✅ Multi-stage Dockerfile
✅ Non-root user
✅ HEALTHCHECK instruction
✅ Slim base image
✅ .dockerignore covers .env
✅ .dockerignore covers __pycache__

Result: 20/20 checks passed (100%)
🎉 PRODUCTION READY!
```

---

## 🚀 Next Steps

1. ✅ Validate locally with `check_production_ready.py`
2. ✅ Test endpoints with `test_local.py`
3. ✅ Deploy to Railway or Render
4. ✅ Test public URL
5. ✅ Fill out submission report

---

## 📚 Resources

- [12-Factor App](https://12factor.net/)
- [FastAPI Docs](https://fastapi.tiangolo.com/)
- [Docker Best Practices](https://docs.docker.com/develop/dev-best-practices/)
- [Railway Docs](https://docs.railway.app/)
- [Render Docs](https://render.com/docs)

---

**Status: ✅ Production Ready**
