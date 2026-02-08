# Multi-stage Dockerfile for Todo App Backend
# Stage 1: Base
FROM python:3.11-slim AS base

# Stage 2: Dependencies
FROM base AS deps
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Stage 3: Production
FROM base AS prod
WORKDIR /app

# Copy installed dependencies from deps stage
COPY --from=deps /usr/local/lib/python3.11/site-packages /usr/local/lib/python3.11/site-packages

# Copy application code
COPY src ./src
COPY *.py ./
COPY .env* ./

# Expose port 8000 for the main API
EXPOSE 8000

# Expose port 8001 for the MCP server
EXPOSE 8001

# Run the application using uvicorn
CMD ["sh", "-c", "uvicorn src.main:app --host 0.0.0.0 --port 8000 & uvicorn src.mcp_server:app --host 0.0.0.0 --port 8001"]