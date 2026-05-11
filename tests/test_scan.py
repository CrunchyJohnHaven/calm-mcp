"""Smoke tests for the IveStandard mechanical scan."""
from calm_mcp.scan import scan


def test_clean_text_scores_high():
    text = "John wrote this sentence on Monday at noon."
    result = scan(text)
    assert result["score"] >= 4
    # No vague-jargon issues
    assert not any(i["type"] == "vague_jargon" for i in result["issues"])


def test_vague_jargon_flagged():
    text = "Our innovative solutions leverage cutting-edge AI."
    result = scan(text)
    types = {i["type"] for i in result["issues"]}
    assert "vague_jargon" in types
    assert result["score"] < 5


def test_filler_phrase_flagged():
    text = "We're doing this in order to test the system."
    result = scan(text)
    types = {i["type"] for i in result["issues"]}
    assert "filler" in types


def test_passive_voice_flagged():
    text = "The report was written by the team."
    result = scan(text)
    types = {i["type"] for i in result["issues"]}
    assert "passive_voice" in types


def test_strict_mode_increases_severity():
    text = "We very really just actually did this."
    casual = scan(text, strict=False)
    strict = scan(text, strict=True)
    assert sum(i["severity"] for i in strict["issues"]) > sum(
        i["severity"] for i in casual["issues"]
    )
