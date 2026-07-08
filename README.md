# AI Email Assistant with Human-in-the-Loop

A Streamlit-based AI email drafting assistant powered by LangGraph and Groq, with a built-in human approval step before final send.

## Features

- Generate professional email `subject` and `body` from a natural language request.
- Automatically run an AI quality review (grammar, tone, clarity, confidence).
- Require explicit human approval before sending.
- Rewrite drafts quickly when you want another version.
- Clean Streamlit UI for drafting, review, and approval.

## Tech Stack

- Python 3.11+
- [Streamlit](https://streamlit.io/)
- [LangGraph](https://www.langchain.com/langgraph)
- [LangChain](https://www.langchain.com/)
- [Groq via langchain-groq](https://console.groq.com/)

## Project Structure

```text
.
├── app.py                 # Streamlit UI
├── graph.py               # LangGraph workflow definition
├── llm.py                 # LLM initialization and env loading
├── state.py               # Typed workflow state
├── agents/
│   ├── draft_agent.py     # Drafts subject/body
│   ├── review_agent.py    # Reviews email quality
│   ├── approval_agent.py  # Human approval interrupt
│   └── send_agent.py      # Final "send" action
├── requirements.txt
└── pyproject.toml
```

## Workflow

1. User describes email intent.
2. Draft agent generates subject and body.
3. Review agent evaluates quality.
4. Approval node interrupts for human decision.
5. Send agent runs after approval.

## Setup

### 1) Clone the repository

```bash
git clone <your-repo-url>
cd "AI Email Assistant with Human-in-the-Loop"
```

### 2) Create and activate virtual environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3) Install dependencies

```bash
pip install -r requirements.txt
```

### 4) Configure environment variables

Create `.env` in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
```

### 5) Run the app

```bash
streamlit run app.py
```

Then open the local Streamlit URL shown in the terminal.

## Notes

- Current `send_agent` prints the final email in the console instead of integrating with Gmail/SMTP.
- You can extend the send step with real email API integration.

## Future Improvements

- Integrate SMTP/Gmail sending with OAuth.
- Add editable draft before approval.
- Store conversation history and user templates.
- Add unit tests for agent node behavior.

## License

MIT (or your preferred license)
