"""
TaskAgent - Specialized worker for todo lifecycle management

This agent translates natural language into specific tool calls for task management:
- add_task: Creates new tasks
- list_tasks: Retrieves all tasks
- complete_task: Marks tasks as completed
- delete_task: Removes tasks
- update_task: Modifies existing tasks
"""

import re
from typing import Dict, List, Any, Optional
import logging

logger = logging.getLogger(__name__)


class TaskAgent:
    """
    TaskAgent class that handles natural language processing and
    translates to specific tool calls for task management.
    """

    def __init__(self):
        self.tools = {
            'add_task': self.add_task,
            'list_tasks': self.list_tasks,
            'complete_task': self.complete_task,
            'delete_task': self.delete_task,
            'update_task': self.update_task
        }

    def process_natural_language(self, user_input: str) -> Dict[str, Any]:
        """
        Process natural language input and determine the appropriate tool call.

        Args:
            user_input: Natural language request from user

        Returns:
            Dictionary containing the tool to call and its parameters
        """
        user_input_lower = user_input.lower().strip()

        # Check for add task commands
        if any(keyword in user_input_lower for keyword in ['add', 'create', 'new task', 'need to', 'i have to']):
            return self._identify_add_task(user_input)

        # Check for list tasks commands
        elif any(keyword in user_input_lower for keyword in ['show', 'list', 'my tasks', 'todo list', 'what do i']):
            return {'tool': 'list_tasks', 'params': {}}

        # Check for complete task commands
        elif any(keyword in user_input_lower for keyword in ['finished', 'completed', 'done', 'finish', 'complete']):
            return self._identify_complete_task(user_input)

        # Check for delete task commands
        elif any(keyword in user_input_lower for keyword in ['delete', 'remove', 'cancel', 'get rid of']):
            return self._identify_delete_task(user_input)

        # Check for update task commands
        elif any(keyword in user_input_lower for keyword in ['update', 'change', 'modify', 'edit', 'adjust']):
            return self._identify_update_task(user_input)

        else:
            # Default to list tasks if uncertain
            return {'tool': 'list_tasks', 'params': {}}

    def _identify_add_task(self, user_input: str) -> Dict[str, Any]:
        """Identify parameters for adding a new task."""
        # Extract task title from natural language
        # Look for patterns like "add task to X", "create task X", "need to X", etc.
        patterns = [
            r'(?:add|create).*?(?:task|to)\s+(.+?)(?:\s+by|\s+before|\s+deadline|\s+due)?(?:\s+[A-Z][a-z]+|$)',
            r'(?:i\s+need\s+to|i\s+have\s+to|to)\s+(.+?)(?:\s+by|\s+before|\s+deadline|\s+due)?(?:\s+[A-Z][a-z]+|$)',
            r'(?:add|create)\s+(.+?)(?:\s+by|\s+before|\s+deadline|\s+due)?(?:\s+[A-Z][a-z]+|$)'
        ]

        title = ""
        for pattern in patterns:
            match = re.search(pattern, user_input, re.IGNORECASE)
            if match:
                title = match.group(1).strip()
                break

        if not title:
            title = user_input.replace('add ', '').replace('create ', '').replace('task', '').strip()

        return {
            'tool': 'add_task',
            'params': {'title': title}
        }

    def _identify_complete_task(self, user_input: str) -> Dict[str, Any]:
        """Identify which task to complete based on natural language."""
        # Extract task reference from natural language
        patterns = [
            r'(?:finished|completed|done|finish|complete)\s+(.+?)(?:\.|$)',
            r'i\s+(?:finished|completed|done|have\s+finished|have\s+completed)\s+(.+?)(?:\.|$)',
            r'(?:completed|done)\s+(.+?)(?:\.|$)'
        ]

        task_ref = ""
        for pattern in patterns:
            match = re.search(pattern, user_input, re.IGNORECASE)
            if match:
                task_ref = match.group(1).strip()
                break

        if not task_ref:
            task_ref = user_input.replace('finished ', '').replace('completed ', '').replace('done ', '').strip()

        return {
            'tool': 'complete_task',
            'params': {'title': task_ref}
        }

    def _identify_delete_task(self, user_input: str) -> Dict[str, Any]:
        """Identify which task to delete based on natural language."""
        # Extract task reference from natural language
        patterns = [
            r'(?:delete|remove|cancel|get rid of)\s+(.+?)(?:\.|$)',
            r'delete\s+(.+?)(?:\.|$)'
        ]

        task_ref = ""
        for pattern in patterns:
            match = re.search(pattern, user_input, re.IGNORECASE)
            if match:
                task_ref = match.group(1).strip()
                break

        if not task_ref:
            task_ref = user_input.replace('delete ', '').replace('remove ', '').replace('cancel ', '').strip()

        return {
            'tool': 'delete_task',
            'params': {'title': task_ref}
        }

    def _identify_update_task(self, user_input: str) -> Dict[str, Any]:
        """Identify which task to update and what to change."""
        # Extract task and update details from natural language
        patterns = [
            r'(?:update|change|modify|edit)\s+(.+?)\s+(?:to|with|and)\s+(.+?)(?:\.|$)',
            r'(?:update|change)\s+(.+?)\s+(?:is now|now|to be)\s+(.+?)(?:\.|$)'
        ]

        task_ref = ""
        update_details = ""
        for pattern in patterns:
            match = re.search(pattern, user_input, re.IGNORECASE)
            if match:
                task_ref = match.group(1).strip()
                update_details = match.group(2).strip()
                break

        return {
            'tool': 'update_task',
            'params': {
                'title': task_ref,
                'updates': update_details
            }
        }

    # Tool implementations (these would connect to actual MCP tools)
    async def add_task(self, title: str, description: str = "", priority: str = "medium") -> Dict[str, Any]:
        """Add a new task to the system."""
        logger.info(f"Adding task: {title}")
        # In a real implementation, this would call the actual MCP tool
        return {
            "status": "success",
            "message": f"Task '{title}' added successfully",
            "task": {
                "title": title,
                "description": description,
                "priority": priority,
                "completed": False
            }
        }

    async def list_tasks(self) -> Dict[str, Any]:
        """List all tasks in the system."""
        logger.info("Listing all tasks")
        # In a real implementation, this would call the actual MCP tool
        return {
            "status": "success",
            "tasks": []
        }

    async def complete_task(self, title: str) -> Dict[str, Any]:
        """Mark a task as completed."""
        logger.info(f"Completing task: {title}")
        # In a real implementation, this would call the actual MCP tool
        return {
            "status": "success",
            "message": f"Task '{title}' marked as completed"
        }

    async def delete_task(self, title: str) -> Dict[str, Any]:
        """Delete a task from the system."""
        logger.info(f"Deleting task: {title}")
        # In a real implementation, this would call the actual MCP tool
        return {
            "status": "success",
            "message": f"Task '{title}' deleted successfully"
        }

    async def update_task(self, title: str, updates: Dict[str, Any]) -> Dict[str, Any]:
        """Update an existing task."""
        logger.info(f"Updating task: {title} with {updates}")
        # In a real implementation, this would call the actual MCP tool
        return {
            "status": "success",
            "message": f"Task '{title}' updated successfully"
        }


# Example usage
async def main():
    """Example of how to use the TaskAgent."""
    agent = TaskAgent()

    # Example natural language inputs
    examples = [
        "Add a task to buy groceries",
        "I finished the report",
        "Show me my tasks",
        "Delete the cancelled meeting",
        "Update the deadline for the report to Monday"
    ]

    for example in examples:
        result = agent.process_natural_language(example)
        print(f"Input: {example}")
        print(f"Output: {result}")
        print("---")


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())