"""Small unit tests for configuration helpers."""

from src.app import get_model


def test_get_model_uses_default_when_unset(monkeypatch):
    monkeypatch.delenv("ANTHROPIC_MODEL", raising=False)
    assert get_model() == "claude-sonnet-4-5"
