# 📦 LiveScore API Backend - Project Summary

## 🎯 What This Project Does

A production-ready Flask API that scrapes real-time football data from LiveScore.com:

- ⚽ **League Standings** - Complete tables with all teams
- 📅 **Fixtures** - Upcoming matches with dates/times
- ✅ **Results** - Recent match scores

Perfect for building football score tracking websites or apps!

---

## 📁 Project Structure

```
livescore-api-backend/
├── app.py                  # Main Flask application
├── requirements.txt        # Python dependencies
├── render.yaml            # Render.com deployment config
├── .gitignore             # Git ignore rules
├── README.md              # Main documentation
├── DEPLOYMENT.md          # Step-by-step deployment guide
├── API_EXAMPLES.md        # Code examples (JS, Python, PHP, etc.)
├── test_api.py            # Test script
└── PROJECT_INFO.md        # This file
```

---

## 🚀 Quick Start

### Option 1: Deploy to Render (Recommended)

1. Push to GitHub:
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/yourusername/livescore-api.git
   git push -u origin main
   ```

2. Go to [render.com](https://render.com)
3. Sign up with GitHub
4. New → Web Service → Connect repository
5. Deploy! (auto-configured via render.yaml)

**You'll get**: `https://your-app.onrender.com`

### Option 2: Run Locally

```bash
# Install dependencies
pip install -r requirements.txt

# Install Playwright
python -m playwright install chromium

# Run
python app.py
```

**Access at**: `http://localhost:5000`

---

## 📚 Documentation

1. **README.md** - Complete API documentation
2. **DEPLOYMENT.md** - Detailed deployment steps
3. **API_EXAMPLES.md** - Code examples for every language
4. **test_api.py** - Test script (run with `python test_api.py`)

---

## 🔗 API Endpoints

### `GET /`
API information and available endpoints

### `GET /api/leagues`
List of supported leagues

### `POST /api/standings`
Get league standings (20 teams)

### `POST /api/fixtures`
Get upcoming fixtures (5-10 matches)

### `POST /api/results`
Get recent results (5-10 matches)

---

## 🎨 Use Cases

### 1. Football Tracking Website
Display live standings, fixtures, and results for your favorite league

### 2. Mobile App Backend
Power a football scores mobile app

### 3. Data Analysis
Collect football data for statistics and predictions

### 4. Telegram/Discord Bot
Create a bot that sends match updates

---

## 💻 Integration Examples

### Node.js

```javascript
const { createProxyMiddleware } = require('http-proxy-middleware');

app.use('/api', createProxyMiddleware({
  target: 'https://your-app.onrender.com',
  changeOrigin: true
}));
```

### React

```javascript
const API_URL = '/api';  // Proxied

fetch(`${API_URL}/standings`, {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    url: 'https://www.livescore.com/...',
    league_name: 'Premier League'
  })
})
  .then(res => res.json())
  .then(data => console.log(data));
```

### Python

```python
import requests

response = requests.post('https://your-app.onrender.com/api/standings', json={
    'url': 'https://www.livescore.com/...',
    'league_name': 'Premier League'
})

standings = response.json()
```

---

## 🛠️ Technologies Used

- **Flask** - Web framework
- **Playwright** - Browser automation (scraping)
- **BeautifulSoup** - HTML parsing
- **Gunicorn** - Production server
- **Render.com** - Hosting platform

---

## 📊 Features

### ✅ What Works

- Complete league standings (all teams)
- Upcoming fixtures (5-10 matches)
- Recent results with scores (5-10 matches)
- Multiple leagues support
- CORS enabled
- Production-ready
- Auto-deployment from GitHub
- Free hosting on Render

### ⚠️ Limitations

- LiveScore only provides 5-10 matches in initial load
- Scraping takes 5-10 seconds per request
- Free tier has cold starts (first request after 15 min takes 30-60 sec)

---

## 💰 Hosting Costs

### Render Free Tier

