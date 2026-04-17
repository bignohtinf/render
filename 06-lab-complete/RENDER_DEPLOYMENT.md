# 🚀 Render Deployment Guide

> Hướng dẫn deploy AI Agent lên Render

---

## ✅ Pre-deployment Checklist

- [ ] Code committed to GitHub
- [ ] `render.yaml` exists in root
- [ ] `Dockerfile` is production-ready
- [ ] All secrets in `.env.example` (not in code)
- [ ] `check_production_ready.py` passes 100%

---

## 📋 Step-by-Step Deployment

### Step 1: Prepare GitHub Repository

```bash
# 1. Initialize git (if not already)
git init

# 2. Add all files
git add .

# 3. Commit
git commit -m "Day 12 Lab: Production AI Agent"

# 4. Create GitHub repo and push
git remote add origin https://github.com/YOUR_USERNAME/ai-agent.git
git branch -M main
git push -u origin main
```

### Step 2: Create Render Account

1. Go to [render.com](https://render.com)
2. Sign up with GitHub
3. Authorize Render to access your repositories

### Step 3: Deploy with Blueprint

1. Go to Render Dashboard
2. Click **New** → **Blueprint**
3. Select your GitHub repository
4. Render automatically reads `render.yaml`
5. Click **Deploy**

### Step 4: Configure Environment Variables

After deployment starts, go to **Environment** tab:

#### Required Variables (set manually):

```
AGENT_API_KEY = [your-secret-key]
JWT_SECRET = [your-jwt-secret]
OPENAI_API_KEY = [your-openai-key] (optional)
```

#### Auto-generated Variables:

Render automatically generates:
- `AGENT_API_KEY` (if `generateValue: true`)
- `JWT_SECRET` (if `generateValue: true`)

### Step 5: Monitor Deployment

1. Go to **Logs** tab
2. Watch for startup messages
3. Should see: `Application startup complete`

### Step 6: Test Public URL

Once deployed, you'll get a URL like:
```
https://ai-agent-production.onrender.com
```

Test it:

```bash
# Health check
curl https://ai-agent-production.onrender.com/health

# Expected response:
# {"status":"ok","version":"1.0.0",...}

# Test with API key
curl -X POST https://ai-agent-production.onrender.com/ask \
  -H "X-API-Key: YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"question": "Hello"}'

# Expected response:
# {"question":"Hello","answer":"...","model":"gpt-4o-mini",...}
```

---

## 🔧 Configuration Details

### render.yaml Breakdown

```yaml
services:
  - type: web                    # Web service
    name: ai-agent-production    # Service name
    runtime: docker              # Use Docker
    region: singapore            # Region (change if needed)
    plan: starter                # Free tier
    healthCheckPath: /health     # Health check endpoint
    autoDeploy: true             # Auto-deploy on push
    
    envVars:                      # Environment variables
      - key: ENVIRONMENT
        value: production
      - key: AGENT_API_KEY
        generateValue: true       # Render generates random value
```

### Environment Variables

| Variable | Value | Notes |
|----------|-------|-------|
| `ENVIRONMENT` | `production` | Production mode |
| `DEBUG` | `false` | Disable debug mode |
| `AGENT_API_KEY` | Auto-generated | API key for authentication |
| `JWT_SECRET` | Auto-generated | JWT secret |
| `RATE_LIMIT_PER_MINUTE` | `20` | Rate limit |
| `DAILY_BUDGET_USD` | `5.0` | Daily budget |
| `OPENAI_API_KEY` | Your key | Optional, for real LLM |

---

## 🐛 Troubleshooting

### Issue: Deployment fails

**Check logs:**
```
Render Dashboard → Logs → View full logs
```

**Common causes:**
- Missing `render.yaml`
- Dockerfile syntax error
- Missing dependencies in `requirements.txt`

**Solution:**
```bash
# Test locally first
docker build -t ai-agent .
docker run -p 8000:8000 ai-agent

# Fix issues, then push to GitHub
git add .
git commit -m "Fix deployment"
git push
```

### Issue: Health check fails

**Check:**
```bash
curl https://your-app.onrender.com/health
```

**Common causes:**
- App not started yet (wait 1-2 minutes)
- Port not 8000
- Health endpoint not implemented

**Solution:**
- Wait for app to start
- Check `PORT` environment variable
- Verify `/health` endpoint in code

### Issue: API key not working

**Check:**
```bash
curl -X POST https://your-app.onrender.com/ask \
  -H "X-API-Key: YOUR_KEY" \
  -H "Content-Type: application/json" \
  -d '{"question": "test"}'
```

**Common causes:**
- Wrong API key
- API key not set in environment
- Header name wrong (should be `X-API-Key`)

**Solution:**
- Copy API key from Render dashboard
- Verify header name is exactly `X-API-Key`
- Check environment variables are set

### Issue: Rate limiting too strict

**Adjust in Render dashboard:**
1. Go to **Environment**
2. Change `RATE_LIMIT_PER_MINUTE` to higher value
3. Click **Save**
4. Service auto-restarts

---

## 📊 Monitoring

### View Logs

```
Render Dashboard → Logs
```

### View Metrics

```
Render Dashboard → Metrics
```

### View Environment Variables

```
Render Dashboard → Environment
```

---

## 🔐 Security Best Practices

### ✅ Do's

- [ ] Use strong API keys (20+ characters)
- [ ] Rotate keys regularly
- [ ] Use HTTPS only (Render provides free SSL)
- [ ] Set `ENVIRONMENT=production`
- [ ] Set `DEBUG=false`
- [ ] Use `generateValue: true` for secrets

### ❌ Don'ts

- [ ] Don't commit `.env` file
- [ ] Don't hardcode secrets in code
- [ ] Don't use weak API keys
- [ ] Don't set `DEBUG=true` in production
- [ ] Don't expose secrets in logs

---

## 🚀 Advanced Configuration

### Custom Domain

1. Go to **Settings** → **Custom Domain**
2. Add your domain
3. Update DNS records (Render provides instructions)

### Auto-scaling

Render starter plan doesn't support auto-scaling. Upgrade to paid plan for:
- Multiple instances
- Load balancing
- Auto-scaling

### Environment-specific Configs

Create multiple `render.yaml` files:

```
render-staging.yaml
render-production.yaml
```

Then deploy specific config:
```
Render Dashboard → Settings → Render YAML Path
```

---

## 📈 Performance Tips

### Optimize Image Size

Current Dockerfile uses:
- `python:3.11-slim` (minimal base)
- Multi-stage build (removes builder)
- Non-root user (security)

Result: ~350 MB image

### Optimize Startup Time

- Health check starts after 15s
- App should be ready in < 30s
- Check logs for slow startup

### Monitor Resource Usage

```
Render Dashboard → Metrics
```

Watch for:
- CPU usage
- Memory usage
- Request latency

---

## 🔄 Continuous Deployment

### Auto-deploy on Push

`render.yaml` has `autoDeploy: true`, so:

1. Push to GitHub
2. Render automatically detects changes
3. Rebuilds and deploys
4. No manual action needed

### Manual Redeploy

```
Render Dashboard → Manual Deploy
```

---

## 📝 Deployment Checklist

- [ ] GitHub repo created and pushed
- [ ] `render.yaml` in root directory
- [ ] Render account created
- [ ] Blueprint deployed
- [ ] Environment variables set
- [ ] Health check passes
- [ ] API key works
- [ ] Rate limiting works
- [ ] Public URL accessible
- [ ] Logs show no errors

---

## 🎉 Success!

If you see:

```
✅ Health check passed
✅ Service is live
✅ https://your-app.onrender.com/health returns 200
```

**Congratulations! Your AI Agent is deployed to production! 🚀**

---

## 📚 Resources

- [Render Docs](https://render.com/docs)
- [Docker Docs](https://docs.docker.com/)
- [FastAPI Deployment](https://fastapi.tiangolo.com/deployment/)
- [12-Factor App](https://12factor.net/)

---

## 💬 Support

If you encounter issues:

1. Check Render logs
2. Review this guide
3. Check FastAPI docs
4. Ask in course forum

---

**Happy Deploying! 🚀**
