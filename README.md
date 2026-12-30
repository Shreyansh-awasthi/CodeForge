# CodeForge | Agno Self-Healing Code Architect

An autonomous Python coding agent built with **Agno** and **Groq** that synthesizes optimal algorithms and AI system implementations, executes automated unit tests, and self-repairs code from Python tracebacks.

## Key Features
- **Optimal Code & Test Synthesis:** Generates import-complete Python 3 implementations alongside thorough `assert` test suites.
- **Self-Healing Execution Loop:** Automatically captures `AssertionError` and runtime tracebacks and feeds them back to the agent to patch bugs across configurable retry attempts.
- **Rate-Limit Aware:** Parses Groq `429` TPM cooldown windows and backs off automatically without burning self-heal attempts.
- **Interactive Developer UI:** Dark-mode Streamlit interface with execution traces, complexity analysis, preset challenges, and one-click `.py` export.

## Quickstart

1. **Clone the repository**
   ```bash
   git clone https://github.com<your-username>/agno-self-healing-architect.git
   cd agno-self-healing-architect
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment variables**
   Create a `.env` file in the project root:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   ```

4. **Run the Streamlit UI**
   ```bash
   python -m streamlit run app.py
   ```
