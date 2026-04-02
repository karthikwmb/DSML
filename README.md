# Transcript to Action Tracker

A simple, local Python application with a Streamlit UI that processes meeting transcripts and extracts structured action items, risks, and open questions.

## Features

- Upload a `.txt` meeting transcript
- Automatically extract action items with owner, priority, and due date
- Identify risks and blockers
- Surface open questions
- Optional "focus instruction" to highlight items matching a topic
- Results saved to `output/actions.json` and `output/summary.txt`

## Project Structure

```
transcript-action-agent/
├── app/
│   ├── main.py          # Streamlit UI
│   ├── extractor.py     # Extracts action items, risks, questions
│   ├── reasoner.py      # Assigns priority, owner, due dates
│   ├── formatter.py     # Formats summary, table, JSON output
│   └── file_writer.py   # Saves results to files
├── data/
│   └── sample_transcript.txt   # Sample meeting transcript
├── output/              # Generated output files
├── requirements.txt
└── README.md
```

## Setup

1. **Clone the repository:**
   ```bash
   git clone <repo-url>
   cd transcript-action-agent
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## How to Run

```bash
streamlit run app/main.py
```

This will open the app in your browser. Upload the sample transcript from `data/sample_transcript.txt` (or any `.txt` file) and click **Process Transcript**.

## How It Works

1. **Extractor** scans each sentence for keywords like "will", "need to", "follow up" to find action items, and looks for risk/question indicators.
2. **Reasoner** assigns priority (High/Medium/Low) based on urgency keywords, identifies the owner by matching names in the sentence, and extracts due dates.
3. **Formatter** builds a summary, a table for display, and a JSON structure.
4. **File Writer** saves results to `output/actions.json` and `output/summary.txt`.

## Technical Details

- **Language:** Python
- **UI:** Streamlit
- **No database** — flat file output only
- **No external APIs** — all processing is local and rule-based
