# Quickstart Guide: Backend Database Implementation

## Prerequisites
- Python 3.10 or higher
- pip package manager
- Neon Serverless PostgreSQL database instance
- Git (optional, for version control)

## Setup Instructions

### 1. Clone or Create Project Directory
```bash
mkdir backend-task-manager
cd backend-task-manager
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install fastapi uvicorn sqlmodel psycopg2-binary python-dotenv
```

### 4. Create Project Structure
```bash
mkdir -p backend/src/{models,database,api}
touch backend/src/__init__.py
touch backend/src/models/__init__.py
touch backend/src/database/__init__.py
touch backend/src/api/__init__.py
touch backend/src/main.py
touch backend/src/config.py
touch backend/requirements.txt
touch .env
```

### 5. Configure Environment Variables
Create a `.env` file with your Neon PostgreSQL connection string:
```env
DATABASE_URL=postgresql+psycopg2://username:password@ep-wild-XYZ.us-east-1.aws.neon.tech/dbname?sslmode=require
```

### 6. Install Dependencies in requirements.txt
```txt
fastapi==0.104.1
uvicorn[standard]==0.24.0
sqlmodel==0.0.16
psycopg2-binary==2.9.9
python-dotenv==1.0.0
```

## Running the Server

### 1. Activate Virtual Environment
```bash
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. Start the Server
```bash
cd backend
uvicorn src.main:app --reload --port 8000
```

### 3. Access API Documentation
Open http://localhost:8000/docs in your browser to access the interactive API documentation.

## Testing Endpoints

Once the server is running, you can test the endpoints using the built-in Swagger UI at http://localhost:8000/docs, or via curl commands:

### Create a Task
```bash
curl -X POST "http://localhost:8000/api/user123/tasks" \
  -H "Content-Type: application/json" \
  -d '{"title": "Sample Task", "description": "This is a sample task"}'
```

### List Tasks for a User
```bash
curl -X GET "http://localhost:8000/api/user123/tasks"
```

## Troubleshooting

### Common Issues:
- **Database Connection Error**: Verify your DATABASE_URL in the .env file is correct
- **Module Not Found**: Ensure you've activated your virtual environment and installed dependencies
- **Port Already in Use**: Try a different port with `--port 8001`

### Environment Setup Verification:
```bash
python --version  # Should show Python 3.10+
pip list | grep -E "(fastapi|sqlmodel|psycopg2)"  # Should show installed packages
```