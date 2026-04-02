"""
main.py
Streamlit UI for Transcript to Action Tracker.
- Upload a .txt transcript file
- Optionally enter a focus instruction
- Click "Process Transcript" to extract and display results
- Results are saved to output/ folder
"""

import streamlit as st
import pandas as pd

from extractor import extract_all
from reasoner import reason_action_items
from formatter import build_summary, build_action_table, build_json_output
from file_writer import save_json, save_summary


# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(page_title="Transcript to Action Tracker", layout="wide")
st.title("Transcript to Action Tracker")
st.markdown("Upload a meeting transcript and extract action items, risks, and open questions.")

# ── Sidebar / Inputs ─────────────────────────────────────────────────────────
uploaded_file = st.file_uploader("Upload a .txt transcript file", type=["txt"])
focus = st.text_input("Focus instruction (optional)", placeholder="e.g. security, deployment, hiring")
process_btn = st.button("Process Transcript")

# ── Processing ───────────────────────────────────────────────────────────────
if process_btn:
    if uploaded_file is None:
        st.warning("Please upload a transcript file first.")
    else:
        # Read the uploaded file
        transcript_text = uploaded_file.read().decode("utf-8")

        # Step 1: Extract candidates
        extracted = extract_all(transcript_text)

        # Step 2: Apply reasoning
        action_items = reason_action_items(extracted["action_candidates"], focus)

        # Step 3: Format outputs
        summary = build_summary(action_items, extracted["risks"], extracted["questions"])
        table_data = build_action_table(action_items)
        json_data = build_json_output(action_items, extracted["risks"], extracted["questions"], summary)

        # Step 4: Save to files
        json_path = save_json(json_data)
        txt_path = save_summary(summary)

        # ── Display Results ──────────────────────────────────────────────
        st.success("Transcript processed successfully!")

        # Summary
        st.subheader("Summary")
        st.text(summary)

        # Action items table
        st.subheader("Action Items")
        if table_data:
            df = pd.DataFrame(table_data)
            st.dataframe(df, use_container_width=True)
        else:
            st.info("No action items found.")

        # Risks / Blockers
        st.subheader("Risks / Blockers")
        if extracted["risks"]:
            for r in extracted["risks"]:
                st.markdown(f"- {r}")
        else:
            st.info("No risks or blockers found.")

        # Open Questions
        st.subheader("Open Questions")
        if extracted["questions"]:
            for q in extracted["questions"]:
                st.markdown(f"- {q}")
        else:
            st.info("No open questions found.")

        # File paths
        st.divider()
        st.caption(f"Results saved to: `{json_path}` and `{txt_path}`")
