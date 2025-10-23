# 🚀 Deployment Guide

## Quick Deploy to Render.com (5 Minutes)

### Step 1: Push to GitHub

```bash
cd livescore-api-backend

# Initialize git
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit - LiveScore API"

# Create repository on GitHub, then:
git remote add origin https://github.com/gemechisworku/livescore-scraping-api.git
git branch -M main
git push -u origin main
```

### Step 2: Deploy on Render

1. Go to [render.com](https://render.com)
2. Click **Sign Up** → Sign up with GitHub
3. Click **New** → **Web Service**
4. Click **Connect Account** → Authorize Render
5. Find your `livescore-api` repository
6. Click **Connect**

### Step 3: Configure (Auto-configured!)

Render will automatically:
- ✅ Detect `render.yaml`
- ✅ Set Python version to 3.11
- ✅ Install all dependencies
- ✅ Install Playwright + Chromium
- ✅ Start with Gunicorn

**You don't need to configure anything!**

Just click **Create Web Service**

### Step 4: Wait for Deployment

- Build takes 5-10 minutes
- Watch the logs in real-time
- When you see "Your service is live", you're done!

### Step 5: Get Your URL

Your API will be available at:
```
https://livescore-api-XXXX.onrender.com
```

Copy this URL - you'll need it for your frontend!

---

## Test Your Deployment

### Test in Browser

Visit:
```
https://your-app.onrender.com/
```

You should see:
```json
{
  "name": "LiveScore Scraper API",
  "version": "1.0.0",
  "endpoints": {...}
}
```

### Test with cURL

```bash
# Test leagues endpoint
curl https://your-app.onrender.com/api/leagues

# Test standings
curl -X POST https://your-app.onrender.com/api/standings \
  -H "Content-Type: application/json" \
  -d '{"url":"https://www.livescore.com/en/football/ethiopia/premier-league/standings/","league_name":"Ethiopia Premier League"}'
```

---

## Configure CORS for Your Domain

After deployment, update environment variables:

1. In Render dashboard, click your service
2. Go to **Environment** tab
3. Update `ALLOWED_ORIGINS`:
   ```
   ALLOWED_ORIGINS=https://yourdomain.com,https://www.yourdomain.com
   ```
4. Click **Save Changes**
5. Service will automatically redeploy

---

## Connect to Your Node.js Frontend

### Update Your Node.js Server

```javascript
// server.js
const express = require('express');
const { createProxyMiddleware } = require('http-proxy-middleware');

const app = express();

// Proxy API calls to Render backend
app.use('/api', createProxyMiddleware({
  target: 'https://your-app.onrender.com',
  changeOrigin: true,
  onError: (err, req, res) => {
    console.error('Proxy error:', err);
    res.status(502).json({ error: 'Backend unavailable' });
  }
}));

// Your other routes...
app.listen(3000);
```

### Update Your React App

```javascript
// Use relative URL (will be proxied by Node.js)
const API_URL = '/api';

// Or use direct URL
const API_URL = 'https://your-app.onrender.com/api';
```

---

## Alternative: Deploy to Railway.app

Railway is another great option:

1. Go to [railway.app](https://railway.app)
2. Sign up with GitHub
3. **New Project** → **Deploy from GitHub**
4. Select your repository
5. Railway auto-detects Python and deploys!

Get your URL: `https://your-app.up.railway.app`

---

## Monitoring & Maintenance

### Check Logs

In Render dashboard:
1. Click your service
2. Go to **Logs** tab
3. View real-time logs

### Monitor Usage

Go to **Metrics** tab to see:
- CPU usage
- Memory usage
- Request count
- Response times

### Update Code

Just push to GitHub:
```bash
git add .
git commit -m "Update scraper"
git push
```

Render automatically deploys! (takes ~5 minutes)

---

## Troubleshooting

### Build Fails

**Check logs** for specific error. Common issues:

1. **Playwright installation fails**
   - Solution: Ensure `--with-deps` flag in `render.yaml`

2. **Python version mismatch**
   - Solution: Specify Python 3.11 in `render.yaml`

3. **Missing dependencies**
   - Solution: Check `requirements.txt`

### Runtime Errors

**Check logs** in Render dashboard:

1. **Port binding error**
   - Render sets `PORT` env var automatically
   - App uses `os.getenv('PORT')`

2. **Chromium not found**
   - Ensure Playwright install includes `--with-deps`

3. **Import errors**
   - Check all dependencies in `requirements.txt`

### Performance Issues

**Cold starts** (free tier):
- First request after 15 min takes 30-60 seconds
- Subsequent requests are fast (5-10 seconds)

**Solutions**:
- Upgrade to Starter ($7/month) - no cold starts
- Keep service warm with periodic pings
- Add caching on frontend

---

## Cost Estimate

### Render Free Tier

- **Cost**: FREE
- **Hours**: 750/month
- **Cold starts**: After 15 min inactivity
- **Good for**: Personal projects, testing

### Render Starter ($7/month)

- **Cost**: $7/month
- **Hours**: Unlimited
- **No cold starts**: Always on
- **Good for**: Production apps

### Typical Usage

For your scraper:
- **CPU**: Low (only during scraping)
- **Memory**: ~200-300 MB
- **Requests**: ~100-1000/day
- **Estimate**: FREE tier is sufficient!

---

## Security Best Practices

### 1. Update CORS

Don't use `*` in production:
```
ALLOWED_ORIGINS=https://yourdomain.com
```

### 2. Add Rate Limiting

Consider adding rate limiting if API is public:
```python
from flask_limiter import Limiter

limiter = Limiter(app, key_func=lambda: request.remote_addr)

@app.route('/api/standings', methods=['POST'])
@limiter.limit("10 per minute")
def get_standings():
    # ...
```

### 3. Monitor Usage

Check Render metrics regularly to detect abuse.

---

## Next Steps

1. ✅ Deploy to Render
2. ✅ Get your API URL
3. ✅ Test all endpoints
4. ✅ Update CORS settings
5. ✅ Connect to your frontend
6. ✅ Monitor performance

---

**Your API is now live and ready to use!** 🎉

Need help? Check the logs first, then consult the README.md for more details.

