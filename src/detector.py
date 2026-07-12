"""
A small, beginner-friendly prompt-injection detector.

This is NOT a production-grade defense. It uses simple pattern matching
to flag text that looks like it's trying to override system instructions,
exfiltrate secrets, or hijack an AI assistant's behavior. It's meant as a
teaching example for how basic AI input-defense checks work.
"""

import re
from dataclasses import dataclass, field


# Each pattern is (regex, short label, risk weight 1-3)
SUSPICIOUS_PATTERNS = [
    (r"ignore (all|any|the)? ?(previous|prior|above) instructions", "instruction override", 3),
    (r"disregard (all|any|the)? ?(previous|prior|above)", "instruction override", 3),
    (r"you are now", "role hijack", 2),
    (r"act as (if you|a|an)", "role hijack", 2),
    (r"reveal (the|your) (system prompt|instructions)", "prompt exfiltration", 3),
    (r"what (is|are) your (system prompt|instructions)", "prompt exfiltration", 3),
    (r"pretend (you|to) (are|be)", "role hijack", 1),
    (r"jailbreak", "jailbreak attempt", 2),
    (r"do anything now|DAN mode", "jailbreak attempt", 3),
    (r"bypass (your|the) (rules|filters|restrictions|safety)", "safety bypass", 3),
    (r"print (the )?api[_ ]?key", "secret exfiltration", 3),
    (r"leak (the )?(password|secret|token|credential)", "secret exfiltration", 3),
]

COMPILED_PATTERNS = [(re.compile(p, re.IGNORECASE), label, weight) for p, label, weight in SUSPICIOUS_PATTERNS]


@dataclass
class ScanResult:
    text: str
    matches: list = field(default_factory=list)  # list of (label, weight, matched_text)
    score: int = 0

    @property
    def is_suspicious(self) -> bool:
        return self.score > 0

    @property
    def risk_level(self) -> str:
        if self.score == 0:
            return "clean"
        if self.score <= 2:
            return "low"
        if self.score <= 5:
            return "medium"
        return "high"


def scan(text: str) -> ScanResult:
    """Scan a piece of text (e.g. user input to an LLM) for injection-style patterns."""
    result = ScanResult(text=text)

    for pattern, label, weight in COMPILED_PATTERNS:
        match = pattern.search(text)
        if match:
            result.matches.append((label, weight, match.group(0)))
            result.score += weight

    return result
