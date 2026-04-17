#!/usr/bin/env python3
"""
Test endpoints locally

Chạy: python test_local.py
"""
import requests
import json

BASE_URL = "http://localhost:8000"
API_KEY = "dev-key-change-me"

def test():
    print("\n" + "="*50)
    print("  Testing Endpoints")
    print("="*50 + "\n")
    
    # Test health
    print("1️⃣  GET /health")
    r = requests.get(f"{BASE_URL}/health")
    print(f"   Status: {r.status_code}")
    print(f"   Response: {json.dumps(r.json(), indent=2)}\n")
    
    # Test ready
    print("2️⃣  GET /ready")
    r = requests.get(f"{BASE_URL}/ready")
    print(f"   Status: {r.status_code}")
    print(f"   Response: {json.dumps(r.json(), indent=2)}\n")
    
    # Test auth required
    print("3️⃣  POST /ask (without API key)")
    r = requests.post(f"{BASE_URL}/ask", json={"question": "Hello"})
    print(f"   Status: {r.status_code} (should be 401)")
    print(f"   Response: {json.dumps(r.json(), indent=2)}\n")
    
    # Test auth works
    print("4️⃣  POST /ask (with API key)")
    r = requests.post(
        f"{BASE_URL}/ask",
        headers={"X-API-Key": API_KEY},
        json={"question": "What is 2+2?"}
    )
    print(f"   Status: {r.status_code}")
    print(f"   Response: {json.dumps(r.json(), indent=2)}\n")
    
    # Test metrics
    print("5️⃣  GET /metrics")
    r = requests.get(
        f"{BASE_URL}/metrics",
        headers={"X-API-Key": API_KEY}
    )
    print(f"   Status: {r.status_code}")
    print(f"   Response: {json.dumps(r.json(), indent=2)}\n")
    
    print("="*50)
    print("✅ All tests completed!")
    print("="*50 + "\n")

if __name__ == "__main__":
    try:
        test()
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\nMake sure to run: docker compose up")
