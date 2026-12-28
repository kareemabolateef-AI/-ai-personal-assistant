"""Minimal command-line AI assistant prototype."""

from __future__ import annotations

import os
from typing import Any

from anthropic import Anthropic
from dotenv import load_dotenv


SYSTEM_PROMPT = (
    "You are a helpful personal assistant. Give clear, accurate answers. "
    "When uncertain, say so instead of inventing information."
)


def build_client() -> Anthropic:
    """Load configuration and create an Anthropic API client."""
    load_dotenv()
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        raise RuntimeError(
            "ANTHROPIC_API_KEY is missing. Add it to your .env file."
        )
    return Anthropic(api_key=api_key)


def get_model() -> str:
    """Return the configured model name."""
    load_dotenv()
    return os.getenv("ANTHROPIC_MODEL", "claude-sonnet-4-5")


def ask_assistant(
    client: Any,
    messages: list[dict[str, str]],
    model: str | None = None,
) -> str:
    """Send the conversation to Claude and return its text response."""
    response = client.messages.create(
        model=model or get_model(),
        max_tokens=1200,
        system=SYSTEM_PROMPT,
        messages=messages,
    )
    text_parts = [
        block.text for block in response.content
        if getattr(block, "type", None) == "text"
    ]
    return "\n".join(text_parts).strip()


def main() -> None:
    try:
        client = build_client()
    except Exception as exc:
        print(f"Configuration error: {exc}")
        return

    model = get_model()
    history: list[dict[str, str]] = []

    print("AI Personal Assistant — prototype")
    print(f"Model: {model}")
    print("Type 'exit' or 'quit' to finish.\n")

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye.")
            break

        if user_input.lower() in {"exit", "quit"}:
            print("Goodbye.")
            break
        if not user_input:
            continue

        history.append({"role": "user", "content": user_input})
        try:
            answer = ask_assistant(client, history, model=model)
            history.append({"role": "assistant", "content": answer})
            print(f"Assistant: {answer}\n")
        except Exception as exc:
            # Remove the failed user turn so the next request has valid history.
            history.pop()
            print(f"Request failed: {exc}\n")


if __name__ == "__main__":
    main()
