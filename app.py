import os
import sys
import streamlit as st

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from researchh_analystagno import run_pipeline

st.set_page_config(
    page_title="CodeForge | Agno Autonomous Architect",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
    @import url('https://googleapis.com');

    .stApp {
        background: radial-gradient(circle at 15% 10%, rgba(56, 189, 248, 0.08), transparent 35%),
                    radial-gradient(circle at 85% 20%, rgba(139, 92, 246, 0.08), transparent 35%),
                    #090d16;
        color: #e2e8f0;
        font-family: 'Inter', sans-serif;
    }

    header[data-testid="stHeader"] {
        background: rgba(9, 13, 22, 0.75);
        backdrop-filter: blur(8px);
    }

    .block-container {
        max-width: 1180px;
        padding-top: 3.5rem;
        padding-bottom: 3rem;
    }

    .hero-box {
        background: linear-gradient(135deg, rgba(30, 41, 59, 0.65), rgba(15, 23, 42, 0.85));
        border: 1px solid rgba(148, 163, 184, 0.15);
        border-radius: 16px;
        padding: 1.75rem 2rem;
        margin-bottom: 1.5rem;
        box-shadow: 0 20px 40px -15px rgba(0, 0, 0, 0.5);
    }
    .hero-badge {
        display: inline-block;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.75rem;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        color: #38bdf8;
        background: rgba(56, 189, 248, 0.12);
        border: 1px solid rgba(56, 189, 248, 0.3);
        padding: 0.25rem 0.7rem;
        border-radius: 999px;
        margin-bottom: 0.75rem;
    }
    .hero-title {
        font-size: 2rem;
        font-weight: 700;
        letter-spacing: -0.02em;
        color: #f8fafc;
        margin: 0 0 0.35rem 0;
    }
    .hero-sub {
        color: #94a3b8;
        font-size: 0.98rem;
        margin: 0;
    }

    .metric-grid {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 1rem;
        margin: 1rem 0 1.25rem 0;
    }
    .metric-card {
        background: rgba(15, 23, 42, 0.85);
        border: 1px solid rgba(148, 163, 184, 0.16);
        border-radius: 12px;
        padding: 1rem 1.25rem;
    }
    .metric-label {
        font-size: 0.75rem;
        text-transform: uppercase;
        letter-spacing: 0.06em;
        color: #64748b;
        margin-bottom: 0.3rem;
        font-weight: 600;
    }
    .metric-value {
        font-family: 'JetBrains Mono', monospace;
        font-size: 1.25rem;
        font-weight: 600;
        color: #f1f5f9;
    }
    .val-pass { color: #34d399; }
    .val-fail { color: #f87171; }

    .banner-pass {
        background: linear-gradient(90deg, rgba(16, 185, 129, 0.15), rgba(16, 185, 129, 0.05));
        border-left: 4px solid #10b981;
        border-top: 1px solid rgba(16, 185, 129, 0.25);
        border-right: 1px solid rgba(16, 185, 129, 0.25);
        border-bottom: 1px solid rgba(16, 185, 129, 0.25);
        color: #a7f3d0;
        padding: 0.9rem 1.2rem;
        border-radius: 10px;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.88rem;
        margin-bottom: 1.25rem;
    }
    .banner-fail {
        background: linear-gradient(90deg, rgba(239, 68, 68, 0.15), rgba(239, 68, 68, 0.05));
        border-left: 4px solid #ef4444;
        border-top: 1px solid rgba(239, 68, 68, 0.25);
        border-right: 1px solid rgba(239, 68, 68, 0.25);
        border-bottom: 1px solid rgba(239, 68, 68, 0.25);
        color: #fecaca;
        padding: 0.9rem 1.2rem;
        border-radius: 10px;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.88rem;
        margin-bottom: 1.25rem;
    }

    .stTextArea textarea {
        background-color: #0f172a !important;
        color: #f8fafc !important;
        border: 1px solid rgba(148, 163, 184, 0.22) !important;
        border-radius: 12px !important;
        font-family: 'JetBrains Mono', monospace !important;
        font-size: 0.9rem !important;
        padding: 1rem !important;
    }
    .stTextArea textarea:focus {
        border-color: #38bdf8 !important;
        box-shadow: 0 0 0 2px rgba(56, 189, 248, 0.2) !important;
    }

    div.stButton > button[kind="primary"] {
        background: linear-gradient(135deg, #2563eb, #7c3aed) !important;
        color: #ffffff !important;
        border: none !important;
        border-radius: 10px !important;
        font-weight: 600 !important;
        padding: 0.65rem 1.5rem !important;
        box-shadow: 0 8px 20px -6px rgba(124, 58, 237, 0.55) !important;
    }

    div.stButton > button[kind="secondary"] {
        background: rgba(30, 41, 59, 0.65) !important;
        color: #cbd5e1 !important;
        border: 1px solid rgba(148, 163, 184, 0.2) !important;
        border-radius: 999px !important;
        font-size: 0.82rem !important;
        padding: 0.35rem 0.9rem !important;
    }

    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: rgba(15, 23, 42, 0.65);
        padding: 6px;
        border-radius: 12px;
        border: 1px solid rgba(148, 163, 184, 0.12);
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 8px;
        color: #94a3b8;
        font-weight: 500;
        padding: 8px 16px;
    }
    .stTabs [aria-selected="true"] {
        background-color: rgba(56, 189, 248, 0.15) !important;
        color: #38bdf8 !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="hero-box">
        <div class="hero-badge">Agno Autonomous Engine</div>
        <h1 class="hero-title">Self-Healing Code Architect</h1>
        <p class="hero-sub">Synthesizes optimal Python 3 implementations, executes automated unit tests, and self-repairs failures from tracebacks.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

p1, p2, p3, p4 = st.columns([1.4, 1.5, 1.5, 1.2])
with p1:
    if st.button("Preset: Histogram Area", use_container_width=True):
        st.session_state["problem_input"] = (
            "Given an array of integers heights representing the histogram's bar height "
            "where the width of each bar is 1, return the area of the largest rectangle in the histogram."
        )
with p2:
    if st.button("Preset: 3D Trapping Rain", use_container_width=True):
        st.session_state["problem_input"] = (
            "Given an m x n integer matrix heightMap representing the height of each unit cell in a 2D elevation map, "
            "return the total volume of water it can trap after raining."
        )
with p3:
    if st.button("Preset: Multi-Hop RAG", use_container_width=True):
        st.session_state["problem_input"] = (
            "Implement a Python 3 Self-Correcting Multi-Hop RAG & Citation Verifier system without external API keys "
            "(mock the LLM and document store so tests run offline).\n"
            "1. Implement Reciprocal Rank Fusion (RRF) combining dense and keyword rankings.\n"
            "2. Retrieve top chunks concurrently using asyncio.\n"
            "3. Verify that all cited [doc_id:chunk_id] tags exist in retrieved chunks.\n"
            "4. Rewrite query and retry up to 2 times on verification failure, else abstain.\n"
            "5. Include assert tests verifying RRF math, valid citation passing, retry recovery, and abstention."
        )
with p4:
    if st.button("Clear Input", use_container_width=True):
        st.session_state["problem_input"] = ""

problem_text = st.text_area(
    "Problem Specification",
    value=st.session_state.get("problem_input", ""),
    height=175,
    placeholder="Paste any algorithmic challenge, data structure specification, or AI system prompt...",
    label_visibility="collapsed",
)

ctrl_col1, ctrl_col2, _ = st.columns([1.5, 1.5, 4])
with ctrl_col1:
    max_retries = st.selectbox(
        "Max Self-Heal Retries",
        options=[0, 1, 2, 3],
        index=2,
        format_func=lambda x: f"Self-Heal Retries: {x}",
        label_visibility="collapsed",
    )
with ctrl_col2:
    solve_clicked = st.button("Run Architect", type="primary", use_container_width=True)

if solve_clicked:
    if not problem_text.strip():
        st.warning("Enter a problem specification above before running.")
    else:
        with st.spinner("Synthesizing solution and running automated verification..."):
            result = run_pipeline(problem_text.strip(), max_retries=max_retries)

        st.session_state["last_result"] = result
        st.session_state["last_retries"] = max_retries

if "last_result" in st.session_state:
    res = st.session_state["last_result"]
    retries_used = st.session_state.get("last_retries", 2)
    passed = res["passed"]

    status_text = "VERIFIED PASS" if passed else "VERIFICATION FAILED"
    status_class = "val-pass" if passed else "val-fail"
    heal_count = max(0, res["attempts"] - 1)

    st.markdown(
        f"""
        <div class="metric-grid">
            <div class="metric-card">
                <div class="metric-label">Pipeline Status</div>
                <div class="metric-value {status_class}">{status_text}</div>
            </div>
            <div class="metric-card">
                <div class="metric-label">Total Attempts</div>
                <div class="metric-value">{res['attempts']} / {retries_used + 1}</div>
            </div>
            <div class="metric-card">
                <div class="metric-label">Self-Heal Repairs</div>
                <div class="metric-value">{heal_count}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    banner_cls = "banner-pass" if passed else "banner-fail"
    st.markdown(f'<div class="{banner_cls}">{res["report"]}</div>', unsafe_allow_html=True)

    tab_sol, tab_tests, tab_analysis, tab_trace = st.tabs(["Optimal Solution", "Automated Unit Tests", "Architecture & Complexity", "Execution Trace"])

    with tab_sol:
        st.code(res["solution_code"], language="python")
        bundle = f"{res['solution_code']}\n\n\n# --- Automated Unit Tests ---\n{res['test_code']}\n"
        st.download_button(
            label="Export Verified Python Module (.py)",
            data=bundle,
            file_name="verified_solution.py",
            mime="text/x-python",
        )

    with tab_tests:
        st.code(res["test_code"], language="python")

    with tab_analysis:
        st.markdown(res["raw_output"])

    with tab_trace:
        for entry in res["logs"]:
            tag = "PASS" if entry["passed"] else "FAIL"
            with st.expander(f"Attempt #{entry['attempt']} | {tag}", expanded=not entry["passed"]):
                st.code(entry["report"], language="text")
