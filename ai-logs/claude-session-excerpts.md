# Claude Development Session Excerpts

**Tool:** Claude  
**Project:** Daily Brew Take-Home Assignment  
**Purpose:** Record of actual user instructions and development requirements shared with Claude.

**Record type:** User-provided conversation excerpts, not a complete exported Claude transcript.

---

## Session 1 — Initial Assignment and Implementation Requirements

The conversation began with instructions to read the company's assignment PDF completely, understand Parts A, B and C, and implement Part B and the optional Part A without implementing Part C.

The requirements included:

- React and Vite frontend.
- Python-based Brew Buddy AI assistant.
- JSON-driven product information.
- Knowledge-base retrieval to reduce LLM token usage.
- Baseline and optimized AI implementations.
- Evaluation using 15 questions.
- Actual token, latency and cost measurements.
- Genuine AI development logs.
- Testing and documentation.

## Session 2 — Phase 2 and Phase 3 Instructions

I instructed Claude to proceed with project setup and Part A implementation.

The instructions included:

- Create the project structure.
- Build a reusable React product page.
- Store product-specific content in JSON files.
- Create an offer configuration file.
- Display the offer only within its configured date range.
- Make the website responsive, including at 375px mobile width.
- Test the product switching, offer logic and production build.

I also clarified that I did not have an LLM API key and asked Claude not to begin Phase 4 until the API provider and configuration were decided.

## Session 3 — Complete Part B Implementation Instructions

I subsequently instructed Claude to complete the remaining Part B independently, without unnecessarily modifying the completed Part A.

The requested implementation included:

1. Creating the required knowledge-base entries and additional coffee-related information.
2. Creating exactly 15 evaluation questions and their expected answers.
3. Implementing the original full-knowledge-base baseline.
4. Implementing retrieval-based optimization using the top 2–3 relevant entries.
5. Supporting environment-based API configuration.
6. Keeping real API measurements separate from mock-mode results.
7. Adding tests for retrieval, medical safety, unknown questions and both workflows.
8. Updating README.md, AI_NOTES.md, CLAUDE.md and ai-logs documentation.
9. Running tests and the Part A production build.
10. Checking for accidentally included secrets.

## Important Development Constraints

- Do not fabricate API measurements, costs, latency or accuracy.
- Do not fabricate AI mistakes or session transcripts.
- Do not expose API keys.
- Preserve the completed Part A implementation.
- Keep the code understandable for a junior developer.
- Verify functionality instead of assuming generated code works.

---

**Note:** This file records the user-provided excerpts of the Claude conversation. It does not claim to contain every Claude response, tool call or complete session transcript.
