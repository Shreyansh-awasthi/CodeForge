# CodeForge | Agno Self-Healing Code Architect

An AI-powered Python coding agent built with **Agno and Groq** that generates code, executes tests, detects failures, and attempts automatic code repair using runtime feedback.

## 🚀 Live Demo

[**Try CodeForge →**](https://codeforge-pogv8jyusf4fnmhqrjrxaz.streamlit.app/)

## Features

- **Code Generation:** Generates Python implementations from natural-language problem descriptions.
- **Test Generation:** Creates assertion-based test cases alongside generated code.
- **Self-Healing:** Uses runtime errors and tracebacks to identify and repair code failures.
- **Retry Handling:** Supports configurable code-repair attempts.
- **Rate-Limit Handling:** Handles Groq 429 responses with cooldown-based retries.
- **Complexity Analysis:** Provides time and space complexity insights.
- **Code Export:** Download generated Python implementations.

## Architecture

```mermaid id="ymd4i6"
flowchart TD
    A[Problem Input] --> B[Agno Agent]
    B --> C[Groq LLM]
    C --> D[Code + Test Generation]
    D --> E[Code Execution]
    E --> F{Tests Passed?}
    F -->|Yes| G[Final Code]
    F -->|No| H[Capture Traceback]
    H --> I[AI Code Repair]
    I --> E
```

## Tech Stack

- Python
- Agno
- Groq
- Streamlit
- Python Assertions
- Python Tracebacks

## Setup

**1. Clone the repository**

```bash
git clone https://github.com/Shreyansh-awasthi/agno-self-healing-architect.git
cd agno-self-healing-architect
```

**2. Install dependencies**

```bash
pip install -r requirements.txt
```

**3. Configure `.env`**

```env
GROQ_API_KEY=your_groq_api_key
```

**4. Run**

```bash
streamlit run app.py
```

## Author

**Shreyansh Awasthi**

[GitHub](https://github.com/Shreyansh-awasthi)

---

*Generate. Execute. Repair.*
