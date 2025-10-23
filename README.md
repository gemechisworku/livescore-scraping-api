# ⚽ LiveScore Scraper API

A Flask-based REST API that scrapes football (soccer) data from LiveScore.com, including standings, fixtures, and results.

## 🚀 Features

- ✅ Scrape league standings
- ✅ Get upcoming fixtures
- ✅ Get match results
- ✅ Support for multiple leagues
- ✅ Real-time data from LiveScore.com
- ✅ RESTful API endpoints
- ✅ CORS enabled

## 📋 API Endpoints

### `GET /`
Home endpoint with API information

### `GET /api/leagues`
Get list of available leagues

**Response:**
```json
{
  "success": true,
  "leagues": [
    {
      "id": "ethiopia-premier",
      "name": "Ethiopia Premier League",
      "country": "Ethiopia",
      "standings_url": "...",
      "fixtures_url": "...",
      "results_url": "..."
    }
  ],
  "count": 3
}
```

### `POST /api/standings`
Scrape league standings

**Request:**
```json
{
  "url": "https://www.livescore.com/en/football/ethiopia/premier-league/standings/",
  "league_name": "Ethiopia Premier League"
}
```

**Response:**
```json
{
  "success": true,
  "data": [
    {
      "position": 1,
      "team": "Team Name",
      "played": 10,
      "wins": 7,
      "draws": 2,
      "losses": 1,
      "goals_for": 20,
      "goals_against": 8,
      "goal_diff": 12,
      "points": 23
    }
  ],
  "league_name": "Ethiopia Premier League",
  "count": 20
}
```

### `POST /api/fixtures`
Scrape upcoming fixtures

**Request:**
```json
{
  "url": "https://www.livescore.com/en/football/ethiopia/premier-league/fixtures/",
  "league_name": "Ethiopia Premier League"
}
```

**Response:**
```json
{
  "success": true,
  "data": [
    {
      "match_id": "1676460",
      "home_team": "Team A",
      "away_team": "Team B",
      "home_score": "-",
      "away_score": "-",
      "date": "23/10/2025",
      "time": "12:00",
      "status": "UPCOMING"
    }
  ],
  "league_name": "Ethiopia Premier League",
  "count": 5
}
```

### `POST /api/results`
Scrape match results

**Request:**
```json
{
  "url": "https://www.livescore.com/en/football/ethiopia/premier-league/results/",
  "league_name": "Ethiopia Premier League"
}
```

**Response:**
```json
{
  "success": true,
  "data": [
    {
      "match_id": "1676458",
      "home_team": "Team A",
      "away_team": "Team B",
      "home_score": "3",
      "away_score": "1",
      "date": "20/10/2025",
      "time": "FT",
      "status": "FINISHED"
    }
  ],
  "league_name": "Ethiopia Premier League",
  "count": 5
}
```

## 🚀 Deploy to Render.com (FREE)

### Option 1: Deploy via Web Dashboard

1. Go to [render.com](https://render.com)
2. Sign up with GitHub
3. Click **New** → **Web Service**
4. Connect this repository
5. Render will auto-detect the configuration from `render.yaml`
6. Click **Create Web Service**
7. Wait 5-10 minutes for deployment
8. Your API will be live at: `https://your-app.onrender.com`

### Option 2: Deploy via render.yaml

1. Push this code to GitHub
2. In Render dashboard, click **New** → **Blueprint**
3. Connect your repository
4. Render will read `render.yaml` and deploy automatically

## 🔧 Configuration

### Environment Variables

Update these in Render dashboard:

- `FLASK_ENV`: Set to `production` for deployment
- `ALLOWED_ORIGINS`: Comma-separated list of allowed domains
  - Example: `https://yourdomain.com,https://www.yourdomain.com`
  - Use `*` to allow all origins (not recommended for production)

### Update CORS

After deployment, update `ALLOWED_ORIGINS` environment variable in Render:

```
ALLOWED_ORIGINS=https://yourdomain.com,https://www.yourdomain.com
```

## 💻 Local Development

### Prerequisites

- Python 3.11+
- pip

### Installation

```bash
# Install dependencies
pip install -r requirements.txt

# Install Playwright browsers
python -m playwright install chromium

# Run the server
python app.py
```

The API will be available at `http://localhost:5000`

### Test Endpoints

```bash
# Test home endpoint
curl http://localhost:5000/

# Test leagues endpoint
curl http://localhost:5000/api/leagues

# Test standings endpoint
curl -X POST http://localhost:5000/api/standings \
  -H "Content-Type: application/json" \
  -d '{"url":"https://www.livescore.com/en/football/ethiopia/premier-league/standings/","league_name":"Ethiopia Premier League"}'
```

## 🔗 Use with Your Frontend

### From Node.js (Proxy - Recommended)

```javascript
const { createProxyMiddleware } = require('http-proxy-middleware');

app.use('/api', createProxyMiddleware({
  target: 'https://your-app.onrender.com',
  changeOrigin: true
}));
```

### From React (Direct)

```javascript
const API_URL = 'https://your-app.onrender.com/api';

fetch(`${API_URL}/leagues`)
  .then(res => res.json())
  .then(data => console.log(data));
```

## 📊 Performance

- **Cold Start**: 5-10 seconds (free tier)
- **Scraping Time**: 5-10 seconds per request
- **Rate Limit**: Consider adding caching to reduce load

## ⚠️ Important Notes

### LiveScore Data Limitations

- LiveScore only provides limited matches in initial page load (typically 5-10)
- Complete standings are available
- This is LiveScore's design, not a limitation of the scraper

### Free Tier Limitations

- **Render Free Tier**:
  - Service spins down after 15 minutes of inactivity
  - First request after inactivity takes 30-60 seconds (cold start)
  - 750 hours/month (more than enough)

## 🐛 Troubleshooting

### Build Failed on Render

**Issue**: Playwright installation fails

**Solution**: Make sure `render.yaml` includes:
```yaml
buildCommand: "pip install -r requirements.txt && python -m playwright install chromium --with-deps"
```

### CORS Errors

**Issue**: Browser blocks requests

**Solutions**:
1. Use Node.js proxy (recommended)
2. Update `ALLOWED_ORIGINS` environment variable in Render
3. Set to `*` for testing (not recommended for production)

### Slow Response Times

**Issue**: Requests take 30+ seconds

**Normal Behavior**: First request after inactivity includes:
- Cold start (30-60 seconds on free tier)
- Scraping time (5-10 seconds)

**Solutions**:
- Upgrade to paid tier ($7/month) for no cold starts
- Implement caching on frontend
- Keep service warm with periodic health checks

### 500 Errors

**Issue**: Internal server error

**Solution**: Check Render logs:
1. Go to Render dashboard
2. Click on your service
3. Go to "Logs" tab
4. Look for Python errors

## 📈 Upgrading

### To Paid Tier ($7/month)

Benefits:
- ✅ No cold starts
- ✅ Faster performance
- ✅ More resources
- ✅ Better reliability

## 📝 License

MIT License - feel free to use for personal or commercial projects

## 🤝 Support

For issues or questions:
1. Check Render logs for errors
2. Test endpoints locally first
3. Verify LiveScore.com is accessible

## 🎯 Next Steps

1. Deploy to Render
2. Get your API URL
3. Update your frontend to use the new URL
4. Add caching if needed
5. Monitor usage in Render dashboard

---

**Happy scraping!** ⚽🚀

