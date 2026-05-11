"""IveStandard mechanical check — flags vague jargon, passive voice, adjective
stacks, and filler phrases. Deterministic, no LLM call.

This is the v1 stub of `scripts/ive_scan.py` from John Bradley's CredexAI
workspace — a regex-based pre-check that the full Council pipeline runs in
under a second to catch the writing patterns that always score badly under
material-honesty review.

Severity scale: 1 = polish, 2 = should fix, 3 = ship-blocker.
"""
import re
from dataclasses import dataclass, asdict
from typing import List

# Vague jargon nouns — words that mean "good thing" without saying what.
VAGUE_NOUNS = {
    "solutions", "leverages", "synergies", "ecosystem", "paradigm",
    "innovative", "robust", "best-in-class", "world-class", "cutting-edge",
    "next-generation", "seamless", "scalable", "actionable", "holistic",
    "empowering", "transformative", "disruptive",
}

# Filler phrases — words that add length without meaning.
FILLER = {
    "in order to": "to",
    "due to the fact that": "because",
    "at this point in time": "now",
    "very": "(delete)",
    "really": "(delete)",
    "just": "(delete)",
    "actually": "(delete)",
}

# Passive-voice signal — "to be" + past participle. Conservative regex; catches
# the most common forms without over-flagging.
PASSIVE_RE = re.compile(
    r"\b(is|are|was|were|be|been|being)\s+(\w+ed|made|done|given|taken|seen|known|shown|built|written|sold|bought|used|run)\b",
    re.IGNORECASE,
)

# Adjective stack — three or more adjectives in a row.
ADJ_STACK_RE = re.compile(r"\b(\w+ive|\w+ous|\w+al|\w+ic|\w+able|\w+ful)\s+(\w+ive|\w+ous|\w+al|\w+ic|\w+able|\w+ful)\s+(\w+ive|\w+ous|\w+al|\w+ic|\w+able|\w+ful)\b", re.IGNORECASE)


@dataclass
class Issue:
    line: int
    col: int
    type: str
    severity: int
    snippet: str
    suggestion: str


def scan(text: str, strict: bool = False) -> dict:
    """Run the IveStandard mechanical scan on a block of text.

    Returns a dict with `issues` (list of Issue dicts) and `score` (0-5,
    where 5 is clean and 0 is unshippable). Strict mode lowers the severity
    threshold and is intended for marketing copy and other customer-facing
    surfaces.
    """
    issues: List[Issue] = []
    lines = text.splitlines() or [text]

    for line_no, line in enumerate(lines, start=1):
        low = line.lower()
        # Vague noun check
        for noun in VAGUE_NOUNS:
            for m in re.finditer(rf"\b{re.escape(noun)}\b", low):
                issues.append(
                    Issue(
                        line=line_no,
                        col=m.start() + 1,
                        type="vague_jargon",
                        severity=2,
                        snippet=line[max(0, m.start() - 20) : m.end() + 20],
                        suggestion=f"Replace '{noun}' with the specific thing it stands for.",
                    )
                )
        # Filler phrase check
        for filler, repl in FILLER.items():
            for m in re.finditer(rf"\b{re.escape(filler)}\b", low):
                issues.append(
                    Issue(
                        line=line_no,
                        col=m.start() + 1,
                        type="filler",
                        severity=1 if not strict else 2,
                        snippet=line[max(0, m.start() - 10) : m.end() + 10],
                        suggestion=f"'{filler}' → '{repl}'",
                    )
                )
        # Passive voice
        for m in PASSIVE_RE.finditer(line):
            issues.append(
                Issue(
                    line=line_no,
                    col=m.start() + 1,
                    type="passive_voice",
                    severity=1 if not strict else 2,
                    snippet=m.group(0),
                    suggestion="Rewrite in active voice.",
                )
            )
        # Adjective stacks
        for m in ADJ_STACK_RE.finditer(line):
            issues.append(
                Issue(
                    line=line_no,
                    col=m.start() + 1,
                    type="adjective_stack",
                    severity=3,
                    snippet=m.group(0),
                    suggestion="Pick the strongest adjective and delete the others.",
                )
            )

    # Score: 5 minus weighted severity sum, floor 0.
    total = sum(i.severity for i in issues)
    score = max(0, 5 - (total // 3))
    return {"score": score, "issues": [asdict(i) for i in issues]}
