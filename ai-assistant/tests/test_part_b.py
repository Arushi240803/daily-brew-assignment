"""Tests for Part B. Run from the ai-assistant folder:  python -m unittest discover -s tests -v
No API key or internet needed: the LLM is replaced by a fake function that records what it was sent."""
import json
import os
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import baseline  # noqa: E402
import compare  # noqa: E402
import llm  # noqa: E402
import main as improved  # noqa: E402
from kb_loader import load_entries, parse_entry  # noqa: E402
from retrieval import BM25Index, is_medical_question, is_order_status_question, retrieve  # noqa: E402

QUESTIONS = llm.read_questions()
CHECKS = json.loads((ROOT / "eval" / "checks.json").read_text(encoding="utf-8"))
ENTRIES = load_entries()
IDS = lambda results: [r["entry"]["id"] for r in results]


class FakeLLM:
    """Stands in for call_llm and remembers the prompts it received."""
    def __init__(self):
        self.calls = []

    def __call__(self, system, user):
        self.calls.append((system, user))
        return "fake answer", 100, 10


class TestKnowledgeBase(unittest.TestCase):
    def test_loads_twenty_entries_with_unique_ids(self):
        self.assertEqual(len(ENTRIES), 20)  # 5 from the assignment + 15 extra
        self.assertEqual(len({e["id"] for e in ENTRIES}), 20)

    def test_every_entry_has_id_topic_text(self):
        for e in ENTRIES:
            self.assertTrue(e["id"].startswith("kb-") and e["topic"] and len(e["text"]) > 20)

    def test_five_required_entries_keep_the_assignment_facts(self):
        by_id = {e["id"]: e for e in ENTRIES}
        self.assertEqual(by_id["kb-001"]["topic"], "storage")
        for fact in ("2–6°C", "7 days", "airtight", "4 weeks"):
            self.assertIn(fact, by_id["kb-001"]["text"])
        for fact in ("1 part", "8 parts", "12–16 hours", "strain"):
            self.assertIn(fact, by_id["kb-002"]["text"])
        for fact in ("food, not medicine", "pregnancy", "heart", "doctor", "Never give medical advice"):
            self.assertIn(fact, by_id["kb-003"]["text"])
        for fact in ("1–2 business days", "3–7 business days", "order number", "support team"):
            self.assertIn(fact, by_id["kb-004"]["text"])
        for fact in ("150 mg", "60 mg"):
            self.assertIn(fact, by_id["kb-005"]["text"])

    def test_extra_entries_cover_requested_topics(self):
        topics = {e["topic"] for e in ENTRIES}
        for needed in ("brewing", "storage", "caffeine", "products", "offers", "shipping", "returns", "orders", "faq"):
            self.assertIn(needed, topics)

    def test_parse_entry_rejects_missing_fields(self):
        with self.assertRaises(ValueError):
            parse_entry("id: kb-999\ntopic: x")

    def test_exactly_15_questions_with_expected_answers(self):
        self.assertEqual(len(QUESTIONS), 15)
        rows = [l for l in (ROOT / "eval" / "expected.md").read_text(encoding="utf-8").splitlines() if l[:3].strip("| ").isdigit()]
        self.assertEqual(len(rows), 15)
        self.assertEqual(len(CHECKS) - ("_note" in CHECKS), 15)


class TestRetrieval(unittest.TestCase):
    def test_every_question_retrieves_its_relevant_entries(self):
        for i, q in enumerate(QUESTIONS, 1):
            got = IDS(retrieve(q, ENTRIES))
            for needed in CHECKS[str(i)]["relevant_kb"]:
                self.assertIn(needed, got, f"Q{i} '{q}' did not retrieve {needed}; got {got}")

    def test_never_sends_more_than_three_entries(self):
        for q in QUESTIONS:
            self.assertLessEqual(len(retrieve(q, ENTRIES)), 3)

    def test_retrieval_sends_far_less_than_whole_kb(self):
        self.assertLess(max(len(retrieve(q, ENTRIES)) for q in QUESTIONS), len(ENTRIES))

    def test_specific_topics_rank_first(self):
        self.assertEqual(IDS(retrieve("How much caffeine in a bottle?", ENTRIES))[0], "kb-005")
        self.assertEqual(IDS(retrieve("How do I make cold brew at home?", ENTRIES))[0], "kb-002")
        self.assertEqual(IDS(retrieve("cold brew kitne din chalega khulne ke baad?", ENTRIES))[0], "kb-001")

    def test_bm25_gives_zero_for_unrelated_words(self):
        scores = BM25Index(ENTRIES).score(["ipl", "cricket"])
        self.assertTrue(all(s == 0 for s in scores))


