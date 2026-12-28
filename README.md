# AI Personal Assistant (Python)

An early-stage Python project exploring how modern language models can support everyday research and productivity tasks.

## Current status

This repository is an initial, working prototype—not a finished product. The current version provides a command-line chat interface to the Anthropic API and keeps conversation context during the running session. Features such as PDF ingestion, retrieval-augmented generation (RAG), persistent memory, and a web interface are planned, not yet implemented.

## Why this project?

Many people can access powerful AI models, but turning them into useful workflows still requires technical setup and integration. This project explores a modular, understandable foundation that can grow into a personal assistant for asking questions, working with documents, and organizing information.

## Current features

- Python command-line chat interface.
- Anthropic API integration.
- Conversation history maintained for the current session.
- Environment-variable configuration for API credentials.
- Basic error handling and a clear separation between application logic and configuration.

## Requirements

- Python 3.10+
- An Anthropic API key

## Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/YOUR-USERNAME/ai-personal-assistant.git
   cd ai-personal-assistant
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   # Windows PowerShell:
   .venv\Scripts\Activate.ps1
   # macOS/Linux:
   source .venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Copy `.env.example` to `.env` and add your API key:
   ```env
   ANTHROPIC_API_KEY=your_api_key_here
   ANTHROPIC_MODEL=claude-sonnet-4-5
   ```
   Never commit your `.env` file or share your API key.

5. Run the application:
   ```bash
   python -m src.app
   ```

Type `exit` or `quit` to end the session.

## Project structure

```text
ai-personal-assistant/
├── src/
│   ├── __init__.py
│   └── app.py
├── tests/
│   └── test_app.py
├── .env.example
├── .gitignore
├── LICENSE
├── README.md
├── ROADMAP.md
└── requirements.txt
```

## Roadmap

See [ROADMAP.md](ROADMAP.md) for planned milestones. Roadmap items are goals, not claims about completed functionality.

## Contributions and feedback

Bug reports, thoughtful suggestions, and discussions are welcome. As the project develops, I plan to publish implementation notes and invite feedback on architecture, usability, and responsible AI integration.

## Disclaimer

This is an independent learning and development project. It is not affiliated with or endorsed by Anthropic.
