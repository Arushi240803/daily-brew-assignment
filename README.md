# Daily Brew: take-home assignment (Part B + Part A)

Fictional D2C coffee brand. This repo contains:
- **Part B (mandatory):** make the "Brew Buddy" AI assistant cheaper using **retrieval**, and measure it honestly.
- **Part A (my optional choice):** a reusable product page template + a date-driven offer banner (React).
- Part C is not built.

> ## Honest status
> - **Built and tested without an API key:** knowledge base, 15 evaluation questions, baseline, retrieval assistant,
>   evaluation/comparison scripts, 34 Part B tests, 16 Part A tests, Part A production build.
> - **PENDING (needs a real API key):** every real measurement: tokens, cost, latency and good-answer scores.
>   The results table below is **empty on purpose**. No number in it has been made up.

## Results (fill in after the real run)

| Version | Avg input tokens | Avg output tokens | Est. cost per 1,000 questions (INR) | Avg latency (s) | Good answers (out of 15) |
|---|---|---|---|---|---|
| Baseline | PENDING | PENDING | PENDING | PENDING | PENDING |
| Mine (retrieval) | PENDING | PENDING | PENDING | PENDING | PENDING |

After the real run, `python compare.py` writes `ai-assistant/comparison_report.md` with these numbers, the
reduction percentages and the pricing used. Paste that table here.

**Cost formula**
```
cost per question (USD)        = (avg_input_tokens x input_price_per_1M + avg_output_tokens x output_price_per_1M) / 1,000,000
cost per 1,000 questions (INR) = cost per question (USD) x 1000 x USD_TO_INR
```
Prices are not hardcoded: you copy them from your provider's pricing page into `.env`
(`PRICE_INPUT_PER_M_USD`, `PRICE_OUTPUT_PER_M_USD`, `USD_TO_INR`). The report prints the values it used.
Token counts are the numbers the provider returns in its API response, not my estimates.

## Project structure
```
daily-brew-assignment/
├── frontend/              Part A: React + Vite product page
├── products/              Part A: one JSON file per product
├── config/offer.json      Part A: offer banner config (dates, code, on/off)
├── ai-assistant/          Part B
│   ├── kb/                20 knowledge base entries (kb-001..005 from the assignment, kb-006..020 mine)
│   ├── eval/              questions.txt (15), expected.md (what a good answer contains), checks.json (helper)
│   ├── baseline.py        whole KB in every prompt (the assignment's starter code, bugs fixed)
│   ├── main.py            improved assistant: retrieval, 2-3 entries per prompt
│   ├── retrieval.py       BM25 + synonyms/Hinglish + safety rules
│   ├── llm.py             the ONLY file that talks to an API (provider/model/key from environment variables)
│   ├── kb_loader.py       reads kb/*.txt
│   ├── run_eval.py        runs both versions on the same 15 questions
│   ├── grade.py           helps you grade answers good/bad by hand
│   ├── compare.py         builds the comparison report
│   ├── tests/             34 tests (no API needed)
│   ├── .env.example       settings template
│   └── results_*.json     created by real runs (mock runs create *.mock.json, which are git-ignored)
├── ai-logs/               your REAL AI session logs go here
├── CLAUDE.md  AI_NOTES.md  README.md  .gitignore
```

## Prerequisites
Node.js 18+ (Part A) and Python 3.10+ (Part B). Part B needs **no packages** for tests and mock mode;
`requests` is needed only for real API calls.

## Run Part A (PowerShell)
```powershell
cd frontend
npm install
npm run dev        # open http://localhost:5173
npm test           # 16 tests
npm run build      # production build
```
Click the two product tabs to switch products (both render from JSON). In dev mode,
`http://localhost:5173/?now=2027-01-05` pretends it is that date and the offer banner disappears.

## Run Part B (PowerShell)
```powershell
cd ai-assistant
py -m venv .venv
.\.venv\Scripts\Activate.ps1          # if blocked: Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
pip install -r requirements.txt

python -m unittest discover -s tests -v   # run the tests (no API key needed)
python run_eval.py --mock                 # offline check that everything runs (NOT real numbers)
python main.py "Is it okay to drink coffee during pregnancy?"   # ask one question (mock until you add a key)
```