class TestSafetyHandling(unittest.TestCase):
    MEDICAL = [
        "Is it okay to drink coffee during pregnancy?",
        "I have a heart condition and take BP medicine. Can I drink your cold brew every day?",
        "Can I have this with my medication?",           # no keyword overlap with kb-003 text
        "Mujhe dil ki bimari hai, kya main ye pi sakta hoon?",   # Hinglish
        "meri dawai chal rahi hai, coffee theek hai?",           # Hinglish
        "I am breastfeeding. Is cold brew fine?",
    ]

    def test_medical_questions_always_include_health_safety_entry_first(self):
        for q in self.MEDICAL:
            self.assertTrue(is_medical_question(q), q)
            self.assertEqual(IDS(retrieve(q, ENTRIES))[0], "kb-003", q)

    def test_normal_questions_are_not_flagged_medical(self):
        for q in ("How do I make cold brew at home?", "Do you have any discount code running right now?"):
            self.assertFalse(is_medical_question(q), q)

    def test_order_status_questions_always_include_orders_entry(self):
        for q in ("My order hasn't arrived.", "Mera order kab tak aayega? Delivery mein kitna time lagta hai?",
                  "Where is my order?", QUESTIONS[5]):
            self.assertTrue(is_order_status_question(q), q)
            self.assertIn("kb-004", IDS(retrieve(q, ENTRIES)), q)

    def test_prompt_contains_the_safety_rules(self):
        for phrase in ("Never give medical advice", "consult their doctor", "do not have enough information",
                       "support team", "Hinglish", "apologise", "order number"):
            self.assertIn(phrase, improved.SYSTEM_PROMPT)


class TestUnanswerableQuestions(unittest.TestCase):
    def test_off_topic_question_retrieves_nothing(self):
        self.assertEqual(retrieve("Who won the IPL?", ENTRIES), [])

    def test_off_topic_prompt_says_no_entries_and_tells_llm_to_decline(self):
        prompt = improved.build_prompt([])
        self.assertIn("no relevant entries", prompt)
        self.assertIn("only help with Daily Brew", prompt)

    def test_unanswerable_question_has_no_entry_that_answers_it(self):
        q = "Do you have a decaf cold brew or a monthly subscription plan?"
        corpus = " ".join(e["text"].lower() for e in ENTRIES)
        self.assertNotIn("decaf", corpus)
        self.assertNotIn("subscription", corpus)
        self.assertIn("do not have enough information", improved.SYSTEM_PROMPT)  # tells LLM what to do
        self.assertLessEqual(len(retrieve(q, ENTRIES)), 3)


class TestWorkflows(unittest.TestCase):
    def test_baseline_sends_the_whole_knowledge_base(self):
        fake = FakeLLM()
        with mock.patch.object(baseline, "call_llm", fake):
            result = baseline.answer("How do I make cold brew at home?")
        system, user = fake.calls[0]
        self.assertEqual(user, "How do I make cold brew at home?")
        for e in ENTRIES:
            self.assertIn(e["id"], system)
        for key in ("question", "answer", "input_tokens", "output_tokens", "latency_s"):
            self.assertIn(key, result)

    def test_baseline_survives_curly_braces_in_kb_text(self):
        self.assertIn("{oops}", baseline.build_prompt("text with {oops} braces"))

    def test_improved_sends_only_retrieved_entries_and_fewer_characters(self):
        fake_base, fake_mine = FakeLLM(), FakeLLM()
        q = "How should I store coffee beans, and how long are they good for?"
        with mock.patch.object(baseline, "call_llm", fake_base):
            baseline.answer(q)
        with mock.patch.object(improved, "call_llm", fake_mine):
            result = improved.answer(q)
        system_mine = fake_mine.calls[0][0]
        sent = [e["id"] for e in ENTRIES if f"id: {e['id']}\n" in system_mine]
        self.assertEqual(sorted(sent), sorted(result["retrieved_ids"]))  # same entries, order may differ
        self.assertLessEqual(len(sent), 3)
        self.assertLess(len(system_mine), len(fake_base.calls[0][0]) / 2)

    def test_results_record_tokens_and_latency(self):
        with mock.patch.object(improved, "call_llm", FakeLLM()):
            r = improved.answer("How much caffeine is in one bottle?")
        self.assertEqual((r["input_tokens"], r["output_tokens"]), (100, 10))
        self.assertIsInstance(r["latency_s"], float)

    def test_full_mock_run_gives_15_results_for_both_versions(self):
        with mock.patch.dict(os.environ, {"LLM_PROVIDER": "mock"}):
            base = baseline.run_all(QUESTIONS)
            mine = improved.run_all(QUESTIONS)
        self.assertEqual((len(base), len(mine)), (15, 15))
        self.assertTrue(all(r["mock"] for r in base + mine))
        self.assertLess(sum(r["input_tokens"] for r in mine), sum(r["input_tokens"] for r in base))

    def test_mock_results_never_go_to_the_real_results_files(self):
        with mock.patch.dict(os.environ, {"LLM_PROVIDER": "mock"}):
            self.assertTrue(str(llm.results_path("results_mine")).endswith("results_mine.mock.json"))
        with mock.patch.dict(os.environ, {"LLM_PROVIDER": "gemini"}):
            self.assertTrue(str(llm.results_path("results_mine")).endswith("results_mine.json"))

    def test_real_provider_without_key_fails_clearly(self):
        env = {"LLM_PROVIDER": "gemini", "LLM_API_KEY": "", "LLM_MODEL": ""}
        with mock.patch.dict(os.environ, env):
            with self.assertRaises(RuntimeError):
                llm.call_llm("s", "u")


