# Vibe Analyst

Vibe Analyst is an AI-powered assistant that combines static analysis (via tools like Read, Write, and Bash) with "vibe coding" to efficiently handle large context windows and project-level tasks.

## Features

- **Modular Tooling**: Easily add new static analysis or system tools.
- **Solid Principles**: Clean, decoupled architecture designed for extensibility.
- **Future-Ready**: Core logic is separated from the CLI, making it ready for IDE integrations (e.g., VS Code extension).

## Setup

1. **Environment Variables**:
   Copy `.env.example` to `.env` and fill in your OpenRouter API key.
   ```bash
   cp .env.example .env
   ```

2. **Installation**:
   ```bash
   pip install -e .
   ```

## Usage

Run the assistant from your terminal:
```bash
vibe -p "Your prompt here"
```

Example:
```bash
vibe -p "Read the content of pyproject.toml and tell me what dependencies it has."
```

## Collaborating

This project is structured for easy collaboration. To add a new tool:
1. Create a new function in `src/vibe_analyst/tools/system.py` (or a new file).
2. Inherit from the `Tool` base class in `src/vibe_analyst/tools/base.py`.
3. Register your tool in `src/vibe_analyst/cli.py`.
