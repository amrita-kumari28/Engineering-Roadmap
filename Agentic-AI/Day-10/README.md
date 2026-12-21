# Day 10 - LangChain Task Assistant

## Overview
A tool-calling task management assistant built using
LangChain, LangGraph and the Groq API.

## Concepts Covered
- LangChain architecture
- Chat model interfaces
- Message objects
- Prompt templates and LCEL
- Structured tool inputs using Pydantic
- Automatic tool execution
- Agent construction
- Middleware and error handling
- Model and tool execution limits
- Execution history and streaming

## Project Files
- model_config.py: Reusable model configuration
- basic_model.py: Basic model invocation
- prompt_demo.py: Prompt templates and LCEL
- task_data.py: Sample task dataset
- tools.py: Calculator and task lookup tools
- test_tools.py: Independent tool tests
- middleware.py: Logging and error handling
- agent.py: LangChain agent implementation
- inspect_agent.py: Agent execution history
- stream_demo.py: Streaming execution updates

## Setup
1. Install dependencies using pip install -r requirements.txt
2. Copy .env.example to .env
3. Configure your Groq API key and model
4. Run python test_tools.py
5. Run python agent.py

## Limitations
- Uses a local sample dataset
- Requires a compatible Groq model and API access
- Does not implement persistent conversation memory
- Structured-output assignment is deferred

## Security
API credentials are stored in environment variables
and excluded from version control.
