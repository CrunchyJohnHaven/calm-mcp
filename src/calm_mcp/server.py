"""calm-mcp MCP server — FastMCP entrypoint.

Run via: `python -m calm_mcp` or `calm-mcp` console-script (after pip install).
Caller plugs this into claude_desktop_config.json or Claude Code MCP config.

Tools exposed v1:
- calm_ive_scan(text, strict=false) — IveStandard mechanical check (deterministic, free)
- calm_critique(text, voice="consensus") — three-voice critique (v1 templated stub)
"""
from typing import Literal
from mcp.server.fastmcp import FastMCP

from .scan import scan as ive_scan

mcp = FastMCP("calm-mcp")


@mcp.tool()
def calm_ive_scan(text: str, strict: bool = False) -> dict:
    """Run CALM's IveStandard mechanical scan on a block of text.

    Flags vague jargon nouns, filler phrases, passive voice, and adjective stacks.
    Returns a 0-5 score and a list of issues with line/column/suggestion.
    Free: no LLM call, runs in under 10ms per page.

    Args:
        text: The text to scan (any length; line-by-line analysis).
        strict: When True, raises severity on filler and passive voice (for
            customer-facing marketing copy).

    Returns:
        {"score": int (0-5), "issues": [{"line": int, "col": int, "type": str,
            "severity": int (1-3), "snippet": str, "suggestion": str}, ...]}
    """
    return ive_scan(text, strict=strict)


@mcp.tool()
def calm_critique(
    text: str,
    voice: Literal["musk", "jobs", "ive", "consensus"] = "consensus",
) -> dict:
    """Run CALM's three-voice critique on a block of text.

    v1 returns a templated response that names the requested voice and walks the
    caller through the doctrine that voice operates under. v1.1 will wire this
    to the Anthropic API (caller's own API key, no central compute) for the full
    Council critique.

    Args:
        text: The text to critique.
        voice: Which voice to channel. "consensus" runs all three and synthesizes.

    Returns:
        {"voice": str, "critique": str, "doctrine_ref": str, "v": "1.0-stub"}
    """
    doctrine = {
        "musk": "Make requirements less dumb → delete → simplify → accelerate → automate. "
                "The bar is surpass, not match. The best part is no part.",
        "jobs": "First action feel. Strip the text of every word a designer would "
                "delete first. If a user can't act after one read, the copy failed.",
        "ive": "Material honesty. If the text overclaims, the artifact undermines its "
               "own credibility. Pick the truer adjective even when the louder one "
               "would sell harder.",
        "consensus": "Three voices, one decision. Musk cuts requirements, Jobs cuts "
                     "verbiage, Ive cuts overclaim. The synthesis ships when all "
                     "three would sign.",
    }
    return {
        "voice": voice,
        "critique": f"Stub critique. Wire to Anthropic API in v1.1. "
                   f"Requested voice: {voice}. Text length: {len(text)} chars.",
        "doctrine_ref": doctrine[voice],
        "v": "1.0-stub",
    }


def main():
    """Entry point for `python -m calm_mcp` / `calm-mcp`."""
    mcp.run()


if __name__ == "__main__":
    main()
