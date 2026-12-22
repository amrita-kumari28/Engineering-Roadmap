# Day 08 — Multi-Tool ReAct Agent

## Overview

A Python-based intelligent task management agent that uses LLM function calling and a bounded ReAct-style execution loop to dynamically select and execute tools.

## Features

- Calculator tool
- Local date and time retrieval
- Task lookup by ID
- Category-based task statistics
- Multi-step tool execution
- Automatic JSON Schema generation
- Strict Pydantic argument validation
- Structured error handling
- Maximum iteration and tool-call limits

## Technologies

- Python
- Groq API
- GPT-OSS 20B
- Pydantic
- JSON Schema
- Python-dotenv

## Setup

1. Install dependencies using `pip install -r requirements.txt`.
2. Copy `.env.example` to `.env`.
3. Configure your Groq API key.
4. Run `python agent.py`.

## Testing

- `python test_tools.py`
- `python test_registry.py`
- `python test_task_stats.py`

## Concepts Implemented

- Function and tool calling
- Tool registration
- Action-observation loops
- ReAct architecture
- Argument validation
- Separation of Concerns
- Open/Closed Principle
- Bounded agent execution

## Limitations

- Uses a simulated local task dataset.
- Requires internet access and a valid Groq API key.
- Does not maintain persistent conversation memory.
- Does not yet integrate with the Spring Boot TaskManager API.