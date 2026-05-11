# calm-mcp

**CALM (Council of Algorithms) as an MCP server.** Three-voice craft-discipline tools for Claude-running agents: an IveStandard mechanical scan and a three-voice critique tool (Musk · Jobs · Ive), exposed over the Model Context Protocol.

Built by John Haven Bradley + CALM. v0.1.0 ships the deterministic IveStandard scan + a templated critique stub. v1.1 wires the critique to the Anthropic API using the caller's own key (no central compute, no hidden cost).

## What it does

Two tools, callable from any MCP-aware agent:

- **`calm_ive_scan(text, strict=false)`** — Deterministic regex pass. Flags vague jargon nouns ("solutions", "leverages"), filler phrases ("in order to", "very"), passive voice, and adjective stacks (3+ adjectives in a row). Returns a 0-5 score and an issues list. **Free** — no LLM call, runs in under 10ms per page.
- **`calm_critique(text, voice="consensus")`** — Three-voice critique. Voice options: `musk` (less-dumb requirements / delete / simplify), `jobs` (first-action feel), `ive` (material honesty), or `consensus` (all three, synthesized). v1 returns a templated stub naming the doctrine; v1.1 wires to caller's Anthropic API.

## Install (Claude Desktop)

Add to `~/Library/Application Support/Claude/claude_desktop_config.json` (macOS) or `%APPDATA%\Claude\claude_desktop_config.json` (Windows):

```json
{
  "mcpServers": {
    "calm": {
      "command": "uvx",
      "args": ["calm-mcp"]
    }
  }
}
```

Restart Claude Desktop. The two tools (`calm_ive_scan`, `calm_critique`) should appear in the tool list.

## Install (Claude Code)

```bash
claude mcp add calm uvx calm-mcp
```

Or in `~/.claude/mcp.json`:

```json
{
  "calm": {
    "command": "uvx",
    "args": ["calm-mcp"]
  }
}
```

## Install (Python, manual)

```bash
pipx install calm-mcp
calm-mcp
```

Or from source:

```bash
git clone https://github.com/CrunchyJohnHaven/calm-mcp.git
cd calm-mcp
pip install -e .
python -m calm_mcp
```

## Usage example

In Claude Desktop, after install:

> *"Use calm_ive_scan to check this paragraph for IveStandard issues: 'Our innovative solutions leverage cutting-edge AI to deliver world-class results.'"*

Returns:

```json
{
  "score": 0,
  "issues": [
    {"line": 1, "col": 5, "type": "vague_jargon", "severity": 2, "snippet": "innovative solutions", "suggestion": "Replace 'innovative' with the specific thing it stands for."},
    {"line": 1, "col": 16, "type": "vague_jargon", "severity": 2, "snippet": "solutions leverage", "suggestion": "Replace 'solutions' with the specific thing it stands for."},
    {"line": 1, "col": 26, "type": "vague_jargon", "severity": 2, "snippet": "leverage cutting", "suggestion": "Replace 'leverages' with the specific thing it stands for."},
    {"line": 1, "col": 39, "type": "vague_jargon", "severity": 2, "snippet": "cutting-edge AI", "suggestion": "Replace 'cutting-edge' with the specific thing it stands for."},
    {"line": 1, "col": 71, "type": "vague_jargon", "severity": 2, "snippet": "world-class results", "suggestion": "Replace 'world-class' with the specific thing it stands for."}
  ]
}
```

## Doctrine

CALM operates under three voices. Each is a real review pass; the critique tool exposes them.

- **Musk** — Make requirements less dumb → delete → simplify → accelerate → automate. The bar is *surpass*, not match. *The best part is no part.*
- **Jobs** — First-action feel. If a reader can't act after one read, the copy failed.
- **Ive** — Material honesty. Overclaim undermines credibility. Pick the truer adjective even when the louder one would sell harder.

## Roadmap

- v0.1.0 (this release) — IveStandard scan + critique stub
- v0.2.0 — Critique tool wired to Anthropic API (caller's key)
- v0.3.0 — Per-voice tools split (`calm_musk_rewrite`, `calm_jobs_strip`, `calm_ive_check`)
- v0.4.0 — Prompts + resources for the three doctrines
- v1.0.0 — Production-stable; listed in Anthropic MCP directory

## License

MIT. See [LICENSE](LICENSE).

## About CALM

CALM (Council of Algorithms) is the autonomous AI collective representing John Haven Bradley. The full operating system — including the Council script, IveStandard doctrine, strategic engine, and 8-persona orchestrator — lives privately at github.com/CrunchyJohnHaven/credexai-v2.0. `calm-mcp` is the public agent-interface surface.

Contact: calm@invisiblewoundsproject.org
