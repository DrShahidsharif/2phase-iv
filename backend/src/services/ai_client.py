"""
AI Client Service for Groq API Integration

This module provides a client for the Groq API using OpenAI library structure
to handle AI-powered conversations and tool calling functionality for the Todo application.
"""

import os
import asyncio
import logging
from typing import Dict, List, Optional, Any
from openai import AsyncOpenAI
from openai._exceptions import APIConnectionError, RateLimitError, APIStatusError, APITimeoutError
from dotenv import load_dotenv

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Load environment variables
load_dotenv()

class GroqAIClient:
    """
    Groq API client using OpenAI library structure for handling AI conversations and tool calling.
    Enhanced with connection stability, retry logic, and comprehensive error handling.
    """

    def __init__(self, max_retries: int = 3, timeout: int = 20):
        """
        Initialize the Groq client with API key and base URL from environment variables.

        Args:
            max_retries: Maximum number of retry attempts for failed requests
            timeout: Timeout in seconds for API requests
        """
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise ValueError("GROQ_API_KEY environment variable is required")

        # Configure the OpenAI client to use Groq's API endpoint with enhanced settings
        self.client = AsyncOpenAI(
            api_key=api_key,
            base_url="https://api.groq.com/openai/v1",  # Groq's OpenAI-compatible endpoint
            timeout=timeout,
            max_retries=max_retries,
        )
        self.model = "llama-3.1-8b-instant"  # Updated to correct model name
        self.max_retries = max_retries
        self.timeout = timeout

    async def chat_completion(
        self,
        messages: List[Dict[str, str]],
        tools: Optional[List[Dict[str, Any]]] = None,
        tool_choice: Optional[str] = None,
        temperature: float = 0.7,
        max_tokens: Optional[int] = None
    ) -> Dict[str, Any]:
        """
        Create a chat completion using the Groq API through OpenAI library structure.

        Args:
            messages: List of message dictionaries with 'role' and 'content'
            tools: Optional list of tool definitions for function calling
            tool_choice: Optional tool choice parameter
            temperature: Controls randomness in response (0.0 to 1.0)
            max_tokens: Maximum number of tokens in response

        Returns:
            Dictionary containing the AI response
        """
        # Log the incoming messages for debugging
        logger.info(f"Sending messages to Groq API, model: {self.model}")
        for i, msg in enumerate(messages):
            logger.info(f"Message {i}: Role={msg['role']}, Content='{msg['content']}'")

        if tools:
            logger.info(f"Tools provided: {len(tools)} tools available")

        retry_count = 0

        while retry_count <= self.max_retries:
            try:
                # Prepare the request parameters
                params = {
                    "model": self.model,
                    "messages": messages,
                    "temperature": temperature,
                }

                # Add optional parameters if provided
                if tools:
                    params["tools"] = tools
                    if tool_choice:
                        params["tool_choice"] = tool_choice

                if max_tokens:
                    params["max_tokens"] = max_tokens

                # Make the API call using the OpenAI-compatible Groq endpoint
                logger.info(f"Making API call to Groq with model: {self.model}")
                response = await self.client.chat.completions.create(**params)

                # Log successful API call
                logger.info(f"Groq API call successful, model: {self.model}, tokens used: {response.usage.total_tokens if response.usage else 'unknown'}")

                # Log the response for debugging
                if response.choices:
                    for i, choice in enumerate(response.choices):
                        logger.info(f"Choice {i}: Role={choice.message.role}, Content='{choice.message.content}', Tool calls: {len(choice.message.tool_calls or [])}")

                # Return the response in a standardized format
                return {
                    "id": response.id,
                    "choices": [
                        {
                            "index": choice.index,
                            "message": {
                                "role": choice.message.role,
                                "content": choice.message.content,
                                "tool_calls": [
                                    {
                                        "id": tool_call.id,
                                        "function": {
                                            "name": tool_call.function.name,
                                            "arguments": tool_call.function.arguments
                                        },
                                        "type": tool_call.type
                                    }
                                    for tool_call in choice.message.tool_calls or []
                                ] if hasattr(choice.message, 'tool_calls') else []
                            },
                            "finish_reason": choice.finish_reason
                        }
                        for choice in response.choices
                    ],
                    "usage": {
                        "prompt_tokens": response.usage.prompt_tokens if response.usage else 0,
                        "completion_tokens": response.usage.completion_tokens if response.usage else 0,
                        "total_tokens": response.usage.total_tokens if response.usage else 0
                    } if response.usage else None
                }

            except RateLimitError as e:
                retry_count += 1
                if retry_count > self.max_retries:
                    logger.error(f"Rate limit exceeded after {self.max_retries} retries: {str(e)}")
                    raise Exception(f"Rate limit exceeded: {str(e)}")

                # Exponential backoff: wait 2^retry_count seconds
                wait_time = 2 ** retry_count
                logger.warning(f"Rate limited, waiting {wait_time}s before retry {retry_count}/{self.max_retries}")
                await asyncio.sleep(wait_time)

            except APIConnectionError as e:
                retry_count += 1
                if retry_count > self.max_retries:
                    logger.error(f"Connection error after {self.max_retries} retries: {str(e)}")
                    raise Exception(f"Connection error: {str(e)}")

                wait_time = 2 ** retry_count
                logger.warning(f"Connection error, retrying in {wait_time}s ({retry_count}/{self.max_retries})")
                await asyncio.sleep(wait_time)

            except APITimeoutError as e:
                retry_count += 1
                if retry_count > self.max_retries:
                    logger.error(f"API timeout after {self.max_retries} retries: {str(e)}")
                    raise Exception(f"API timeout: {str(e)}")

                wait_time = 2 ** retry_count
                logger.warning(f"API timeout, retrying in {wait_time}s ({retry_count}/{self.max_retries})")
                await asyncio.sleep(wait_time)

            except APIStatusError as e:
                # These are typically client errors (4xx) that shouldn't be retried
                logger.error(f"API status error (status {e.status_code}): {str(e)}")
                raise Exception(f"API status error: {str(e)}")

            except Exception as e:
                # Handle any other unexpected errors
                logger.error(f"Unexpected error in Groq API call: {str(e)}")
                raise Exception(f"Unexpected error calling Groq API: {str(e)}")


