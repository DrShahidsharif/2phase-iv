# TaskAgent

TaskAgent is a specialized worker for todo lifecycle management. It translates natural language user requests into specific tool calls for task management.

## Overview

TaskAgent serves as an intelligent intermediary between natural language user requests and structured task management operations. It understands human-friendly commands and translates them into precise tool calls for adding, listing, completing, deleting, and updating tasks.

## Features

- Natural language processing for task management commands
- Automatic translation of human requests to structured tool calls
- Support for all five core task operations:
  - `add_task`: Creates new tasks
  - `list_tasks`: Retrieves all tasks
  - `complete_task`: Marks tasks as completed
  - `delete_task`: Removes tasks
  - `update_task`: Modifies existing tasks
- Pattern recognition for common task management phrases
- Intelligent task identification and matching

## Supported Commands

### Adding Tasks
- "Add a task to buy groceries"
- "Create a task to finish report by Friday"
- "I need to schedule a meeting"
- "New task: clean the house"

### Listing Tasks
- "Show me my tasks"
- "What do I need to do?"
- "Show my todo list"
- "List all tasks"

### Completing Tasks
- "I finished the report"
- "I completed the assignment"
- "Done with grocery shopping"
- "Complete the meeting"

### Deleting Tasks
- "Delete the cancelled task"
- "Remove the old appointment"
- "Cancel the meeting"
- "Get rid of the old task"

### Updating Tasks
- "Update the deadline for the report to Monday"
- "Change the meeting to tomorrow"
- "Modify the task description"

## Architecture

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   User Input    │───▶│   TaskAgent     │───▶│   MCP Tools     │
│ "I finished    │    │                 │    │                 │
│ the report"     │    │ • NLP Processing│    │ • add_task      │
└─────────────────┘    │ • Translation   │    │ • list_tasks    │
                       │ • Tool Mapping  │    │ • complete_task │
                       └─────────────────┘    │ • delete_task   │
                                              │ • update_task   │
                                              └─────────────────┘
```

## Implementation Details

The TaskAgent uses regular expressions and pattern matching to identify user intentions:

1. **Intent Recognition**: Identifies whether the user wants to add, list, complete, delete, or update a task
2. **Entity Extraction**: Extracts task titles and relevant parameters from natural language
3. **Tool Mapping**: Maps identified intents to appropriate MCP tool calls
4. **Parameter Formatting**: Formats extracted entities into tool-compatible parameters

## Usage

```python
import asyncio
from taskagent import TaskAgent

async def main():
    agent = TaskAgent()

    # Process natural language request
    result = agent.process_natural_language("Add a task to buy groceries")
    print(result)  # Output: {'tool': 'add_task', 'params': {'title': 'buy groceries'}}

    # Process another request
    result = agent.process_natural_language("I finished the report")
    print(result)  # Output: {'tool': 'complete_task', 'params': {'title': 'report'}}

# Run the example
asyncio.run(main())
```

## Dependencies

- Python 3.9+
- Standard library (re, typing, logging)

## Error Handling

- Graceful handling of unrecognized commands
- Fallback to listing tasks when intent is unclear
- Proper error messages for debugging
- Logging for monitoring and troubleshooting

## Extending Functionality

To add new capabilities:

1. Define the new MCP tool in the `mcp_tools` array in `agent.json`
2. Add the tool to the `capabilities` list in `config.yaml`
3. Implement the tool method in the `TaskAgent` class
4. Update the `process_natural_language` method to recognize the new intent
5. Add appropriate patterns in the helper methods