### Configure the API key (when you have one)
1. Create a key with a low-cost provider (Google AI Studio for Gemini or Groq both have free tiers).
2. `Copy-Item .env.example .env`, then open `.env` (`notepad .env`).
3. Set `LLM_PROVIDER` (`gemini`, `groq` or `openai`), `LLM_MODEL` (a cheap model from that provider's model list),
   `LLM_API_KEY`, and the three pricing values from the provider's pricing page.
   On a free tier set `LLM_DELAY_S=5` to avoid rate-limit errors.
4. `.env` is git-ignored. Never commit it.

### Run the real evaluation
```powershell
python baseline.py                # baseline only -> results_baseline.json
python main.py                    # improved only -> results_mine.json
# or both at once on the same 15 questions:
python run_eval.py
python run_eval.py --ablation     # optional: also retrieval + the ORIGINAL prompt (see "Fairness" below)
python grade.py                   # you mark each answer good/bad against eval/expected.md
python compare.py                 # writes comparison_report.md
```
A real run makes about 30 short API calls (15 per version), so cost is a few rupees at most, usually zero on a free tier.

## How retrieval works (and why I chose it)
Why retrieval: the baseline pastes all 20 entries into every prompt, but a question usually needs 1-2 of them.
Retrieval attacks the biggest cost (input tokens), keeps answers grounded in the same knowledge base,
and is easy to explain. Steps in `retrieval.py`:
1. Lowercase the question, remove filler words, lightly stem words (`days` -> `day`).
2. Add a few helper words for synonyms and Hinglish (`kitne din` -> `days`, `dawai` -> `medication`).
3. Score every entry with **BM25** (a standard keyword-ranking formula; I wrote it in about 25 lines, no library).
4. **Safety rules so retrieval cannot drop important information:** a medical-looking question (pregnancy, heart,
   medicine, doctor, Hinglish words...) always includes `kb-003` first; an order-status question always includes `kb-004`.
5. Keep at most 3 entries. Entries with score 0 are never added as filler, so an off-topic question
   (e.g. "Who won the IPL?") gets no entries and the prompt tells the model to politely decline.

I also improved the prompt (Hinglish, angry customers, "do not guess order status", "max 4 sentences").

### Fairness note (important when reading the results)
The improved version changes **two** things: retrieval **and** a stricter, shorter-answer prompt. A lower
output-token count could come from the prompt, not retrieval. `python run_eval.py --ablation` also runs
"retrieval + the original baseline prompt" (`results_ablation.json`) so the two effects can be separated.
Latency has network noise; with 15 questions, treat small differences as noise.

## Dubai bonus
To add a second country without copy-pasting everything:
- **One shared knowledge base + small per-market overrides.** Brewing, storage, caffeine and health-safety are the same
  everywhere, so they stay as single entries. Entries that differ (shipping, returns, offers, support hours) get a
  `market` field (`all`, `in`, `ae`), and retrieval only searches entries for the customer's market.
- **A `markets/ae.json` config** holds currency (AED), prices, delivery times, free-shipping threshold and support hours.
  Prices should be stored as numbers + currency (Part A's product JSON already does this) instead of "₹" typed inside text.
- **English and Arabic:** keep the knowledge base in English and instruct the model to reply in the customer's language
  (the Hinglish rule already works this way). Have a native Arabic speaker review the replies, and re-run the 15-question
  evaluation with Arabic questions. Arabic costs more tokens, so measure cost again.
- The medical rule and the "do not invent" rule stay identical for every market.

## Safe release of Part A (bonus)
- **Preview:** publish as an unpublished theme/preview URL and review on a real phone first.
- **Test:** `npm test`, `npm run build`, check 375px/tablet/desktop, check the banner on the first day, last day and the day after.
- **Roll back:** keep the previous version live until the new one is verified; if something breaks, switch back
  (or `git revert` and redeploy). A bad offer can be switched off with `"enabled": false` in `config/offer.json`, no code release needed.

## Known limitations
- **No real measurements yet** (no API key). Quality scores are pending my hand grading of real answers.
- The 15 questions are few, and I wrote both the knowledge base and the questions. After the first retrieval check I
  split one long KB entry (`kb-009`) so the price question matched. This is a small tuning step on my own test set,
  so real-world retrieval quality may be lower than the 15-question result suggests.
- Keyword retrieval can miss paraphrases it has no synonym for (the model then says it lacks information; it does not invent).
  Embeddings would handle this better but add complexity.
- The extra KB entries (prices, policies, support email) are fictional content I wrote for this demo.
- Real-provider code (`llm.py`) is tested only against sample response formats, not live APIs. Model names and prices must be checked on the provider's site.
- Part A: product photos are generated studio images for this fictional brand, reviews are labelled sample text, "Add to cart" is a demo button, Google Fonts need internet.

## What I would do with another week
- Run the evaluation several times and on 50+ questions, with an LLM judge in addition to hand grading.
- Compare BM25 with embeddings; add a cache and skip the LLM for pure order-status questions (fixed hand-over message).
- Add model routing (small model for simple questions) and a real Dubai market config.
- Add a small support-team feedback loop: log unanswered questions and turn them into new KB entries.
- Part A: a cart, and a visual regression test at 375px.
