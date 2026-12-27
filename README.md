# Boot.dev: Build an AI Agent in Python

A learning project built through Boot.dev's guided project. It demonstrates an OpenRouter-backed Python chat client, function declarations, sandboxed file helpers, and a bounded agent loop.

## Setup

Requires Python 3.14 and `uv`.

```sh
uv sync
export OPENROUTER_API_KEY="your-key"
uv run main.py "List the files in the calculator project"
```

The agent uses OpenRouter's `openrouter/free` model route. API keys should be supplied through the environment or a local `.env` file; `.env` is ignored by Git.

## Safety

This is an educational prototype, not a production coding agent. It can write files and execute Python code within its configured `calculator/` working directory. Do not run it with untrusted prompts, expose it as a service, or give it credentials or data you cannot afford to lose.

## Tests

```sh
uv run python -m unittest discover -v
uv run calculator/tests.py
```
