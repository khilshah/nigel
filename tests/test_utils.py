"""Tests for utility functions."""

from unittest.mock import patch

from utils import execute


def test_execute_calls_web_search():
    """Should execute web_search tool."""
    with patch("utils.web_search", return_value="results") as mock_search:
        result, formatted = execute("web_search", {"query": "test"})

        mock_search.assert_called_once_with(query="test")
        assert result == "results"
        assert "web_search" in formatted


def test_execute_handles_unknown_tool():
    """Should return error for unknown tool."""
    result, formatted = execute("unknown_tool", {})

    assert "Unknown tool" in result
    assert "unknown_tool" in formatted


def test_execute_parses_string_args():
    """Should parse JSON string arguments."""
    with patch("utils.web_search", return_value="results"):
        result, _ = execute("web_search", '{"query": "test"}')
        assert result == "results"
