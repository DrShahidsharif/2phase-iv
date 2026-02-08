#!/bin/bash
# Script to start the MCP server

# Navigate to the backend directory
cd "$(dirname "$0")"

# Start the MCP server
uvicorn src.mcp_server:app --host 0.0.0.0 --port 8001 --reload