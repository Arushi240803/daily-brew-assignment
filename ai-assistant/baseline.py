# baseline.py: the naive version. Sends the WHOLE knowledge base every time.
# This is the assignment's starter code. Only bugs were fixed (files are now closed properly,
# paths work from any folder, KB text is inserted without str.format so { } in text cannot crash it,
# and results also record the provider/model). The METHOD is unchanged: whole KB, every question.
import glob
import json
import time
from pathlib import Path

from llm import call_llm, is_mock, model_name, pause_between_questions, provider, read_questions, save_results

KB_DIR = Path(__file__).resolve().parent / "kb"


def load_kb():
    text = ""
    for path in sorted(glob.glob(str(KB_DIR / "*.txt"))):
        with open(path, encoding="utf-8") as f:
            text += f.read() + "\n"
    return text


SYSTEM_PROMPT = """You are Brew Buddy, the friendly assistant for Daily Brew
coffee.
Answer ONLY using the knowledge base below. If the answer is not in it, say you
are not sure and offer to connect the customer to the support team.
Never give medical advice.
KNOWLEDGE BASE:
{kb}
"""


def build_prompt(kb_text):
    # .replace instead of .format: safe even if the knowledge base contains { or }
    return SYSTEM_PROMPT.replace("{kb}", kb_text)


def answer(question):
    kb = load_kb()
    start = time.time()
    text, tok_in, tok_out = call_llm(build_prompt(kb), question)
    return {"question": question, "answer": text,
            "input_tokens": tok_in, "output_tokens": tok_out,
            "latency_s": round(time.time() - start, 2),
            "provider": provider(), "model": model_name(), "mock": is_mock()}


def run_all(questions):
    results = []
    for q in questions:
        results.append(answer(q))
        pause_between_questions()
    return results


if __name__ == "__main__":
    results = run_all(read_questions())
    path = save_results("results_baseline", results)
    print("done:", len(results), "questions ->", path.name, "(MOCK, not real)" if is_mock() else "")
