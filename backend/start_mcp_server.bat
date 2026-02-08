@echo off
REM Script to start the MCP server

REM Navigate to the backend directory
cd /d "%~dp0"

REM Start the MCP server
uvicorn src.mcp_server:app --host 0.0.0.0 --port 8001 --reload