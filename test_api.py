#!/usr/bin/env python3
"""
Simple script to test the API locally
"""

import requests
import json

# Change this to your deployed URL or keep as localhost for local testing
API_BASE_URL = "http://localhost:5000"
# API_BASE_URL = "https://your-app.onrender.com"


def test_home():
    """Test home endpoint"""
    print("\n" + "="*60)
    print("Testing: GET /")
    print("="*60)
    
    response = requests.get(f"{API_BASE_URL}/")
    print(f"Status: {response.status_code}")
    print(json.dumps(response.json(), indent=2))


def test_leagues():
    """Test leagues endpoint"""
    print("\n" + "="*60)
    print("Testing: GET /api/leagues")
    print("="*60)
    
    response = requests.get(f"{API_BASE_URL}/api/leagues")
    print(f"Status: {response.status_code}")
    data = response.json()
    print(f"Found {data['count']} leagues")
    print(json.dumps(data['leagues'][0], indent=2))


def test_standings():
    """Test standings endpoint"""
    print("\n" + "="*60)
    print("Testing: POST /api/standings")
    print("="*60)
    
    payload = {
        "url": "https://www.livescore.com/en/football/ethiopia/premier-league/standings/",
        "league_name": "Ethiopia Premier League"
    }
    
    print(f"Request: {json.dumps(payload, indent=2)}")
    
    response = requests.post(
        f"{API_BASE_URL}/api/standings",
        json=payload,
        headers={"Content-Type": "application/json"}
    )
    
    print(f"Status: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        print(f"Success: Found {data['count']} teams")
        if data['data']:
            print("\nFirst team:")
            print(json.dumps(data['data'][0], indent=2))
    else:
        print(f"Error: {response.json()}")


def test_fixtures():
    """Test fixtures endpoint"""
    print("\n" + "="*60)
    print("Testing: POST /api/fixtures")
    print("="*60)
    
    payload = {
        "url": "https://www.livescore.com/en/football/ethiopia/premier-league/fixtures/",
        "league_name": "Ethiopia Premier League"
    }
    
    print(f"Request: {json.dumps(payload, indent=2)}")
    
    response = requests.post(
        f"{API_BASE_URL}/api/fixtures",
        json=payload,
        headers={"Content-Type": "application/json"}
    )
    
    print(f"Status: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        print(f"Success: Found {data['count']} fixtures")
        if data['data']:
            print("\nFirst fixture:")
            print(json.dumps(data['data'][0], indent=2))
    else:
        print(f"Error: {response.json()}")


def test_results():
    """Test results endpoint"""
    print("\n" + "="*60)
    print("Testing: POST /api/results")
    print("="*60)
    
    payload = {
        "url": "https://www.livescore.com/en/football/ethiopia/premier-league/results/",
        "league_name": "Ethiopia Premier League"
    }
    
    print(f"Request: {json.dumps(payload, indent=2)}")
    
    response = requests.post(
        f"{API_BASE_URL}/api/results",
        json=payload,
        headers={"Content-Type": "application/json"}
    )
    
    print(f"Status: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        print(f"Success: Found {data['count']} results")
        if data['data']:
            print("\nFirst result:")
            print(json.dumps(data['data'][0], indent=2))
    else:
        print(f"Error: {response.json()}")


if __name__ == "__main__":
    print("\n🚀 LiveScore API Test Suite")
    print(f"Testing API at: {API_BASE_URL}")
    
    try:
        # Run tests
        test_home()
        test_leagues()
        
        print("\n⚠️  Next tests will take 5-10 seconds each (scraping)...")
        
        test_standings()
        test_fixtures()
        test_results()
        
        print("\n" + "="*60)
        print("✅ All tests completed!")
        print("="*60)
        
    except requests.exceptions.ConnectionError:
        print("\n❌ Error: Could not connect to API")
        print("Make sure the server is running:")
        print("  python app.py")
    except Exception as e:
        print(f"\n❌ Error: {e}")

