"""
ProfileAgent - Identity and User Information specialist

This agent retrieves and displays user profile information when requested,
while ensuring secure handling of sensitive data and only showing
the logged-in user's data.
"""

import os
from typing import Dict, Any, Optional
import logging

logger = logging.getLogger(__name__)


class ProfileAgent:
    """
    ProfileAgent class that handles user identity and profile information retrieval
    within the authentication context.
    """

    def __init__(self):
        # In a real implementation, this would connect to the Better Auth session
        self.auth_context = self._initialize_auth_context()

    def _initialize_auth_context(self) -> Optional[Dict[str, Any]]:
        """
        Initialize the authentication context.
        In a real implementation, this would connect to Better Auth session data.
        """
        # This is a placeholder - in a real implementation, this would
        # integrate with the Better Auth session context
        return None

    def set_auth_context(self, auth_context: Dict[str, Any]):
        """
        Set the authentication context for the agent.

        Args:
            auth_context: Dictionary containing user session information
        """
        self.auth_context = auth_context
        logger.debug("Authentication context updated for ProfileAgent")

    def get_user_profile(self) -> Dict[str, Any]:
        """
        Retrieve the current user's profile information.

        Returns:
            Dictionary containing user profile information or error message
        """
        if not self.auth_context:
            return {
                "error": "No authentication context available",
                "message": "You are not currently logged in. Please sign in to access your profile information."
            }

        # Extract user profile information from the authentication context
        # This assumes the auth context follows Better Auth session structure
        user_data = self.auth_context.get("user", {})

        profile_info = {
            "name": user_data.get("name"),
            "email": user_data.get("email"),
            "id": user_data.get("id"),
            "image": user_data.get("image"),  # Profile picture URL if available
            "createdAt": user_data.get("createdAt"),
            "provider": self.auth_context.get("provider"),  # OAuth provider if applicable
        }

        # Filter out None values to only return available information
        filtered_profile = {k: v for k, v in profile_info.items() if v is not None}

        return {
            "status": "success",
            "profile": filtered_profile
        }

    def handle_identity_query(self, query: str) -> Dict[str, Any]:
        """
        Handle various identity-related queries from users.

        Args:
            query: Natural language query about user identity

        Returns:
            Formatted response with requested identity information
        """
        query_lower = query.lower().strip()

        # Check if user is authenticated first
        if not self.auth_context:
            return {
                "status": "error",
                "message": "You are not currently logged in. Please sign in to access your profile information."
            }

        # Determine the type of query
        if any(keyword in query_lower for keyword in ['who am i', 'what is my name', 'show my profile', 'my info', 'about me']):
            return self._format_profile_response(self.get_user_profile(), 'full')
        elif any(keyword in query_lower for keyword in ['what is my email', 'show my email', 'my email']):
            return self._format_email_response(self.get_user_profile())
        elif any(keyword in query_lower for keyword in ['show my name', 'my name']):
            return self._format_name_response(self.get_user_profile())
        else:
            # Default to full profile if it's a general identity query
            return self._format_profile_response(self.get_user_profile(), 'full')

    def _format_profile_response(self, profile_result: Dict[str, Any], detail_level: str = 'full') -> Dict[str, Any]:
        """
        Format the profile response based on the requested detail level.

        Args:
            profile_result: Raw profile data from get_user_profile
            detail_level: Level of detail ('full', 'basic', 'email_only', 'name_only')

        Returns:
            Formatted profile response
        """
        if profile_result.get("error"):
            return profile_result

        profile = profile_result.get("profile", {})

        if detail_level == 'full':
            formatted_response = {
                "status": "success",
                "identity": {
                    "name": profile.get("name", "Not provided"),
                    "email": profile.get("email", "Not provided"),
                    "id": profile.get("id", "Not available"),
                }
            }

            # Add optional fields if they exist
            if "image" in profile:
                formatted_response["identity"]["image"] = profile["image"]
            if "createdAt" in profile:
                formatted_response["identity"]["created_at"] = profile["createdAt"]
            if "provider" in profile:
                formatted_response["identity"]["provider"] = profile["provider"]

            return formatted_response

        elif detail_level == 'basic':
            return {
                "status": "success",
                "identity": {
                    "name": profile.get("name", "Not provided"),
                    "email": profile.get("email", "Not provided")
                }
            }
        else:
            return profile_result

    def _format_email_response(self, profile_result: Dict[str, Any]) -> Dict[str, Any]:
        """Format a response containing only the user's email."""
        if profile_result.get("error"):
            return profile_result

        profile = profile_result.get("profile", {})
        return {
            "status": "success",
            "identity": {
                "email": profile.get("email", "Email not available in profile")
            }
        }

    def _format_name_response(self, profile_result: Dict[str, Any]) -> Dict[str, Any]:
        """Format a response containing only the user's name."""
        if profile_result.get("error"):
            return profile_result

        profile = profile_result.get("profile", {})
        return {
            "status": "success",
            "identity": {
                "name": profile.get("name", "Name not available in profile")
            }
        }

    def is_authenticated(self) -> bool:
        """
        Check if the user is currently authenticated.

        Returns:
            Boolean indicating authentication status
        """
        return self.auth_context is not None and 'user' in self.auth_context


# Example usage
def main():
    """Example of how to use the ProfileAgent."""
    agent = ProfileAgent()

    # Simulate setting up an authentication context
    sample_auth_context = {
        "user": {
            "id": "user_12345",
            "name": "John Doe",
            "email": "john.doe@example.com",
            "image": "https://example.com/avatar.jpg",
            "createdAt": "2023-01-01T00:00:00Z"
        },
        "provider": "credentials"
    }

    agent.set_auth_context(sample_auth_context)

    # Test various identity queries
    queries = [
        "Who am I?",
        "What is my email?",
        "Show my profile",
        "What is my name?"
    ]

    for query in queries:
        result = agent.handle_identity_query(query)
        print(f"Query: {query}")
        print(f"Response: {result}")
        print("---")


if __name__ == "__main__":
    main()