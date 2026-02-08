# Research: Full-Stack AI Chatbot Integration with Groq & Glassmorphism UI

**Feature**: AI Chatbot Integration (Phase-III) with Groq & Modern Glassmorphism UI
**Date**: 2026-01-18

## Decision: Update Model Name

**Rationale**: The user specified "Llama-3.3-70b" in the implementation plan, but the current code uses "llama-3.1-70b-versatile". We need to update to the correct model name.

**Alternatives considered**:
- Keep current model name (llama-3.1-70b-versatile)
- Use alternative Groq models (mixtral-8x7b-32768, gemma-7b-it)
- Use the exact model specified by user (llama-3.3-70b)

**Decision**: Update to "llama-3.3-70b" as specified by the user.

## Decision: MCP Tool Integration Approach

**Rationale**: The current orchestrator already implements the required MCP tools (add_task, list_tasks, delete_task, update_task, complete_task) with proper function definitions for tool calling.

**Alternatives considered**:
- Direct function calls without tool definitions
- Separate API endpoints for each operation
- Using the existing tool definitions in the orchestrator

**Decision**: Leverage the existing tool definitions in the orchestrator endpoint as they already match the requirements.

## Decision: Glassmorphism Implementation

**Rationale**: The current ChatWindow component already implements glassmorphism design with backdrop-blur-lg and semi-transparent backgrounds.

**Alternatives considered**:
- Using different blur levels (backdrop-blur-sm, backdrop-blur-xl)
- Different transparency levels (bg-white/70, bg-white/80, bg-white/90)
- Alternative design approaches

**Decision**: Keep current implementation (bg-white/90 backdrop-blur-lg) as it matches the requirements.

## Decision: Framer Motion Animation Patterns

**Rationale**: The current ChatWindow component already uses Framer Motion for smooth animations including:
- AnimatePresence for chat window open/close
- Motion for the floating button
- Animations for message appearance

**Alternatives considered**:
- Different animation libraries
- CSS-only animations
- Different easing functions

**Decision**: Maintain current Framer Motion implementation as it already meets the requirements.

## Decision: Stateless Architecture Implementation

**Rationale**: The current orchestrator already implements the required stateless flow:
- Fetch message history from Neon DB
- Perform intent classification
- Coordinate calls to TaskAgent (MCP tools)
- Ensure all tool responses are saved back to the Message table

**Alternatives considered**:
- Maintaining state in memory/cache
- Different conversation history management approaches
- Alternative database query patterns

**Decision**: Keep the existing stateless implementation as it matches the requirements.

## Decision: Environment Variable Configuration

**Rationale**: The current AI client is already configured to use GROQ_API_KEY environment variable with the correct base URL.

**Alternatives considered**:
- Different environment variable names
- Hardcoded API keys
- Configuration files

**Decision**: Maintain current configuration (GROQ_API_KEY with base_url="https://api.groq.com/openai/v1") as it matches the requirements.