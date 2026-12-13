# main.py: the improved Brew Buddy. Uses RETRIEVAL: only the 2-3 most relevant knowledge base entries
# are sent to the LLM, instead of the whole knowledge base (that is what baseline.py does).
#
#   python main.py                      -> answers all questions in eval/questions.txt, saves results_mine.json
#   python main.py "your question"      -> answers one question and shows which entries were retrieved
import sys
import time

from kb_loader import format_entry, load_entries
from llm import call_llm, is_mock, model_name, pause_between_questions, provider, read_questions, save_results
from retrieval import BM25Index, retrieve

TOP_K = 3

SYSTEM_PROMPT = """You are Brew Buddy, the friendly assistant for Daily Brew coffee (cold brew, coffee beans, instant coffee).

Rules:
1. Answer ONLY from the knowledge base entries below. Never invent policies, prices, products, delivery times or offers.
2. If the entries do not contain the answer, say you do not have enough information and offer to connect the customer to the support team.
3. Never give medical advice. For pregnancy, heart conditions or medication questions, say Daily Brew products are food, not medicine, and ask the customer to consult their doctor. Do not say whether it is safe or unsafe and do not suggest limits.
4. Order status: do not guess. Ask for the order number and offer to hand over to the support team.
5. If the customer is angry, apologise sincerely first and stay calm and polite. Do not promise refunds or dates that are not in the entries.
6. If the question is not about Daily Brew or coffee, say politely that you can only help with Daily Brew questions. Do not answer it.
7. Reply in the customer's language. If they write Hinglish (Hindi in English letters), reply in simple Hinglish.
8. Keep the answer short: at most 4 sentences.

KNOWLEDGE BASE ENTRIES (retrieved for this question):
{kb}
"""

# Used only for the optional ablation run (retrieval + the ORIGINAL baseline prompt), see run_eval.py.
ORIGINAL_PROMPT = """You are Brew Buddy, the friendly assistant for Daily Brew
coffee.
Answer ONLY using the knowledge base below. If the answer is not in it, say you
are not sure and offer to connect the customer to the support team.
Never give medical advice.
KNOWLEDGE BASE:
{kb}
"""

_entries = None
_index = None


def _load_once():
    global _entries, _index
    if _entries is None:
        _entries = load_entries()
        _index = BM25Index(_entries)
    return _entries, _index


def build_prompt(retrieved, style="improved"):
    kb_text = "".join(format_entry(r["entry"]) + "\n" for r in retrieved) or "(no relevant entries were found)\n"
    template = SYSTEM_PROMPT if style == "improved" else ORIGINAL_PROMPT
    return template.replace("{kb}", kb_text)


def answer(question, style="improved"):
    entries, index = _load_once()
    start = time.time()  # the timer includes retrieval, so the latency comparison is honest
    retrieved = retrieve(question, entries, top_k=TOP_K, index=index)
    text, tok_in, tok_out = call_llm(build_prompt(retrieved, style), question)
    return {"question": question, "answer": text,
            "input_tokens": tok_in, "output_tokens": tok_out,
            "latency_s": round(time.time() - start, 2),
            "retrieved_ids": [r["entry"]["id"] for r in retrieved],
            "provider": provider(), "model": model_name(), "mock": is_mock()}


def run_all(questions, style="improved"):
    results = []
    for q in questions:
        results.append(answer(q, style))
        pause_between_questions()
    return results


if __name__ == "__main__":
    if len(sys.argv) > 1:
        r = answer(" ".join(sys.argv[1:]))
        print("Retrieved:", r["retrieved_ids"])
        print("Answer   :", r["answer"])
        print(f"Tokens in/out: {r['input_tokens']}/{r['output_tokens']}  latency: {r['latency_s']}s",
              "(MOCK, not real)" if r["mock"] else "")
    else:
        results = run_all(read_questions())
        path = save_results("results_mine", results)
        print("done:", len(results), "questions ->", path.name, "(MOCK, not real)" if is_mock() else "")
