"""Tests for OllamaServer lifecycle."""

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


def test_start_does_nothing_when_already_running():
    """Should not start a new process if server is already running."""
    server = OllamaServer()
    with patch.object(server, "is_running", return_value=True):
        with patch("server.subprocess.Popen") as mock_popen:
            server.start()
            mock_popen.assert_not_called()


def test_start_launches_process_when_not_running():
    """Should start ollama serve when server is not running."""
    server = OllamaServer()
    is_running_returns = [False, True]

    with patch.object(server, "is_running", side_effect=is_running_returns):
        with patch("server.subprocess.Popen") as mock_popen:
            server.start()
            mock_popen.assert_called_once()
            assert server._process is not None


def test_stop_terminates_process_when_started():
    """Should terminate process if we started it."""
    server = OllamaServer()
    mock_process = MagicMock()
    server._process = mock_process

    server.stop()

    mock_process.terminate.assert_called_once()
    mock_process.wait.assert_called_once_with(timeout=5)
    assert server._process is None


def test_stop_uses_pkill_when_not_started():
    """Should use pkill if we didn't start the process."""
    server = OllamaServer()
    server._process = None

    with patch("server.subprocess.run") as mock_run:
        server.stop()
        mock_run.assert_called_once_with(["pkill", "-x", "ollama"], capture_output=True)
