# ProfileAgent

ProfileAgent is an Identity and User Information specialist that securely retrieves and displays user profile information when requested, ensuring that sensitive data is handled appropriately and only the logged-in user's data is accessible.

## Overview

ProfileAgent serves as the central authority for user identity information within the system. It operates within the Better Auth session context to provide secure access to user profile data while maintaining strict privacy controls.

## Features

- Secure retrieval of user profile information
- Authentication context integration with Better Auth
- Response to identity queries like "Who am I?", "What is my email?", and "Show my profile"
- Privacy-focused design that only exposes the logged-in user's data
- Integration with the Orchestrator for user-specific identity queries

## Supported Queries

### Identity Queries
- "Who am I?"
- "What is my name?"
- "Show my profile"
- "Tell me about myself"

### Email Queries
- "What is my email?"
- "Show my email"
- "What email am I using?"

### Profile Queries
- "Show my profile"
- "Display my information"
- "Show my account details"

## Security Features

- Authentication context validation before providing any personal information
- Strict access control to only the currently logged-in user's data
- Secure handling of sensitive information
- Privacy-conscious response formatting

## Architecture

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   User Query   │───▶│  ProfileAgent   │───▶│ Better Auth     │
│ "Who am I?"     │    │                 │    │ Session         │
└─────────────────┘    │ • Validate Auth │    │ Context         │
                       │ • Retrieve Info │    │                 │
                       │ • Format Secure │    │                 │
                       │ • Response      │    │                 │
                       └─────────────────┘    └─────────────────┘
```

## Implementation Details

The ProfileAgent works by:

1. **Authentication Validation**: Checking that a valid Better Auth session exists
2. **Profile Retrieval**: Extracting user information from the session context
3. **Secure Formatting**: Preparing responses that respect privacy constraints
4. **Query Processing**: Interpreting natural language queries to determine the appropriate response

## Usage

```python
from profileagent import ProfileAgent

# Initialize the agent
agent = ProfileAgent()

# Set the authentication context (this would come from Better Auth)
auth_context = {
    "user": {
        "id": "user_12345",
        "name": "John Doe",
        "email": "john.doe@example.com",
        "image": "https://example.com/avatar.jpg"
    },
    "provider": "credentials"
}

agent.set_auth_context(auth_context)

# Handle identity queries
response = agent.handle_identity_query("Who am I?")
print(response)  # Contains user's name, email, and other profile info

# Check if user is authenticated
if agent.is_authenticated():
    profile = agent.get_user_profile()
    print(profile)
```

## Dependencies

- Python 3.9+
- Better Auth session context (provided by the system)

## Error Handling

- Returns appropriate messages when no authentication context is available
- Validates session integrity before providing profile information
- Graceful handling of incomplete profile data
- Privacy-aware error responses

## Integration with Orchestrator

ProfileAgent works alongside the Orchestrator agent to handle user-specific identity queries within conversation contexts, providing profile information that can be used to personalize interactions while maintaining security and privacy.

The agent follows the principle of least privilege, only exposing information that belongs to the currently authenticated user and validating session authenticity before any data access.