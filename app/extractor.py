"""
extractor.py
Reads transcript text and extracts:
- Action item candidates
- Risks / blockers
- Open questions
"""

import re


# Keywords that indicate an action item
ACTION_KEYWORDS = [
    "will", "need to", "action", "follow up", "prepare",
    "must", "should", "has to", "responsible for", "assigned to",
    "schedule", "set up", "complete", "finalize", "submit",
]

# Keywords that indicate a risk or blocker
RISK_KEYWORDS = ["risk", "blocker", "blocked", "issue", "concern", "delay", "threat"]

# Patterns that indicate an open question
QUESTION_INDICATORS = ["?", "pending", "unclear", "undecided", "open question", "tbd"]


def _split_sentences(text: str) -> list[str]:
    """Split transcript text into individual sentences."""
    # Split on period, exclamation, question mark, or newline
    sentences = re.split(r'(?<=[.!?])\s+|\n+', text)
    # Clean up and filter empty strings
    return [s.strip() for s in sentences if s.strip()]


def _contains_keyword(sentence: str, keywords: list[str]) -> bool:
    """Check if a sentence contains any of the given keywords (case-insensitive)."""
    lower = sentence.lower()
    return any(kw in lower for kw in keywords)


def extract_action_candidates(sentences: list[str]) -> list[str]:
    """Extract sentences that look like action items."""
    return [s for s in sentences if _contains_keyword(s, ACTION_KEYWORDS)]


def extract_risks(sentences: list[str]) -> list[str]:
    """Extract sentences that mention risks or blockers."""
    return [s for s in sentences if _contains_keyword(s, RISK_KEYWORDS)]


def extract_questions(sentences: list[str]) -> list[str]:
    """Extract sentences that are open questions or unclear items."""
    return [s for s in sentences if _contains_keyword(s, QUESTION_INDICATORS)]


def extract_all(transcript_text: str) -> dict:
    """
    Main extraction function.
    Returns a dict with action_candidates, risks, and questions.
    """
    sentences = _split_sentences(transcript_text)
    return {
        "sentences": sentences,
        "action_candidates": extract_action_candidates(sentences),
        "risks": extract_risks(sentences),
        "questions": extract_questions(sentences),
    }
