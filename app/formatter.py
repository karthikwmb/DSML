"""
formatter.py
Formats extracted and reasoned data into:
- A text summary
- A structured table (list of dicts for Streamlit)
- A JSON-ready dict for file output
"""

from datetime import datetime


def build_summary(action_items: list[dict], risks: list[str], questions: list[str]) -> str:
    """Generate a plain-text summary of the processing results."""
    total = len(action_items)
    high = sum(1 for a in action_items if a["priority"] == "High")
    medium = sum(1 for a in action_items if a["priority"] == "Medium")
    low = sum(1 for a in action_items if a["priority"] == "Low")

    lines = [
        f"Transcript Processing Summary",
        f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        f"",
        f"Total Action Items: {total}",
        f"  - High Priority: {high}",
        f"  - Medium Priority: {medium}",
        f"  - Low Priority: {low}",
        f"Risks / Blockers: {len(risks)}",
        f"Open Questions: {len(questions)}",
    ]
    return "\n".join(lines)


def build_action_table(action_items: list[dict]) -> list[dict]:
    """
    Build a list of dicts suitable for displaying as a table in Streamlit.
    Each dict has: ID, Action, Owner, Priority, Due Date.
    """
    table = []
    for item in action_items:
        table.append({
            "ID": item["id"],
            "Action": item["action"],
            "Owner": item["owner"],
            "Priority": item["priority"],
            "Due Date": item["due_date"],
        })
    return table


def build_json_output(
    action_items: list[dict],
    risks: list[str],
    questions: list[str],
    summary: str,
) -> dict:
    """Build a complete JSON-serializable dict of all results."""
    return {
        "summary": summary,
        "action_items": action_items,
        "risks": risks,
        "open_questions": questions,
        "generated_at": datetime.now().isoformat(),
    }
