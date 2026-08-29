"""Tests for Ollama server management."""

from unittest.mock import MagicMock, patch

import requests

from server import OllamaServer


def test_is_running_returns_true_when_server_responds():
    """Should return True when Ollama server is responding."""
    mock_response = MagicMock()
    mock_response.status_code = 200

    server = OllamaServer()
    with patch("server.requests.get", return_value=mock_response):
        assert server.is_running() is True


def test_is_running_returns_false_on_connection_error():
    """Should return False when Ollama server is not reachable."""
    server = OllamaServer()
    with patch("server.requests.get", side_effect=requests.RequestException()):
        assert server.is_running() is False


def test_generate_returns_response():
    """Should return response content from Ollama."""
    mock_response = MagicMock()
    mock_response.json.return_value = {"response": "Hello! I'm Nigel."}

    server = OllamaServer()
    with patch("server.requests.post", return_value=mock_response):
        result = server.generate("Hello")
        assert result == "Hello! I'm Nigel."


def test_generate_uses_correct_endpoint():
    """Should call the correct Ollama API endpoint."""
    mock_response = MagicMock()
    mock_response.json.return_value = {"response": "test"}

    server = OllamaServer(model="llama3.2")
    with patch("server.requests.post", return_value=mock_response) as mock_post:
        server.generate("test prompt")

        mock_post.assert_called_once()
        call_args = mock_post.call_args
        assert call_args[0][0] == "http://localhost:11434/api/generate"
        assert call_args[1]["json"]["model"] == "llama3.2"
        assert call_args[1]["json"]["prompt"] == "test prompt"


