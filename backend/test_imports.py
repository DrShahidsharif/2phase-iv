# Simple test to verify backend dependencies work
try:
    from src.main import app
    print("[OK] Main app imported successfully")
    
    from src.mcp_server import app as mcp_app
    print("[OK] MCP server app imported successfully")
    
    from src.services.ai_client import GroqAIClient
    print("[OK] AI Client imported successfully")
    
    print("\nAll critical backend modules imported successfully!")
    print("The dependency pruning was successful.")
    
except ImportError as e:
    print(f"[ERROR] Import error: {e}")
except Exception as e:
    print(f"[ERROR] Error: {e}")