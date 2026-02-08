import requests
import json

def test_orchestrator():
    # Base URL for the local server
    BASE_URL = "http://localhost:8000"

    # First, let's try to login or register to get a valid token
    # For testing purposes, I'll create a simple test that doesn't require authentication
    # But we'll need to make sure the server is running properly

    # Test the health endpoint first
    try:
        print("Testing server health...")
        response = requests.get(f"{BASE_URL}/")
        print(f"Health check - Status: {response.status_code}")
        print(f"Response: {response.text[:100]}...")
    except Exception as e:
        print(f"Health check failed: {e}")

    # Test the docs endpoint
    try:
        print("\nTesting docs endpoint...")
        response = requests.get(f"{BASE_URL}/docs")
        print(f"Docs check - Status: {response.status_code}")
    except Exception as e:
        print(f"Docs check failed: {e}")

    # Test the orchestrator endpoint structure without authentication to see if it loads
    try:
        print("\nTesting orchestrator endpoint (without auth)...")
        response = requests.options(f"{BASE_URL}/api/orchestrate")  # OPTIONS request
        print(f"Orchestrator OPTIONS - Status: {response.status_code}")
    except Exception as e:
        print(f"Orchestrator OPTIONS failed: {e}")

if __name__ == "__main__":
    test_orchestrator()