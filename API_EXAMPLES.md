# 📚 API Usage Examples

## cURL Examples

### Get Available Leagues

```bash
curl https://your-app.onrender.com/api/leagues
```

**Response:**
```json
{
  "success": true,
  "leagues": [
    {
      "id": "ethiopia-premier",
      "name": "Ethiopia Premier League",
      "country": "Ethiopia",
      "standings_url": "https://www.livescore.com/en/football/ethiopia/premier-league/standings/",
      "fixtures_url": "https://www.livescore.com/en/football/ethiopia/premier-league/fixtures/",
      "results_url": "https://www.livescore.com/en/football/ethiopia/premier-league/results/"
    }
  ]
}
```

### Get Standings

```bash
curl -X POST https://your-app.onrender.com/api/standings \
  -H "Content-Type: application/json" \
  -d '{
    "url": "https://www.livescore.com/en/football/ethiopia/premier-league/standings/",
    "league_name": "Ethiopia Premier League"
  }'
```

### Get Fixtures

```bash
curl -X POST https://your-app.onrender.com/api/fixtures \
  -H "Content-Type: application/json" \
  -d '{
    "url": "https://www.livescore.com/en/football/ethiopia/premier-league/fixtures/",
    "league_name": "Ethiopia Premier League"
  }'
```

### Get Results

```bash
curl -X POST https://your-app.onrender.com/api/results \
  -H "Content-Type: application/json" \
  -d '{
    "url": "https://www.livescore.com/en/football/ethiopia/premier-league/results/",
    "league_name": "Ethiopia Premier League"
  }'
```

---

## JavaScript Examples

### Using Fetch API

```javascript
// Get leagues
fetch('https://your-app.onrender.com/api/leagues')
  .then(res => res.json())
  .then(data => console.log(data));

// Get standings
fetch('https://your-app.onrender.com/api/standings', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json'
  },
  body: JSON.stringify({
    url: 'https://www.livescore.com/en/football/ethiopia/premier-league/standings/',
    league_name: 'Ethiopia Premier League'
  })
})
  .then(res => res.json())
  .then(data => console.log(data));
```

### Using Axios

```javascript
const axios = require('axios');

const API_URL = 'https://your-app.onrender.com/api';

// Get leagues
async function getLeagues() {
  const response = await axios.get(`${API_URL}/leagues`);
  return response.data;
}

// Get standings
async function getStandings(url, leagueName) {
  const response = await axios.post(`${API_URL}/standings`, {
    url: url,
    league_name: leagueName
  });
  return response.data;
}

// Usage
getLeagues().then(leagues => console.log(leagues));

getStandings(
  'https://www.livescore.com/en/football/ethiopia/premier-league/standings/',
  'Ethiopia Premier League'
).then(standings => console.log(standings));
```

---

## Python Examples

### Using Requests Library

```python
import requests

API_URL = 'https://your-app.onrender.com/api'

# Get leagues
response = requests.get(f'{API_URL}/leagues')
leagues = response.json()
print(leagues)

# Get standings
payload = {
    'url': 'https://www.livescore.com/en/football/ethiopia/premier-league/standings/',
    'league_name': 'Ethiopia Premier League'
}
response = requests.post(f'{API_URL}/standings', json=payload)
standings = response.json()
print(standings)

# Get fixtures
payload = {
    'url': 'https://www.livescore.com/en/football/ethiopia/premier-league/fixtures/',
    'league_name': 'Ethiopia Premier League'
}
response = requests.post(f'{API_URL}/fixtures', json=payload)
fixtures = response.json()
print(fixtures)
```

---

## Node.js Express Proxy

### Complete Example

```javascript
const express = require('express');
const { createProxyMiddleware } = require('http-proxy-middleware');

const app = express();

// Proxy all /api requests to Render backend
app.use('/api', createProxyMiddleware({
  target: 'https://your-app.onrender.com',
  changeOrigin: true,
  onProxyReq: (proxyReq, req, res) => {
    console.log(`[${new Date().toISOString()}] Proxying: ${req.method} ${req.path}`);
  },
  onProxyRes: (proxyRes, req, res) => {
    console.log(`[${new Date().toISOString()}] Response: ${proxyRes.statusCode}`);
  },
  onError: (err, req, res) => {
    console.error('Proxy error:', err);
    res.status(502).json({
      success: false,
      error: 'Backend service unavailable'
    });
  }
}));

// Your other routes
app.get('/', (req, res) => {
  res.send('Frontend running');
});

app.listen(3000, () => {
  console.log('Server running on port 3000');
  console.log('API proxied to: https://your-app.onrender.com');
});
```

### Usage from Frontend

```javascript
// Now you can use relative URLs in your frontend
const API_URL = '/api';  // Proxied through Node.js

fetch(`${API_URL}/leagues`)
  .then(res => res.json())
  .then(data => console.log(data));
```

---

## React Integration

### Complete React Component

