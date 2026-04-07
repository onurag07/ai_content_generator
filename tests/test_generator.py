# test_generator.py - pytest tests for the content pipeline.
# Uses mocks so NO real API calls happen during testing.

import pytest
from unittest.mock import patch, MagicMock
from langchain_core.documents import Document
from app.agents import research_topic
from app.chains import parse_outline_to_sections, evaluate_content


# ── TEST 1: Outline parsing (no API needed — pure logic test) ─────────────────


def test_parse_outline_with_headings():
    """Outline with ## headings should split into multiple sections."""
    outline = """## Introduction
- Point 1
- Point 2

## Main Topic
- Fact A

## Conclusion
- Summary"""
    sections = parse_outline_to_sections(outline)
    assert len(sections) == 3
    assert isinstance(sections[0], Document)
    assert "Introduction" in sections[0].page_content


def test_parse_outline_no_headings_fallback():
    """Plain text outline with no ## headings returns one section (fallback)."""
    outline = "Just plain text without any heading markers"
    sections = parse_outline_to_sections(outline)
    assert len(sections) == 1


def test_parse_outline_empty_string():
    """Empty outline should not crash — returns one empty Document."""
    sections = parse_outline_to_sections("")
    assert isinstance(sections, list)


# ── TEST 2: Research agent edge cases ─────────────────────────────────────────


def test_research_empty_results_fallback():
    """If Tavily returns no results, research_topic returns a fallback string."""
    with patch("app.agents.TavilyClient") as mock:
        mock.return_value.search.return_value = {"results": []}
        result = research_topic("some obscure topic")
        assert isinstance(result, str)
        assert len(result) > 0  # not empty


def test_research_api_error_fallback():
    """If Tavily raises an exception, research_topic does NOT crash."""
    with patch("app.agents.TavilyClient") as mock:
        mock.return_value.search.side_effect = Exception("Rate limit reached")
        result = research_topic("anything")
        assert isinstance(result, str)  # fallback string returned, no crash


def test_research_formats_results_correctly():
    """research_topic should include FINDING labels and source info."""
    with patch("app.agents.TavilyClient") as mock:
        mock.return_value.search.return_value = {
            "results": [
                {
                    "title": "Test Article",
                    "content": "AI improves diagnosis accuracy by 40 percent.",
                    "url": "https://example.com",
                }
            ]
        }
        result = research_topic("AI healthcare")
        assert "FINDINGS 1" in result
        assert "Test Article" in result


# ── TEST 3: Evaluator handles bad JSON ────────────────────────────────────────


def test_evaluate_bad_json_fallback():
    """If Gemini returns non-JSON text, evaluate_content uses fallback scores."""
    with patch("app.chains.get_llm") as mock_get_llm:
        # With StrOutputParser, the invoke returns a string. 
        # We mock the LLM's invoke to return a mock message with a content attribute string.
        mock_get_llm.return_value.invoke.return_value = MagicMock(content="Not valid JSON at all")
        
        scores = evaluate_content("some content", "AI", "professional", 600, "")
        assert isinstance(scores, dict)
        assert "overall_score" in scores  # fallback keys are present
        assert "reading_ease" in scores  # textstat always runs
