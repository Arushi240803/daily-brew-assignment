# AI_NOTES

> **DRAFT. Check before submitting.** Every entry below really happened in this project's AI session (the chat
> used to build it). Keep the 3 you understand best, rewrite them in your own words, and only keep what you can
> explain in the interview. Section 2 is left blank on purpose.

## 1. Places where the AI got something wrong or sub-optimal

### 1. Infinite render loop in the dev-only `?now=` date hook (Part A)
- **What happened:** the AI wrote `useNow(fixedNow)` with `useEffect(..., [fixedNow])`. `App` created a new `Date`
  object on every render, so the effect re-ran forever and React logged "Maximum update depth exceeded".
- **How it was caught:** all 16 server-side render tests passed (server rendering does not run effects). Only a real
  headless-browser run showed the console errors.
- **Fix:** compare the timestamp number (`fixedNow.getTime()`) instead of the Date object. Browser run: no errors.
- **Lesson:** passing tests were not enough; the code also had to run in a browser.

### 2. `npm test` could not find the tests (Part A)
- **What happened:** the AI wrote `node --test tests/` (a folder). On Node 22 it tried to load the folder as a module.
- **How it was caught:** running `npm test` gave `Cannot find module .../tests`.
- **Fix:** use a glob: `node --test "tests/*.test.js"`.

### 3. A test that checked the wrong thing (Part A)
- **What happened:** a test looked for `10% off` in the page HTML, but React's server renderer writes
  `10<!-- -->% off`, so the test failed even though the page was fine.
- **How it was caught:** the test failed; printing the real HTML showed why. The bug was in the test.
- **Fix:** the label is built as one string, and the test helper strips `<!-- -->` before matching.

### 4. (Extra, Part B) Knowledge base entry written in a way retrieval could not match
- **What happened:** the AI first wrote one long product entry (kb-009: cold brew prices, beans and instant coffee
  together, with no word "price" in the text). For the question "What is the price of the Hazelnut Cold Brew, and is
  shipping free?" the retrieval check showed kb-009 was NOT in the top 3; BM25 favoured shorter shipping and caffeine entries.
- **How it was caught:** I ran retrieval over all 15 questions against the expected entries in `eval/checks.json`
  before writing tests. 14 matched, 1 did not.
- **Fix:** split it into two short, focused entries (kb-009 cold brew prices, kb-020 beans and instant coffee) and
  used the word "prices" in the text. All 15 questions then retrieved the right entries.
- **Honest caveat:** this change was made after seeing my own test questions, so it is a small amount of tuning on the
  test set (also stated in the README limitations).

### 5. (Extra, Part B) Test too strict about ordering
- **What happened:** a test compared the list of entries found in the prompt (file order) with the retrieved ids
  (score order), so it failed although the right entries were sent.
- **How it was caught:** the test failure message showed the same three ids in a different order.
- **Fix:** compare sorted lists.

## 2. A decision I made against the AI's suggestion
**TODO (you must write this): not filled in because I cannot verify one from the session.**
Write a real decision of yours: something the AI suggested that you chose NOT to do, and why.
If none has happened yet, make one deliberately while you review the project. Ideas where you can genuinely
decide for yourself (choose only what you truly think):
- The AI suggested BM25 keyword retrieval instead of embeddings, and a safety rule forcing kb-003 for medical words.
  If you disagree with either (or want a different cheap model/provider), change it and record why.
- The AI suggested a shorter-answer prompt (max 4 sentences). If you decide to keep the original prompt to keep the comparison cleaner, write that down.

## 3. Things the AI could not verify (be upfront about these)
- No real LLM measurements exist yet (no API key). All token/cost/latency/quality numbers are pending.
- The provider code in `llm.py` was tested against sample response formats, not live APIs.
