"""
Orchestrator Agent
Handles conversation history fetching from Neon DB, maintains statelessness,
and routes tasks to TaskAgent.
"""

import os
import asyncio
import logging
from typing import Dict, List, Optional, Any
from datetime import datetime

import psycopg
from psycopg.rows import dict_row
from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger(__name__)


class OrchestratorAgent:
    """
    Orchestrator agent that fetches conversation history from Neon DB,
    maintains statelessness, and routes tasks to TaskAgent.
    """

    def __init__(self):
        self.db_url = os.getenv("NEON_DB_URL")
        self.task_agent_endpoint = os.getenv("TASK_AGENT_ENDPOINT")
        self.max_history = int(os.getenv("MAX_CONVERSATION_HISTORY", 50))

        if not self.db_url:
            raise ValueError("NEON_DB_URL environment variable is required")

        if not self.task_agent_endpoint:
            raise ValueError("TASK_AGENT_ENDPOINT environment variable is required")

    async def connect_to_db(self):
        """Establish connection to Neon PostgreSQL database."""
        try:
            conn = await psycopg.AsyncConnection.connect(
                self.db_url,
                row_factory=dict_row
            )
            return conn
        except Exception as e:
            logger.error(f"Failed to connect to database: {e}")
            raise

    async def fetch_conversation_history(self, conversation_id: str) -> List[Dict[str, Any]]:
        """
        Fetch conversation history from Neon DB.

        Args:
            conversation_id: Unique identifier for the conversation

        Returns:
            List of conversation messages ordered by timestamp
        """
        conn = None
        try:
            conn = await self.connect_to_db()
            async with conn.cursor() as cur:
                # Query to fetch conversation history
                query = """
                    SELECT id, conversation_id, message, role, timestamp, metadata
                    FROM conversations
                    WHERE conversation_id = %s
                    ORDER BY timestamp DESC
                    LIMIT %s
                """
                await cur.execute(query, (conversation_id, self.max_history))
                rows = await cur.fetchall()

                # Reverse to get chronological order (oldest first)
                return list(reversed(rows))

        except Exception as e:
            logger.error(f"Failed to fetch conversation history: {e}")
            raise
        finally:
            if conn:
                await conn.close()

    async def route_task_to_agent(self, task: Dict[str, Any], conversation_context: List[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Route task to TaskAgent with conversation context.

        Args:
            task: Task to be routed to TaskAgent
            conversation_context: Optional conversation history for context

        Returns:
            Response from TaskAgent
        """
        # In a real implementation, this would make an HTTP call to the TaskAgent
        # For now, we'll simulate the routing

        logger.info(f"Routing task to TaskAgent: {task.get('type', 'unknown')}")

        # Prepare payload with conversation context
        payload = {
            "task": task,
            "context": conversation_context or [],
            "timestamp": datetime.utcnow().isoformat()
        }

        # Simulate API call to TaskAgent
        # response = await http_client.post(self.task_agent_endpoint, json=payload)
        # return response.json()

        # For now, return a simulated response
        return {
            "status": "success",
            "message": "Task routed to TaskAgent",
            "task_id": f"task_{hash(str(payload)) % 10000}",
            "timestamp": datetime.utcnow().isoformat()
        }

    async def process_request(self, conversation_id: str, task: Dict[str, Any]) -> Dict[str, Any]:
        """
        Main entry point for processing requests.
        Fetches conversation history and routes task to appropriate agent.

        Args:
            conversation_id: Unique identifier for the conversation
            task: Task to be processed

        Returns:
            Combined response with conversation context and task result
        """
        # Fetch conversation history
        conversation_history = await self.fetch_conversation_history(conversation_id)

        # Route task to TaskAgent
        task_result = await self.route_task_to_agent(task, conversation_history)

        # Return combined response
        return {
            "conversation_id": conversation_id,
            "conversation_history": conversation_history,
            "task_result": task_result,
            "timestamp": datetime.utcnow().isoformat()
        }


# Example usage
async def main():
    """Example of how to use the OrchestratorAgent."""
    orchestrator = OrchestratorAgent()

    # Example task
    task = {
        "type": "analyze_code",
        "params": {
            "file_path": "src/example.py",
            "analysis_type": "security_review"
        }
    }

    # Process request
    result = await orchestrator.process_request("conv_12345", task)
    print(result)


if __name__ == "__main__":
    asyncio.run(main())