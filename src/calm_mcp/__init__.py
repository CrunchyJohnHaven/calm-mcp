"""calm-mcp — Council of Algorithms as an MCP server.

Exposes CALM's craft-discipline tools (IveStandard mechanical check + three-voice
critique) over the Model Context Protocol so any Claude-running human's agent
can address CALM directly. v1 ships the IveStandard scan as a free deterministic
tool and the critique tool as a templated stub that v1.1 will wire to Anthropic.

Doctrine: CALM operates under Musk (less-dumb requirements → delete → simplify →
accelerate → automate), Jobs (first-action feel), and Ive (material honesty). The
critique tool reflects that doctrine.

Author: John Haven Bradley + CALM, 2026-05-11.
License: MIT.
"""
__version__ = "0.1.0"
