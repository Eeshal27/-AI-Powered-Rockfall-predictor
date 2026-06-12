#!/usr/bin/env python3
"""
Quick API testing script for Rockfall Sentinel
Run this to test all major endpoints
"""

import requests
import json

BASE_URL = "http://localhost:8000"

def print_section(title):
    print("\n" + "="*60)
    print(f"  {title}")
    print("="*60)

def test_root():
    print_section("Testing Root Endpoint")
    response = requests.get(f"{BASE_URL}/")
    print(f"Status: {response.status_code}")
    print(json.dumps(response.json(), indent=2))

def test_prediction():
    print_section("Testing AI Prediction")
    data = {
        "vibration_level": 75.5,
        "rainfall_mm": 35.2,
        "mine_id": "korba_mine_1",
        "sector": "Sector A",
        "slope_angle": 42.0,
        "crack_width": 1.5
    }
    response = requests.post(f"{BASE_URL}/predict/", json=data)
    print(f"Status: {response.status_code}")
    print(json.dumps(response.json(), indent=2))

def test_voice_assistant():
    print_section("Testing Voice Assistant")
    queries = [
        {"query": "What is the risk in Sector 3?", "language": "en"},
        {"query": "क्या मैं सुरक्षित हूं?", "language": "hi"},
        {"query": "How to evacuate?", "language": "en"}
    ]
    
    for query in queries:
        print(f"\nQuery: {query['query']} ({query['language']})")
        response = requests.post(f"{BASE_URL}/voice/query", json=query)
        if response.status_code == 200:
            result = response.json()
            print(f"Response: {result['text'][:100]}...")
        else:
            print(f"Error: {response.status_code}")

def test_mine_locations():
    print_section("Testing Mine Locations")
    response = requests.get(f"{BASE_URL}/mines/locations")
    print(f"Status: {response.status_code}")
    mines = response.json()
    print(f"Found {len(mines)} mines:")
    for mine in mines:
        print(f"  - {mine['name']} (Safety Score: {mine['safety_score']})")

def test_sensor_data():
    print_section("Testing Live Sensor Data")
    response = requests.get(f"{BASE_URL}/mines/sensor-data/korba_mine_1")
    print(f"Status: {response.status_code}")
    data = response.json()
    print(f"Mine: {data['mine_id']}")
    print(f"Timestamp: {data['timestamp']}")
    print("\nSensor Readings:")
    for sensor, info in data['sensors'].items():
        print(f"  {sensor}: {info['value']} {info['unit']}")

def test_analytics():
    print_section("Testing Analytics")
    response = requests.get(f"{BASE_URL}/analytics/mines")
    print(f"Status: {response.status_code}")
    analytics = response.json()
    print(f"\nMine Safety Scores:")
    for mine in analytics:
        print(f"  {mine['mine_name']}: {mine['safety_score']} - {mine['badge']}")

def test_leaderboard():
    print_section("Testing Safety Leaderboard")
    response = requests.get(f"{BASE_URL}/analytics/leaderboard")
    print(f"Status: {response.status_code}")
    leaderboard = response.json()
    print(f"\n{leaderboard['motivational_message']}\n")
    print("Rankings:")
    for entry in leaderboard['leaderboard']:
        print(f"  {entry['rank']}. {entry['mine_name']} - {entry['safety_score']} {entry['badge']}")
        print(f"     {entry['achievement']} ({entry['streak_days']} days streak)")

def test_alert_system():
    print_section("Testing Alert System")
    alert_data = {
        "mine_id": "korba_mine_1",
        "sector": "Sector A",
        "risk_level": "high",
        "message": "High rockfall risk detected. Evacuate Sector A immediately.",
        "channels": ["sms", "whatsapp", "siren"],
        "worker_phones": ["+919876543210", "+919876543211"]
    }
    response = requests.post(f"{BASE_URL}/predict/alert", json=alert_data)
    print(f"Status: {response.status_code}")
    print(json.dumps(response.json(), indent=2))

def main():
    print("\n🏔️ Rockfall Sentinel API Test Suite")
    print("=" * 60)
    
    try:
        # Test basic connectivity
        test_root()
        
        # Test core features
        test_prediction()
        test_voice_assistant()
        test_mine_locations()
        test_sensor_data()
        test_analytics()
        test_leaderboard()
        test_alert_system()
        
        print("\n" + "="*60)
        print("✅ All tests completed!")
        print("="*60)
        
    except requests.exceptions.ConnectionError:
        print("\n❌ Error: Cannot connect to API server")
        print("Make sure the server is running at http://localhost:8000")
        print("Run: docker-compose up  OR  uvicorn app.main:app --reload")
    except Exception as e:
        print(f"\n❌ Error: {e}")

if __name__ == "__main__":
    main()
