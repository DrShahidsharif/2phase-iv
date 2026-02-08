import requests
import json
import uuid

# Test the orchestrator endpoint
def test_orchestrator():
    # Replace with a valid JWT token for testing
    # For now, we'll need to first login to get a valid token
    BASE_URL = "http://localhost:8000"

    # First, try to login with test credentials (you'll need to replace with actual credentials)
    # Or register a new user if needed

    # For testing purposes, let's assume we have a valid token
    # You'll need to replace this with an actual valid JWT token
    headers = {
        "Authorization": "Bearer YOUR_VALID_JWT_TOKEN_HERE",  # Replace with actual token
        "Content-Type": "application/json"
    }

    # Test data for orchestrator
    test_data = {
        "conversation_id": str(uuid.uuid4()),
        "message": "Add a new task: Buy groceries",
        "user_id": "a7fb724d-9d3b-4dbb-b160-2a5c4e747924"  # Replace with actual user ID
    }

    try:
        print("Testing orchestrator endpoint...")
        response = requests.post(f"{BASE_URL}/api/orchestrate",
                               headers=headers,
                               json=test_data)

        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.text}")

        if response.status_code == 200:
            print("✅ Orchestrator test successful!")
        else:
            print("❌ Orchestrator test failed!")

    except Exception as e:
        print(f"❌ Error testing orchestrator: {str(e)}")

if __name__ == "__main__":
    test_orchestrator()