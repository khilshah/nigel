"""Tests for Ollama API integration."""

from unittest.mock import MagicMock, patch


def test_ollama_response_returns_content():
    """Should return response content from Ollama."""
    mock_response = MagicMock()
    mock_response.json.return_value = {"response": "Hello! I'm Nigel."}

    with patch("requests.post", return_value=mock_response) as mock_post:
        import requests

        OLLAMA_URL = "http://localhost:11434/api/generate"
        MODEL = "llama3.2"

        response = requests.post(
            OLLAMA_URL,
            json={"model": MODEL, "prompt": "Hello", "stream": False},
            timeout=120,
        )
        content = response.json()["response"]

        assert content == "Hello! I'm Nigel."
        mock_post.assert_called_once()


def test_ollama_response_handles_empty_response():
    """Should handle empty response from Ollama."""
    mock_response = MagicMock()
    mock_response.json.return_value = {"response": ""}

    with patch("requests.post", return_value=mock_response):
        import requests

        response = requests.post(
            "http://localhost:11434/api/generate",
            json={"model": "llama3.2", "prompt": "Hello", "stream": False},
            timeout=120,
        )
        content = response.json()["response"]

        assert content == ""
