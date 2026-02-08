# Quickstart Guide: AI Chatbot Integration with Groq & Glassmorphism UI

**Feature**: AI Chatbot Integration (Phase-III) with Groq & Modern Glassmorphism UI
**Date**: 2026-01-18

## Prerequisites

- Node.js 18+ (for frontend)
- Python 3.9+ (for backend)
- Poetry or pip for Python dependency management
- A Groq API key (sign up at https://console.groq.com)

## Environment Setup

### Backend Configuration

1. Set up environment variables in your `.env` file:
```bash
GROQ_API_KEY=your_groq_api_key_here
DATABASE_URL=your_neon_database_url
BETTER_AUTH_SECRET=your_better_auth_secret
```

2. Install Python dependencies:
```bash
cd backend
pip install -r requirements.txt
```

### Frontend Configuration

1. Install Node.js dependencies:
```bash
cd frontend
npm install
```

## Running the Application

### Backend
```bash
cd backend
python -m uvicorn src.main:app --reload --port 8000
```

### Frontend
```bash
cd frontend
npm run dev
```

## Key Components

### AI Client
Located at `backend/src/services/ai_client.py`, this component:
- Uses the OpenAI-compatible SDK with Groq's API
- Connects to `https://api.groq.com/openai/v1`
- Uses the `llama-3.3-70b` model
- Handles tool calling for MCP operations

### Orchestrator
Located at `backend/src/api/orchestrator.py`, this component:
- Implements the stateless flow: Fetch History → Intent Detection → MCP Tool Call → Save & Respond
- Manages conversation history from Neon DB
- Executes MCP tools (add_task, list_tasks, delete_task, update_task, complete_task)

### Chat Window
Located at `frontend/components/dashboard/ChatWindow.tsx`, this component:
- Implements glassmorphism design with backdrop blur
- Uses Framer Motion for smooth animations
- Integrates with the orchestrator API
- Provides floating toggle button in bottom-right corner

## API Endpoints

### Orchestrator Endpoint
- **URL**: `POST /api/{user_id}/orchestrate`
- **Purpose**: Process natural language commands and execute MCP tools
- **Authentication**: JWT Bearer token required
- **Example request**:
```json
{
  "conversation_id": "uuid-string",
  "message": "Add a task to buy groceries",
  "user_id": "user-uuid"
}
```

### Chat Endpoint
- **URL**: `POST /api/{user_id}/chat`
- **Purpose**: Basic chat functionality with AI responses
- **Authentication**: JWT Bearer token required

## Testing the Integration

1. Start both backend and frontend
2. Navigate to the dashboard in your browser
3. Click the floating chat icon in the bottom-right corner
4. Try natural language commands like:
   - "Add a task to buy groceries"
   - "Show me my pending tasks"
   - "Complete the report task"
   - "Delete the old task"

## Troubleshooting

### Common Issues

1. **API Connection Errors**:
   - Verify your `GROQ_API_KEY` is set correctly
   - Check that your internet connection is stable

2. **Authentication Errors**:
   - Ensure JWT tokens are properly configured
   - Verify user ID matches the authenticated user

3. **Database Connection Issues**:
   - Check your `DATABASE_URL` configuration
   - Verify Neon database connection settings

### Performance Tips

- Monitor API response times using browser developer tools
- Check the browser console for any frontend errors
- Review backend logs for detailed error information