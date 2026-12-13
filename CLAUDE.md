# CLAUDE.md: project context for AI coding tools

## Project overview
Take-home assignment for a made-up D2C coffee brand, "Daily Brew".
- **Part B (mandatory):** make the "Brew Buddy" assistant cheaper using retrieval; measure honestly (Python).
- **Part A (chosen optional):** reusable product page + date-driven offer banner (React).
- **Part C is NOT part of this project. Do not build it.**

## Structure
```
frontend/             React + Vite (Part A). src/pages/ProductPage.jsx is the one reusable page
products/*.json       all product content (never hardcode it in components)
config/offer.json     offer banner content, dates, enabled flag
ai-assistant/         Part B
  kb/                 kb-001..kb-020 (.txt, three lines: id / topic / text). kb-001..005 are from the assignment
  eval/               questions.txt (exactly 15), expected.md, checks.json
  baseline.py         whole KB every question (assignment starter code, bugs fixed; method unchanged)
  main.py             improved: retrieval of 2-3 entries
  retrieval.py        BM25 + synonyms/Hinglish + safety rules (medical -> kb-003, order status -> kb-004)
  llm.py              only file that calls an API; provider/model/key/pricing from environment variables
  run_eval.py, grade.py, compare.py, tests/
ai-logs/              REAL exported AI session logs only
```

## Technologies
React 18 + Vite 5 + plain JS/CSS. Python 3.10+ with the standard library; `requests` only for real API calls.
No databases, no extra frameworks. Keep code simple enough for a junior developer to explain.

## Conventions
- Meaningful names, short functions, comments where logic is not obvious.
- Product text/prices only in `products/*.json`; offer only in `config/offer.json`.
- API key, provider, model and prices only through environment variables (`ai-assistant/.env`, git-ignored).
- Do not change the baseline's method: it must send the whole knowledge base every time.

## How to run (PowerShell)
```powershell
cd frontend; npm install; npm run dev; npm test; npm run build
cd ..\ai-assistant
python -m unittest discover -s tests -v
python run_eval.py --mock        # offline code check only
python run_eval.py               # real run (needs .env)
python grade.py; python compare.py
```

## Important restrictions
- NEVER invent measurements (tokens, cost, latency, quality). Real numbers come only from real API runs.
- Mock mode is for code checks only. Mock output goes to `*.mock.json` / `*.mock.md` and is never presented as real.
- NEVER invent AI mistakes or session logs in AI_NOTES.md or ai-logs/.
- Never commit `.env` or any key.
- The assistant must answer only from the supplied KB, never give medical advice, never guess order status.
- Changing a KB entry or the questions changes the evaluation: re-run tests (`tests/test_part_b.py` checks retrieval on all 15 questions).

## Testing instructions
- Part A: `cd frontend; npm test; npm run build`; check 375px in a browser, no console errors.
- Part B: `cd ai-assistant; python -m unittest discover -s tests -v` (34 tests, no API key needed).
