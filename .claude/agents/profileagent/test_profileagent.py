"""
Tests for ProfileAgent
"""

import pytest
from unittest.mock import Mock, patch

from profileagent import ProfileAgent


@pytest.fixture
def profile_agent():
    """Create a ProfileAgent instance for testing."""
    return ProfileAgent()


@pytest.fixture
def sample_auth_context():
    """Sample authentication context for testing."""
    return {
        "user": {
            "id": "user_12345",
            "name": "John Doe",
            "email": "john.doe@example.com",
            "image": "https://example.com/avatar.jpg",
            "createdAt": "2023-01-01T00:00:00Z"
        },
        "provider": "credentials"
    }


def test_initialization_without_auth_context(profile_agent):
    """Test ProfileAgent initializes without authentication context."""
    assert profile_agent.auth_context is None
    assert not profile_agent.is_authenticated()


def test_set_auth_context(profile_agent, sample_auth_context):
    """Test setting authentication context."""
    profile_agent.set_auth_context(sample_auth_context)
    assert profile_agent.auth_context is not None
    assert profile_agent.is_authenticated()


def test_get_user_profile_without_auth(profile_agent):
    """Test getting user profile without authentication."""
    result = profile_agent.get_user_profile()

    assert result["status"] == "error" or "error" in result
    assert "not currently logged in" in result["message"].lower()


def test_get_user_profile_with_auth(profile_agent, sample_auth_context):
    """Test getting user profile with authentication."""
    profile_agent.set_auth_context(sample_auth_context)
    result = profile_agent.get_user_profile()

    assert result["status"] == "success"
    assert "profile" in result
    assert result["profile"]["name"] == "John Doe"
    assert result["profile"]["email"] == "john.doe@example.com"
    assert result["profile"]["id"] == "user_12345"


def test_handle_identity_query_who_am_i(profile_agent, sample_auth_context):
    """Test handling 'Who am I?' query."""
    profile_agent.set_auth_context(sample_auth_context)
    result = profile_agent.handle_identity_query("Who am I?")

    assert result["status"] == "success"
    assert "identity" in result
    assert result["identity"]["name"] == "John Doe"


def test_handle_identity_query_email(profile_agent, sample_auth_context):
    """Test handling email-related query."""
    profile_agent.set_auth_context(sample_auth_context)
    result = profile_agent.handle_identity_query("What is my email?")

    assert result["status"] == "success"
    assert "identity" in result
    assert result["identity"]["email"] == "john.doe@example.com"


def test_handle_identity_query_show_profile(profile_agent, sample_auth_context):
    """Test handling profile query."""
    profile_agent.set_auth_context(sample_auth_context)
    result = profile_agent.handle_identity_query("Show my profile")

    assert result["status"] == "success"
    assert "identity" in result
    assert "name" in result["identity"]
    assert "email" in result["identity"]


def test_handle_identity_query_without_auth(profile_agent):
    """Test handling identity query without authentication."""
    result = profile_agent.handle_identity_query("Who am I?")

    assert result["status"] == "error" or "error" in result
    assert "not currently logged in" in result["message"].lower()


def test_is_authenticated(profile_agent, sample_auth_context):
    """Test authentication status checking."""
    # Initially not authenticated
    assert not profile_agent.is_authenticated()

    # After setting auth context
    profile_agent.set_auth_context(sample_auth_context)
    assert profile_agent.is_authenticated()


def test_format_email_response(profile_agent, sample_auth_context):
    """Test formatting email-only response."""
    profile_agent.set_auth_context(sample_auth_context)
    profile_result = profile_agent.get_user_profile()
    email_response = profile_agent._format_email_response(profile_result)

    assert email_response["status"] == "success"
    assert "email" in email_response["identity"]
    assert email_response["identity"]["email"] == "john.doe@example.com"
    assert "name" not in email_response["identity"]


def test_format_name_response(profile_agent, sample_auth_context):
    """Test formatting name-only response."""
    profile_agent.set_auth_context(sample_auth_context)
    profile_result = profile_agent.get_user_profile()
    name_response = profile_agent._format_name_response(profile_result)

    assert name_response["status"] == "success"
    assert "name" in name_response["identity"]
    assert name_response["identity"]["name"] == "John Doe"
    assert "email" not in name_response["identity"]


def test_multiple_queries_same_session(profile_agent, sample_auth_context):
    """Test multiple queries in the same session."""
    profile_agent.set_auth_context(sample_auth_context)

    # Test multiple different queries
    queries_and_expected_fields = [
        ("Who am I?", ["name"]),
        ("What is my email?", ["email"]),
        ("Show my profile", ["name", "email", "id"])
    ]

    for query, expected_fields in queries_and_expected_fields:
        result = profile_agent.handle_identity_query(query)
        assert result["status"] == "success"
        for field in expected_fields:
            assert field in result["identity"]


if __name__ == "__main__":
    # Run tests if executed directly
    pytest.main([__file__])