- **Cost**: FREE
- **Hours**: 750/month (plenty!)
- **Perfect for**: Personal projects, portfolios, testing

### Render Starter

- **Cost**: $7/month
- **Benefits**: No cold starts, always on
- **Perfect for**: Production apps with consistent traffic

### Typical Usage

Your scraper will cost **$0/month** on free tier!

---

## 🔧 Configuration

### Environment Variables (Render Dashboard)

```
FLASK_ENV=production
ALLOWED_ORIGINS=https://yourdomain.com,https://www.yourdomain.com
```

### Update CORS

After deployment, set `ALLOWED_ORIGINS` to your domain(s):
- Dashboard → Environment → Add Variable
- Save and redeploy

---

## 🐛 Common Issues & Solutions

### 1. Build Fails
**Solution**: Check Render logs, ensure Playwright install includes `--with-deps`

### 2. CORS Errors
**Solution**: Update `ALLOWED_ORIGINS` or use Node.js proxy

### 3. Slow First Request
**Normal**: Cold start on free tier (30-60 seconds)

### 4. 500 Errors
**Solution**: Check Render logs for Python errors

---

## 📈 Performance

- **Cold Start**: 30-60 seconds (free tier only)
- **Scraping**: 5-10 seconds per request
- **Response Size**: 5-50 KB
- **Memory**: ~200 MB
- **CPU**: Low (spikes during scraping)

---

## 🔒 Security

- CORS configured (update ALLOWED_ORIGINS)
- No API keys required
- Rate limiting recommended for public APIs
- Monitor usage in Render dashboard

---

## 🚀 Deployment Checklist

- [ ] Push code to GitHub
- [ ] Create Render account
- [ ] Connect repository
- [ ] Wait for deployment (5-10 min)
- [ ] Test endpoints
- [ ] Update CORS settings
- [ ] Integrate with frontend
- [ ] Monitor performance

---

## 📞 Support

### If You Get Stuck:

1. **Check Render Logs**
   - Dashboard → Your Service → Logs

2. **Read Documentation**
   - README.md for API details
   - DEPLOYMENT.md for step-by-step guide
   - API_EXAMPLES.md for code samples

3. **Test Locally First**
   - Run `python app.py`
   - Test with `python test_api.py`

4. **Common Solutions**
   - Restart service in Render
   - Check environment variables
   - Verify CORS settings
   - Clear browser cache

---

## 🎓 Learning Resources

### Flask
- [Flask Documentation](https://flask.palletsprojects.com/)
- [Flask Quickstart](https://flask.palletsprojects.com/quickstart/)

### Playwright
- [Playwright Python](https://playwright.dev/python/)

### Render
- [Render Docs](https://render.com/docs)
- [Render Python Guide](https://render.com/docs/deploy-flask)

---

## 🔄 Updates & Maintenance

### Auto-Deploy on Push

Just push to GitHub:
```bash
git add .
git commit -m "Update scraper"
git push
```

Render auto-deploys in 5 minutes!

### Monitor Performance

Check Render dashboard:
- CPU/Memory usage
- Request count
- Response times
- Error logs

### Keep Service Warm (Optional)

Ping periodically to avoid cold starts:
```bash
# Cron job (every 10 minutes)
*/10 * * * * curl https://your-app.onrender.com/ > /dev/null
```

---

## 🎯 Next Steps

1. **Deploy** - Follow DEPLOYMENT.md
2. **Test** - Use test_api.py or Postman
3. **Integrate** - Connect to your frontend
4. **Monitor** - Check Render dashboard
5. **Optimize** - Add caching if needed

---

## 📄 License

MIT License - Free to use for personal or commercial projects!

---

## 🌟 Credits

Built with:
- Flask (Python web framework)
- Playwright (Browser automation)
- BeautifulSoup (HTML parsing)
- Render.com (Hosting)
- LiveScore.com (Data source)

---

**Ready to deploy?** Follow the steps in DEPLOYMENT.md!

**Need examples?** Check API_EXAMPLES.md!

**Good luck!** ⚽🚀