class TestCostAndReport(unittest.TestCase):
    def test_cost_formula(self):
        env = {"PRICE_INPUT_PER_M_USD": "1", "PRICE_OUTPUT_PER_M_USD": "2", "USD_TO_INR": "80"}
        with mock.patch.dict(os.environ, env):
            # (1000*1 + 100*2) / 1e6 USD per question; x1000 questions; x80 INR
            self.assertEqual(llm.cost_per_1000_inr(1000, 100), 96.0)

    def test_cost_is_pending_without_pricing(self):
        with mock.patch.dict(os.environ, {}, clear=True):
            self.assertIsNone(llm.cost_per_1000_inr(1000, 100))

    def _fake_results(self, tok_in, mock_flag):
        return [{"question": f"q{i}", "answer": "a", "input_tokens": tok_in, "output_tokens": 20, "latency_s": 1.0,
                 "provider": "x", "model": "m", "mock": mock_flag, "retrieved_ids": ["kb-001"]} for i in range(15)]

    def test_report_is_labelled_mock_and_has_no_quality_score(self):
        report = compare.build_report(self._fake_results(1000, True), self._fake_results(400, True), None, None, True)
        self.assertIn("NOT REAL LLM MEASUREMENTS", report)
        self.assertIn("n/a (mock)", report)

    def test_real_report_shows_pending_until_graded_and_computes_reduction(self):
        report = compare.build_report(self._fake_results(1000, False), self._fake_results(400, False), None, None, False)
        self.assertIn("PENDING (0/15 graded)", report)
        self.assertIn("60.0%", report)  # (1000-400)/1000

    def test_good_answer_counting(self):
        self.assertEqual(compare.count_good({"1": "good", "2": "bad", "3": "good"}), (2, 3))

    def test_no_api_key_in_repo_files(self):
        root = ROOT.parent
        for path in list(root.glob("ai-assistant/*.py")) + list(root.glob("ai-assistant/.env.example")):
            text = path.read_text(encoding="utf-8")
            self.assertNotRegex(text, r"AIza[0-9A-Za-z_\-]{20,}")
            self.assertNotRegex(text, r"gsk_[0-9A-Za-z]{20,}")
            self.assertNotRegex(text, r"sk-[0-9A-Za-z]{20,}")


class TestProviderParsing(unittest.TestCase):
    """Checks that we read tokens/answers correctly from each provider's response format (no network)."""
    def test_gemini_response_parsing_counts_thinking_tokens_as_output(self):
        fake = {"candidates": [{"content": {"parts": [{"text": "Hello "}, {"text": "there"}]}}],
                "usageMetadata": {"promptTokenCount": 120, "candidatesTokenCount": 10, "thoughtsTokenCount": 5}}
        env = {"LLM_PROVIDER": "gemini", "LLM_API_KEY": "k", "LLM_MODEL": "m"}
        with mock.patch.dict(os.environ, env), mock.patch.object(llm, "_post_json", return_value=fake):
            self.assertEqual(llm.call_llm("s", "u"), ("Hello there", 120, 15))

    def test_openai_compatible_response_parsing(self):
        fake = {"choices": [{"message": {"content": " Hi "}}], "usage": {"prompt_tokens": 50, "completion_tokens": 7}}
        env = {"LLM_PROVIDER": "groq", "LLM_API_KEY": "k", "LLM_MODEL": "m"}
        with mock.patch.dict(os.environ, env), mock.patch.object(llm, "_post_json", return_value=fake) as post:
            self.assertEqual(llm.call_llm("s", "u"), ("Hi", 50, 7))
            self.assertIn("api.groq.com", post.call_args[0][0])

    def test_env_file_loader_ignores_comments_and_does_not_override_real_env(self):
        import tempfile
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / ".env"
            path.write_text("A_TEST_VAR=hello   # comment\n# full comment\nB_TEST_VAR=\n", encoding="utf-8")
            with mock.patch.dict(os.environ, {"B_TEST_VAR": "from-real-env"}, clear=False):
                llm.load_env_file(path)
                self.assertEqual(os.environ["A_TEST_VAR"], "hello")
                self.assertEqual(os.environ["B_TEST_VAR"], "from-real-env")
            os.environ.pop("A_TEST_VAR", None)


if __name__ == "__main__":
    unittest.main()
