# Day 06 — LLM Fundamentals for Agents

## Objective

Understand LLM fundamentals and implement a natural language task classification system using a hosted language model.

## Concepts Covered

- LLM and Transformer architecture
- Attention mechanism and Query, Key, Value
- Encoder and decoder architectures
- Tokenization and embeddings
- Context windows
- System and user instructions
- Temperature and model parameters
- Inference and training
- Hallucinations and model limitations
- Structured JSON outputs
- Pydantic schema validation
- Error handling

## Technologies Used

- Python
- Groq API
- GPT OSS 20B
- Pydantic
- Python-dotenv

## Project Structure

| File | Description |
|---|---|
| list_models.py | Retrieves available models |
| basic_llm.py | Basic LLM request and token usage |
| system_instructions.py | System prompt and temperature experiments |
| task_classifier.py | Natural language task classification |
| test_validation.py | Schema validation test cases |
| requirements.txt | Project dependencies |
| .env.example | Environment configuration template |

## Setup

1. Install dependencies using `pip install -r requirements.txt`.
2. Create a `.env` file using `.env.example`.
3. Add your Groq API key.
4. Configure the model as `openai/gpt-oss-20b`.

## Run the Application

`python task_classifier.py`

## Run Validation Tests

`python test_validation.py`

## Learning Outcomes

Implemented LLM API integration, experimented with system instructions and temperature, generated structured JSON responses, and implemented schema validation and error handling.

## Limitations

LLM classifications may be inaccurate even when the generated JSON satisfies the schema. Deterministic business rules and authorization checks are necessary for reliable agent applications.

## Security

API credentials are stored in environment variables and excluded from version control.