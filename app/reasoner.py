"""
reasoner.py
Applies simple reasoning rules to extracted data:
- Assigns priority (High / Medium / Low)
- Identifies owner from sentence
- Classifies each action item
"""

import re

# Priority keyword mappings
HIGH_PRIORITY_KEYWORDS = ["urgent", "blocker", "risk", "critical", "immediately", "asap"]
MEDIUM_PRIORITY_KEYWORDS = ["review", "prepare", "update", "schedule", "plan", "discuss"]

# Common names to look for when assigning owners
DEFAULT_NAMES = ["Vivek", "John", "Sarah", "Alice", "Bob", "Mike", "Lisa", "Tom", "Emma", "David"]


def assign_priority(sentence: str) -> str:
    """Determine priority based on keywords in the sentence."""
    lower = sentence.lower()
    if any(kw in lower for kw in HIGH_PRIORITY_KEYWORDS):
        return "High"
    if any(kw in lower for kw in MEDIUM_PRIORITY_KEYWORDS):
        return "Medium"
    return "Low"


def find_owner(sentence: str, known_names: list[str] | None = None) -> str:
    """
    Try to find a person's name in the sentence.
    Returns the name if found, otherwise 'Unassigned'.
    """
    names = known_names if known_names else DEFAULT_NAMES
    for name in names:
        # Match whole word only (case-insensitive)
        if re.search(rf'\b{re.escape(name)}\b', sentence, re.IGNORECASE):
            return name
    return "Unassigned"


def extract_due_date(sentence: str) -> str:
    """
    Try to find a due date mention in the sentence.
    Looks for patterns like 'by Friday', 'by March 10', 'before next week', etc.
    """
    # Pattern: "by <day/date>"
    match = re.search(
        r'by\s+(monday|tuesday|wednesday|thursday|friday|saturday|sunday'
        r'|tomorrow|end of (?:day|week|month)'
        r'|next week'
        r'|(?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\s+\d{1,2})',
        sentence, re.IGNORECASE
    )
    if match:
        return match.group(1).strip()

    # Pattern: "before <something>"
    match = re.search(r'before\s+([\w\s]+?)(?:\.|,|$)', sentence, re.IGNORECASE)
    if match:
        return match.group(1).strip()

    return "No date specified"


def reason_action_items(action_candidates: list[str], focus: str = "") -> list[dict]:
    """
    Apply reasoning rules to each action candidate.
    Returns a list of structured action item dicts.
    """
    action_items = []
    for i, sentence in enumerate(action_candidates, start=1):
        item = {
            "id": i,
            "action": sentence,
            "owner": find_owner(sentence),
            "priority": assign_priority(sentence),
            "due_date": extract_due_date(sentence),
        }
        # If a focus instruction is given, boost priority for matching items
        if focus and focus.lower() in sentence.lower():
            item["priority"] = "High"
            item["focus_match"] = True
        else:
            item["focus_match"] = False

        action_items.append(item)
    return action_items
