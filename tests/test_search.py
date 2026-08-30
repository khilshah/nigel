"""Tests for web search functionality."""

from unittest.mock import MagicMock, patch

from search import web_search


def test_web_search_formats_results():
    """Should format search results correctly."""
    mock_results = [
        {"title": "Result 1", "href": "https://example.com/1", "body": "First result body"},
        {"title": "Result 2", "href": "https://example.com/2", "body": "Second result body"},
    ]

    with patch("search.DDGS") as mock_ddgs_class:
        mock_ddgs = MagicMock()
        mock_ddgs.text.return_value = mock_results
        mock_ddgs_class.return_value = mock_ddgs

        result = web_search("test query")

        assert "1. Result 1" in result
        assert "https://example.com/1" in result
        assert "2. Result 2" in result


def test_web_search_returns_no_results_message():
    """Should return message when no results found."""
    with patch("search.DDGS") as mock_ddgs_class:
        mock_ddgs = MagicMock()
        mock_ddgs.text.return_value = []
        mock_ddgs_class.return_value = mock_ddgs

        result = web_search("nonexistent query")

        assert result == "No results found."