```javascript
import React, { useState, useEffect } from 'react';

const API_URL = '/api';  // Or 'https://your-app.onrender.com/api'

function StandingsComponent() {
  const [standings, setStandings] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const fetchStandings = async () => {
    setLoading(true);
    setError(null);

    try {
      const response = await fetch(`${API_URL}/standings`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({
          url: 'https://www.livescore.com/en/football/ethiopia/premier-league/standings/',
          league_name: 'Ethiopia Premier League'
        })
      });

      const data = await response.json();

      if (data.success) {
        setStandings(data.data);
      } else {
        setError(data.error);
      }
    } catch (err) {
      setError('Failed to fetch standings');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchStandings();
  }, []);

  if (loading) return <div>Loading...</div>;
  if (error) return <div>Error: {error}</div>;

  return (
    <div>
      <h2>League Standings</h2>
      <table>
        <thead>
          <tr>
            <th>Pos</th>
            <th>Team</th>
            <th>P</th>
            <th>W</th>
            <th>D</th>
            <th>L</th>
            <th>GD</th>
            <th>Pts</th>
          </tr>
        </thead>
        <tbody>
          {standings.map((team) => (
            <tr key={team.position}>
              <td>{team.position}</td>
              <td>{team.team}</td>
              <td>{team.played}</td>
              <td>{team.wins}</td>
              <td>{team.draws}</td>
              <td>{team.losses}</td>
              <td>{team.goal_diff}</td>
              <td>{team.points}</td>
            </tr>
          ))}
        </tbody>
      </table>
      <button onClick={fetchStandings}>Refresh</button>
    </div>
  );
}

export default StandingsComponent;
```

---

## PHP Example

```php
<?php

$apiUrl = 'https://your-app.onrender.com/api';

// Get leagues
function getLeagues($apiUrl) {
    $ch = curl_init();
    curl_setopt($ch, CURLOPT_URL, "$apiUrl/leagues");
    curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
    $response = curl_exec($ch);
    curl_close($ch);
    return json_decode($response, true);
}

// Get standings
function getStandings($apiUrl, $url, $leagueName) {
    $data = array(
        'url' => $url,
        'league_name' => $leagueName
    );
    
    $ch = curl_init();
    curl_setopt($ch, CURLOPT_URL, "$apiUrl/standings");
    curl_setopt($ch, CURLOPT_POST, true);
    curl_setopt($ch, CURLOPT_POSTFIELDS, json_encode($data));
    curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
    curl_setopt($ch, CURLOPT_HTTPHEADER, array(
        'Content-Type: application/json'
    ));
    
    $response = curl_exec($ch);
    curl_close($ch);
    return json_decode($response, true);
}

// Usage
$leagues = getLeagues($apiUrl);
print_r($leagues);

$standings = getStandings(
    $apiUrl,
    'https://www.livescore.com/en/football/ethiopia/premier-league/standings/',
    'Ethiopia Premier League'
);
print_r($standings);
?>
```

---

## Error Handling

### Handle Timeouts

```javascript
async function fetchWithTimeout(url, options, timeout = 60000) {
  const controller = new AbortController();
  const id = setTimeout(() => controller.abort(), timeout);

  try {
    const response = await fetch(url, {
      ...options,
      signal: controller.signal
    });
    clearTimeout(id);
    return response;
  } catch (error) {
    clearTimeout(id);
    if (error.name === 'AbortError') {
      throw new Error('Request timeout - scraping may take up to 60 seconds');
    }
    throw error;
  }
}

// Usage
fetchWithTimeout(`${API_URL}/standings`, {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    url: '...',
    league_name: '...'
  })
}, 60000)
  .then(res => res.json())
  .then(data => console.log(data))
  .catch(err => console.error('Error:', err));
```

### Retry Logic

```javascript
async function fetchWithRetry(url, options, retries = 3) {
  for (let i = 0; i < retries; i++) {
    try {
      const response = await fetch(url, options);
      if (response.ok) {
        return response;
      }
      throw new Error(`HTTP ${response.status}`);
    } catch (error) {
      if (i === retries - 1) throw error;
      await new Promise(resolve => setTimeout(resolve, 1000 * (i + 1)));
    }
  }
}
```

---

## Rate Limiting

If you implement rate limiting, handle it properly:

```javascript
fetch(`${API_URL}/standings`, options)
  .then(async response => {
    if (response.status === 429) {
      const retryAfter = response.headers.get('Retry-After');
      throw new Error(`Rate limited. Retry after ${retryAfter} seconds`);
    }
    return response.json();
  })
  .then(data => console.log(data))
  .catch(err => console.error(err));
```

---

## Testing with Postman

### Import Collection

Create a Postman collection with these requests:

1. **GET Leagues**
   - URL: `{{base_url}}/api/leagues`
   - Method: GET

2. **POST Standings**
   - URL: `{{base_url}}/api/standings`
   - Method: POST
   - Body (raw JSON):
     ```json
     {
       "url": "https://www.livescore.com/en/football/ethiopia/premier-league/standings/",
       "league_name": "Ethiopia Premier League"
     }
     ```

3. **POST Fixtures**
   - URL: `{{base_url}}/api/fixtures`
   - Method: POST
   - Body: Same structure

4. **POST Results**
   - URL: `{{base_url}}/api/results`
   - Method: POST
   - Body: Same structure

Environment variable:
```
base_url: https://your-app.onrender.com
```

---

**Happy coding!** 🚀

