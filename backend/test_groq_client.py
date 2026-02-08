"""
Test script to verify the Groq AI client implementation
"""
import asyncio
import os
from dotenv import load_dotenv
from src.services.ai_client import GroqAIClient

# Load environment variables
load_dotenv()

async def test_groq_client():
    """
    Test the Groq client with a simple request
    """
    try:
        # Initialize the client
        client = GroqAIClient()

        print(f"Using model: {client.model}")
        print(f"API Key set: {'Yes' if os.getenv('GROQ_API_KEY') else 'No'}")

        # Test a simple chat completion
        messages = [
            {"role": "user", "content": "Hello, how are you?"}
        ]

        print("Sending test message to Groq API...")
        response = await client.chat_completion(messages)
        print("[SUCCESS] Groq client test successful!")
        print(f"Response: {response['choices'][0]['message']['content']}")

        # Test with tools
        tools = [
            {
                "type": "function",
                "function": {
                    "name": "add_task",
                    "description": "Add a new task",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "title": {"type": "string", "description": "Title of the task"},
                            "description": {"type": "string", "description": "Description of the task"}
                        },
                        "required": ["title"]
                    }
                }
            }
        ]

        tool_messages = [
            {"role": "system", "content": "You are a helpful assistant. Use tools when needed."},
            {"role": "user", "content": "I have a meeting at 5 PM, add it to my list."}
        ]

        print("\nTesting tool calling with message: 'I have a meeting at 5 PM, add it to my list.'")
        tool_response = await client.chat_completion(tool_messages, tools=tools)
        print("[SUCCESS] Tool calling test successful!")

        # Check if tool was called
        tool_calls = tool_response['choices'][0]['message']['tool_calls']
        if tool_calls:
            print(f"Tool called: {tool_calls[0]['function']['name']}")
            print(f"Arguments: {tool_calls[0]['function']['arguments']}")
        else:
            print("No tool calls detected")

        return True
    except Exception as e:
        print(f"[ERROR] Error testing Groq client: {str(e)}")
        import traceback
        traceback.print_exc()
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