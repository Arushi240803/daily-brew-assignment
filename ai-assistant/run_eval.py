"""Runs the baseline and the improved assistant on the SAME 15 questions in eval/questions.txt.

  python run_eval.py            real run (needs LLM_PROVIDER/LLM_MODEL/LLM_API_KEY in .env)
  python run_eval.py --mock     offline code check. Results go to *.mock.json and are NOT real measurements.
  python run_eval.py --ablation also runs retrieval + the original baseline prompt (isolates the effect of retrieval)
Afterwards: python grade.py   (mark answers good/bad)   then   python compare.py
"""
import argparse
import os

parser = argparse.ArgumentParser()
parser.add_argument("--mock", action="store_true", help="use the offline mock LLM (no API, no real numbers)")
parser.add_argument("--ablation", action="store_true", help="also run retrieval with the ORIGINAL prompt")
parser.add_argument("--only", choices=["baseline", "mine"], help="run just one version")
args = parser.parse_args()
if args.mock:
    os.environ["LLM_PROVIDER"] = "mock"

import baseline  # noqa: E402  (imported after the environment is set)
import main as improved  # noqa: E402
from llm import is_mock, model_name, provider, read_questions, save_results  # noqa: E402

questions = read_questions()
assert len(questions) == 15, f"expected exactly 15 questions, found {len(questions)}"
label = "MOCK MODE: numbers are NOT real measurements" if is_mock() else f"REAL run: {provider()} / {model_name()}"
print(label)

if args.only != "mine":
    print("Running baseline (whole knowledge base every time)...")
    print("  saved", save_results("results_baseline", baseline.run_all(questions)).name)
if args.only != "baseline":
    print("Running improved assistant (retrieval)...")
    print("  saved", save_results("results_mine", improved.run_all(questions)).name)
if args.ablation:
    print("Running ablation (retrieval + original prompt)...")
    print("  saved", save_results("results_ablation", improved.run_all(questions, style="original")).name)
print("Next: python grade.py   then   python compare.py" + ("  --mock" if is_mock() else ""))
