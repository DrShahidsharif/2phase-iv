"""
Test script to verify the Groq AI client implementation
"""
import asyncio
import os
from backend.src.services.ai_client import GroqAIClient

async def test_groq_client():
    """
    Test the Groq client with a simple request
    """
    try:
        # Initialize the client
        client = GroqAIClient()

        # Test a simple chat completion
        messages = [
            {"role": "user", "content": "Hello, how are you?"}
        ]

        response = await client.chat_completion(messages)
        print("✅ Groq client test successful!")
        print(f"Response: {response['choices'][0]['message']['content']}")

        return True
    except Exception as e:
        print(f"❌ Error testing Groq client: {str(e)}")
        return False

if __name__ == "__main__":
    # Make sure GROQ_API_KEY is set in environment
    if not os.getenv("GROQ_API_KEY"):
        print("[WARN] GROQ_API_KEY not found in environment variables")
        print("Please set GROQ_API_KEY before running the application")
    else:
        print("[TEST] Testing Groq AI client...")
        success = asyncio.run(test_groq_client())

        if success:
            print("\n[PASS] All tests passed! The Groq AI client is working correctly.")
        else:
            print("\n[FAIL] Tests failed. Please check the implementation.")