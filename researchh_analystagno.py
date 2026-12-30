import os
import re
import traceback
from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.groq import Groq

from pathlib import Path; BASE_DIR = Path(__file__).resolve().parent; load_dotenv(BASE_DIR / ".env", override=True); load_dotenv(BASE_DIR.parent / ".env", override=True)

groq_llm = Groq(
    id="openai/gpt-oss-120b",
    api_key=os.getenv("GROQ_API_KEY"),
    max_tokens=2800,
    temperature=0.2,
)

code_reviewer = Agent(
    name="Senior AI & Software Architect",
    model=groq_llm,
    instructions=[
        "You are an expert AI engineer, competitive programmer, and senior software architect.",
        "For any problem given, design the most optimal, clean, import-complete Python 3 solution.",
        "Keep explanations concise so plenty of tokens remain for the code and tests.",
        "Format your response using these exact sections:",
        "## Analysis\nInclude Problem Title, Optimal Approach, Time Complexity, Space Complexity, and Key Edge Cases.",
        "## Solution\nProvide a single ```python code block with the complete implementation (no inline comments).",
        "## Tests\nProvide a single ```python code block with at least 6 thorough assert statements that directly call the functions/classes from the Solution block without needing external test frameworks.",
    ],
    markdown=True,
)

def extract_code_blocks(markdown_text: str) -> tuple[str, str]:
    """Extracts Solution and Tests code blocks regardless of language tag formatting."""
    if not markdown_text:
        return "", ""

    solution_match = re.search(
        r"##\s*Solution.*?```(?:python|py)?\s*\n(.*?)```",
        markdown_text,
        re.DOTALL | re.IGNORECASE,
    )
    tests_match = re.search(
        r"##\s*Tests.*?```(?:python|py)?\s*\n(.*?)```",
        markdown_text,
        re.DOTALL | re.IGNORECASE,
    )

    if solution_match and tests_match:
        return solution_match.group(1).strip(), tests_match.group(1).strip()

    all_blocks = re.findall(
        r"```(?:python|py)?\s*\n(.*?)```",
        markdown_text,
        re.DOTALL | re.IGNORECASE,
    )
    if len(all_blocks) >= 2:
        return all_blocks[0].strip(), all_blocks[1].strip()
    elif len(all_blocks) == 1:
        return all_blocks[0].strip(), ""
    return "", ""

def verify_solution(solution_code: str, test_code: str, raw_output: str = "") -> tuple[bool, str]:
    """Executes the generated solution and assert tests in an isolated namespace."""
    if not solution_code:
        preview = raw_output[:400] if raw_output else "Empty response from LLM."
        return False, f"No solution code block found. Raw model output preview:\n{preview}"
    namespace = {}
    try:
        exec(solution_code, namespace)
        if test_code:
            exec(test_code, namespace)
        return True, "All Automated Tests Passed"
    except AssertionError as e:
        return False, f"AssertionError failed: {e}\n{traceback.format_exc()}"
    except Exception as e:
        return False, f"Runtime Error: {e}\n{traceback.format_exc()}"

def run_pipeline(problem: str, max_retries: int = 2) -> dict:
    """Runs the self-healing loop and returns structured results for Streamlit."""
    prompt = f"Solve this problem optimally:\n\n{problem}"
    attempt_logs = []
    raw_output = ""
    solution_code = ""
    test_code = ""
    report = ""

    for attempt in range(1, max_retries + 2):
        response = code_reviewer.run(prompt)
        raw_output = str(response.content or "")
        solution_code, test_code = extract_code_blocks(raw_output)
        passed, report = verify_solution(solution_code, test_code, raw_output)

        attempt_logs.append(
            {
                "attempt": attempt,
                "passed": passed,
                "report": report,
            }
        )

        if passed:
            return {
                "passed": True,
                "attempts": attempt,
                "raw_output": raw_output,
                "solution_code": solution_code,
                "test_code": test_code,
                "report": report,
                "logs": attempt_logs,
            }

        if attempt <= max_retries:
            prompt = (
                f"Your previous solution failed automated verification.\n\n"
                f"Original Problem:\n{problem}\n\n"
                f"Previous Solution:\n```python\n{solution_code}\n```\n\n"
                f"Previous Tests:\n```python\n{test_code}\n```\n\n"
                f"Execution Error Traceback:\n{report}\n\n"
                f"Fix the bug and return the complete corrected response using the exact "
                f"## Analysis, ## Solution, and ## Tests sections."
            )

    return {
        "passed": False,
        "attempts": max_retries + 1,
        "raw_output": raw_output,
        "solution_code": solution_code,
        "test_code": test_code,
        "report": report,
        "logs": attempt_logs,
    }

if __name__ == "__main__":
    print("=== Agno AI Problem Solver & Test Runner ===")
    print("Paste your problem below. Type END on a new line and press Enter to solve:\n")

    lines = []
    while True:
        line = input()
        if line.strip().upper() == "END":
            break
        if not lines and line.strip() == "":
            break
        lines.append(line)

    user_problem = "\n".join(lines).strip() or (
        "Given an array of integers heights representing the histogram's bar height "
        "where the width of each bar is 1, return the area of the largest rectangle in the histogram."
    )

    res = run_pipeline(user_problem, max_retries=2)
    print(res["raw_output"])
    print("\n--- Running Automated Verification ---")
    print(f"Status: {'PASS' if res['passed'] else 'FAIL'} (Attempts: {res['attempts']})")
    print(res["report"])
