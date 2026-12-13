
"""Builds the comparison report (baseline vs improved) from saved results and manual grades.

Usage:
  python compare.py          uses results_baseline.json / results_mine.json
  python compare.py --mock   uses the *.mock.json files

Writes comparison_report.md (or comparison_report.mock.md) and prints it.
"""

import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
USE_MOCK = "--mock" in sys.argv

if USE_MOCK:
    os.environ["LLM_PROVIDER"] = "mock"

from llm import cost_per_1000_inr  # noqa: E402


def load_json(path):
    path = Path(path)
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else None


def summarize(results):
    n = len(results)

    if n == 0:
        return None

    avg = lambda key: sum(r[key] for r in results) / n

    return {
        "n": n,
        "avg_in": avg("input_tokens"),
        "avg_out": avg("output_tokens"),
        "avg_total": avg("input_tokens") + avg("output_tokens"),
        "avg_latency": avg("latency_s"),
    }


def count_good(grades, n=15):
    """Returns (good_count, graded_count)."""
    if not grades:
        return 0, 0

    graded = [v for v in grades.values() if v in ("good", "bad")]

    return sum(1 for v in graded if v == "good"), len(graded)


def pct_reduction(before, after):
    """Positive means reduction; negative means increase."""
    if not before:
        return None

    return round((before - after) / before * 100, 1)


def fmt(value, digits=1, suffix=""):
    return "PENDING" if value is None else f"{value:.{digits}f}{suffix}"


def quality_text(grades, mock):
    if mock:
        return "n/a (mock)"

    good, graded = count_good(grades)

    return f"{good}/15" if graded == 15 else f"PENDING ({graded}/15 graded)"


def build_report(base_results, mine_results, grades_base, grades_mine, mock):
    lines = []

    if mock:
        lines += [
            "> **MOCK DATA: NOT REAL LLM MEASUREMENTS.** Token counts are rough estimates.",
            "> Used only to check that the code runs. Do not quote these numbers.",
            "",
        ]

    if not base_results or not mine_results:
        lines += [
            "# Comparison report",
            "",
            "**PENDING:** Results files not found. Run `python run_eval.py` first.",
        ]
        return "\n".join(lines) + "\n"

    b = summarize(base_results)
    m = summarize(mine_results)

    run_info = base_results[0]

    cost_b = cost_per_1000_inr(b["avg_in"], b["avg_out"])
    cost_m = cost_per_1000_inr(m["avg_in"], m["avg_out"])

    # Calculate latency change accurately.
    latency_change = pct_reduction(
        b["avg_latency"], m["avg_latency"]
    )

    if latency_change is None:
        latency_text = "PENDING"
    elif latency_change > 0:
        latency_text = f"{latency_change:.1f}% lower"
    elif latency_change < 0:
        latency_text = f"{abs(latency_change):.1f}% higher"
    else:
        latency_text = "No change (0.0%)"

    lines += [
        "# Comparison report: Baseline vs Improved (retrieval)",
        "",
        f"Provider: `{run_info['provider']}`  |  Model: `{run_info['model']}`  |  Questions: {b['n']}",
        "",
        "| Version | Avg input tokens | Avg output tokens | Avg total tokens | Est. cost per 1,000 questions (INR) | Avg latency (s) | Good answers (out of 15) |",
        "|---|---|---|---|---|---|---|",
        f"| Baseline | {b['avg_in']:.0f} | {b['avg_out']:.0f} | {b['avg_total']:.0f} | {fmt(cost_b, 2)} | {b['avg_latency']:.2f} | {quality_text(grades_base, mock)} |",
        f"| Mine (retrieval) | {m['avg_in']:.0f} | {m['avg_out']:.0f} | {m['avg_total']:.0f} | {fmt(cost_m, 2)} | {m['avg_latency']:.2f} | {quality_text(grades_mine, mock)} |",
        "",
        "## Reductions (Mine vs Baseline)",
        "",
        f"- Input tokens: **{fmt(pct_reduction(b['avg_in'], m['avg_in']), 1, '%')}** fewer",
        f"- Total tokens: **{fmt(pct_reduction(b['avg_total'], m['avg_total']), 1, '%')}** fewer",
        f"- Estimated cost: **{fmt(pct_reduction(cost_b, cost_m) if cost_b is not None and cost_m is not None else None, 1, '%')}** lower",
        f"- Latency: **{latency_text}**",
        "",
    ]

    if not mock:
        good_b, graded_b = count_good(grades_base)
        good_m, graded_m = count_good(grades_mine)

        if graded_b == 15 and graded_m == 15:
            verdict = "no worse than" if good_m >= good_b else "WORSE than"

            lines += [
                "## Answer quality",
                "",
                f"Improved assistant: {good_m}/15 good, baseline: {good_b}/15 good. Improved is **{verdict}** the baseline.",
                "",
            ]
        else:
            lines += [
                "## Answer quality",
                "",
                "**PENDING:** Run `python grade.py` and mark all 15 answers for both versions.",
                "",
            ]

    lines += [
        "## How the cost is calculated",
        "",
        "```",
        "cost per question (USD) = (avg_input_tokens x input_price_per_1M + avg_output_tokens x output_price_per_1M) / 1,000,000",
        "cost per 1,000 questions (INR) = cost per question (USD) x 1000 x USD_TO_INR",
        "```",
        "",
    ]

    if cost_b is None:
        lines += [
            "**Pricing: PENDING.** Set PRICE_INPUT_PER_M_USD, PRICE_OUTPUT_PER_M_USD and USD_TO_INR in `.env`.",
            "",
        ]
    else:
        lines += [
            f"Pricing used (from your `.env`): input ${os.environ['PRICE_INPUT_PER_M_USD']}/1M tokens, "
            f"output ${os.environ['PRICE_OUTPUT_PER_M_USD']}/1M tokens, "
            f"1 USD = Rs {os.environ['USD_TO_INR']}. "
            "These are list-price estimates; a free tier may make the actual API bill Rs 0.",
            "",
        ]

    lines += [
        "## Retrieved entries per question (improved version)",
        "",
        "| # | Question | Retrieved |",
        "|---|---|---|",
        "|---|---|---|",
    ]

    for i, r in enumerate(mine_results, 1):
        question = r["question"][:60]
        retrieved = ", ".join(r.get("retrieved_ids", [])) or "none"

        lines.append(f"| {i} | {question} | {retrieved} |")

    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    suffix = ".mock.json" if USE_MOCK else ".json"

    base = load_json(HERE / f"results_baseline{suffix}")
    mine = load_json(HERE / f"results_mine{suffix}")

    gb = load_json(HERE / "eval" / "grades_baseline.json")
    gm = load_json(HERE / "eval" / "grades_mine.json")

    report = build_report(base, mine, gb, gm, USE_MOCK)

    out = HERE / (
        "comparison_report.mock.md" if USE_MOCK else "comparison_report.md"
    )

    out.write_text(report, encoding="utf-8")

    print(report)
    print("saved", out.name)
