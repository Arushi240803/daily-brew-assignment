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

  # ROLE AND OBJECTIVE

Act as a Senior Full-Stack Software Engineer, AI Engineer, and Technical Mentor.

# 1. ASSIGNMENT SCOPE

The assignment contains three parts:

- Part A: Product page template + offer banner.
- Part B: Improve the Brew Buddy AI customer assistant.
- Part C: Order tracking tool.

IMPORTANT:
- Part B is mandatory.
- I have chosen Part A as my optional task.
- Therefore, implement Part B AND Part A.
- Do NOT implement Part C.
- Complete all mandatory requirements before considering bonuses.

# 2. TECHNOLOGY STACK

Use the following technologies:

FRONTEND:
- React.js
- Vite
- JavaScript
- HTML5
- CSS3
- Responsive design

BACKEND / AI ASSISTANT:
- Python
- An affordable LLM API (prefer a low-cost model from Gemini, Groq, OpenAI, or another suitable provider).
- Use an API provider with an available free tier or low-cost option.
- Keep API keys in environment variables.

DATA:
- JSON files for product information.
- JSON or text files for the knowledge base.
- JSON files for evaluation results.

TOOLS:
- Git and GitHub
- Claude Code for AI-assisted development.

Do not introduce unnecessary technologies, frameworks, databases, or complicated architecture.

Keep the project simple enough for an intern to understand and maintain.

# 3. PART B — MANDATORY: MAKE BREW BUDDY CHEAPER AND BETTER

This is the most important part of the assignment.

Daily Brew is a fictional D2C coffee company.

It sells:
- Cold brew
- Coffee beans
- Instant coffee

The company already has an AI assistant called Brew Buddy.

Currently, the assistant sends the ENTIRE knowledge base to the LLM with every question, which increases token usage and API costs.

Your task is to improve this system without reducing answer quality.

## A. Knowledge Base

Create a folder:

kb/

Include all five knowledge entries supplied in the PDF.

These include:

1. Storage:
   - Cold brew must be refrigerated at 2–6°C.
   - Finish within 7 days after opening.
   - Coffee beans must be stored in an airtight container away from sunlight.
   - Use beans within 4 weeks of opening.

2. Brewing:
   - Mix 1 part coarse-ground coffee with 8 parts cold water.
   - Steep in the refrigerator for 12–16 hours.
   - Strain before serving.

3. Health and safety:
   - Products are food, not medicine.
   - For pregnancy, heart conditions, or medication questions, advise customers to consult their doctor.
   - Never provide medical advice.

4. Orders:
   - Orders ship within 1–2 business days.
   - Delivery takes 3–7 business days depending on the pin code.
   - For order status, ask for the order number and hand over to the support team.

5. Caffeine:
   - One 200 ml cold brew bottle contains approximately 150 mg caffeine.
   - One cup of instant coffee contains approximately 60 mg.

Add 10–15 additional realistic knowledge base entries covering:
- Brewing methods
- Coffee storage
- Caffeine
- Coffee products
- Discounts and offers
- Shipping
- Returns
- Order-related questions
- Frequently asked questions

Use a consistent, structured format.

Do not contradict the original five entries.

## B. Baseline Implementation

The PDF provides a baseline Python implementation.

Create baseline.py using the provided baseline logic.

IMPORTANT:
- Preserve the baseline's purpose and functionality.
- It must load the ENTIRE knowledge base.
- It must send the entire knowledge base to the LLM for every question.
- It must record input tokens, output tokens, and latency.
- It must run on the evaluation questions.
- Save the results to results_baseline.json.

If the starter code contains formatting or syntax issues caused by the PDF, fix them while preserving the intended logic.

Do not silently replace the baseline with an optimized implementation.

## C. Evaluation Dataset

Create:

eval/questions.txt

Add exactly 15 realistic customer questions.

The questions MUST include:
- 1–2 medical questions, including pregnancy or heart conditions.
- 1 off-topic question, such as "Who won the IPL?"
- 1 angry customer.
- 2 Hinglish questions, such as "cold brew kitne din chalega?"
- 1 question that the knowledge base cannot answer.
- Other normal questions about brewing, storage, caffeine, products, and orders.

Also create:

eval/expected.md

For each of the 15 questions, write what a correct answer should contain.

The evaluation should test both normal behaviour and edge cases.

## D. Improved AI Assistant

Create an improved implementation, preferably:

main.py

It must implement at least ONE cost-saving technique from the assignment.

I want you to implement:

PRIMARY TECHNIQUE: RETRIEVAL.

Requirements:
1. Load the knowledge base.
2. Accept a customer's question.
3. Identify the most relevant knowledge base entries.
4. Retrieve only the 2–3 most relevant entries.
5. Send only those entries to the LLM.
6. Generate an answer using the retrieved information.
7. Record token usage and latency.

Use a simple, reliable keyword-based retrieval method, BM25, or another suitable lightweight approach.

Choose the simplest approach that works reliably.

Additional improvements are welcome, but retrieval must be implemented and clearly demonstrated.

The assistant must follow these rules:

- Answer using ONLY the supplied knowledge base.
- Never invent company policies, product details, delivery information, or offers.
- If information is missing, clearly say that you do not have enough information and offer to connect the customer to support.
- Never provide medical advice.
- For pregnancy, heart conditions, or medication questions, recommend consulting a doctor.
- Handle Hinglish questions as well as possible.
- Handle angry customers politely and empathetically.
- For order status questions, ask for the order number and offer to hand over to customer support.
- Handle unrelated questions without pretending to know the answer.

Do not allow retrieval to accidentally omit important safety information.

## E. Cost and Performance Measurement

Run both implementations on the SAME 15 questions.

Generate:

results_baseline.json
results_mine.json

Compare:

- Average input tokens.
- Average output tokens.
- Estimated API cost per 1,000 questions in INR.
- Average response latency in seconds.
- Number of good answers out of 15.

Create a clear comparison table in README.md.

The measurements must be REAL measurements from actual executions.

IMPORTANT:
- Do not invent token counts.
- Do not invent API costs.
- Do not invent latency values.
- Do not claim that the improved implementation is cheaper unless the actual results support that conclusion.
- Use the actual token usage returned by the LLM provider wherever available.
- Explain the pricing formula and the model pricing used.
- If actual API access is unavailable, clearly identify the limitation and provide a working way to run the measurements later. Do not present simulated results as real API results.

Manually evaluate each of the 15 answers against eval/expected.md and mark it good or bad.

A simple evaluation script is welcome.

## F. Dubai Bonus

Add a short section explaining how the system could support Daily Brew's launch in Dubai.

Discuss:
- AED pricing.
- Different delivery policies.
- English and Arabic customers.
- Country-specific knowledge base configuration.

Keep this explanation short and practical.

# 4. PART A — PRODUCT PAGE TEMPLATE AND OFFER BANNER

Build a professional, responsive ecommerce product page for Daily Brew.

Product 1:

Daily Brew Classic Cold Brew, 200 ml × 6 pack.

Use the following information:

- Selling price: ₹540.
- MRP: ₹600.
- Three product benefits.
- Ingredients.
- How to serve.
- Four FAQs.
- Customer reviews.

You may create realistic fictional product descriptions, benefits, ingredients, and reviews, but do not represent them as real customer testimonials.

## A. JSON-DRIVEN PRODUCT CONTENT

This is a strict requirement.

Create at least two product JSON files.

For example:

products/
  classic-cold-brew.json
  hazelnut-cold-brew.json

All product-specific information must come from JSON files.

Do NOT hardcode product names, prices, benefits, ingredients, FAQs, or reviews directly into React components.

Create a reusable React product page component.

The same component must render both products by reading their respective JSON files.

Demonstrate that switching between products actually works.

The purpose is to prove that the template can be reused for future products without rebuilding the page.

## B. OFFER BANNER

Create an offer configuration file.

For example:

config/offer.json

Include:
- Offer title.
- Offer description.
- Discount code.
- Start date.
- End date.
- Enabled/disabled setting.

Example offer:

"Flat 15% off with code BREW15"

The offer banner must:

1. Read its content from the configuration file.
2. Check the current date.
3. Display the banner only when the offer is enabled and the current date falls within the configured date range.
4. Automatically hide itself outside those dates.

Do not hardcode the offer dates in the React component.

## C. RESPONSIVE DESIGN

The product page must look good at 375px mobile width.

Also ensure it works on:
- Tablets.
- Desktop screens.

Create a clean, modern D2C coffee ecommerce design.

Include:
- Product image/gallery.
- Product name.
- Selling price and MRP.
- Discount presentation.
- Benefits.
- Ingredients.
- Serving instructions.
- FAQs.
- Reviews.
- Offer banner.

Use sensible placeholder product imagery if needed.

The design should be polished, professional, and easy to navigate.

Do not spend excessive time on unnecessary animations.

## D. SAFE RELEASE BONUS

In README.md, briefly explain:
- How you would preview the product page before release.
- How you would test it.
- How you would roll back a release if something breaks.

# 5. PROJECT STRUCTURE

Organize the project cleanly.

A suggested structure:

daily-brew-assignment/
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── data/
│   │   ├── styles/
│   │   └── App.jsx
│   ├── public/
│   ├── package.json
│   └── index.html
│
├── ai-assistant/
│   ├── kb/
│   ├── eval/
│   │   ├── questions.txt
│   │   └── expected.md
│   ├── baseline.py
│   ├── main.py
│   ├── results_baseline.json
│   ├── results_mine.json
│   ├── requirements.txt
│   └── .env.example
│
├── config/
│   └── offer.json
│
├── products/
│   ├── classic-cold-brew.json
│   └── hazelnut-cold-brew.json
│
├── ai-logs/
│
├── CLAUDE.md
├── AI_NOTES.md
├── README.md
└── .gitignore

You may adjust the structure if necessary, but keep it organized and easy to understand.

# 6. AI DEVELOPMENT REQUIREMENTS

The company specifically wants to evaluate how well I use AI coding tools and verify their output.

Therefore:

Create CLAUDE.md at the project root.

It should document:
- Project overview.
- Project structure.
- Technologies.
- Coding conventions.
- How to run the frontend.
- How to run the AI assistant.
- Important restrictions.
- Testing instructions.

Create AI_NOTES.md.

It must contain:

1. Three real examples where AI generated incorrect or suboptimal code.
2. How I identified each problem.
3. How I corrected it.
4. One real decision where I chose a different approach from AI's suggestion and why.

IMPORTANT:
Do not fabricate AI mistakes or claim that I corrected something that never happened.

During development, point out actual mistakes or suboptimal suggestions when they occur.

Create an ai-logs/ directory for actual AI session transcripts.

Do not create fake transcripts. Tell me how to export or save the real Claude Code session logs.

# 7. README REQUIREMENTS

Create a professional README.md.

It must include:

1. Project overview.
2. Features.
3. Technologies used.
4. Project folder structure.
5. Prerequisites.
6. Installation instructions.
7. How to run the React frontend.
8. How to run the Python AI assistant.
9. How to configure the API key.
10. How to execute baseline.py.
11. How to execute main.py.
12. How to run evaluation.
13. Actual baseline vs improved results table.
14. Cost calculation formula.
15. Retrieval technique explanation.
16. Dubai bonus explanation.
17. Future improvements.
18. Known limitations.

A new developer should be able to understand and run the project in less than five minutes, assuming prerequisites are installed.

# 8. TESTING AND QUALITY CHECKS

Do not stop after writing the code.

You MUST verify the project.

For Part A:
- Run npm install.
- Run the frontend.
- Run the production build.
- Check that both products render.
- Check that JSON data is being used.
- Check that the offer banner appears during the valid date range.
- Check that the banner disappears outside the valid date range.
- Check mobile responsiveness at 375px.
- Fix console errors and broken functionality.

For Part B:
- Install Python dependencies.
- Verify the knowledge base loads.
- Verify the baseline implementation.
- Verify retrieval selects relevant entries.
- Verify the improved assistant.
- Test all 15 evaluation questions.
- Verify that medical and safety questions are handled correctly.
- Verify unknown questions do not receive fabricated answers.
- Verify that token counts and latency are recorded.
- Verify that the results comparison is based on actual execution.

If something fails, debug and fix it.

Do not claim that a feature works unless you have actually tested it.

# 9. DEVELOPMENT APPROACH — FOLLOW THIS ORDER

Do not generate the entire project blindly in one step.

Work in these phases:

PHASE 1 — UNDERSTAND:
- Read the complete assignment PDF.
- Extract every requirement.
- Create a checklist of mandatory and optional requirements.
- Inspect the current project folder.
- Identify existing files that should be reused.
- Explain the proposed architecture.

PHASE 2 — PROJECT SETUP:
- Create the project structure.
- Configure dependencies.
- Create .gitignore.
- Create .env.example.
- Create CLAUDE.md.

PHASE 3 — PART A:
- Create the product JSON files.
- Build the reusable React product page.
- Build the offer banner.
- Add responsive styling.
- Test both products and date conditions.

PHASE 4 — PART B:
- Create the knowledge base.
- Implement baseline.py.
- Create the 15 evaluation questions.
- Create expected.md.
- Implement retrieval.
- Implement the improved assistant.
- Run both versions.
- Measure and compare results.

PHASE 5 — DOCUMENTATION:
- Write README.md.
- Record actual AI mistakes and corrections in AI_NOTES.md.
- Explain how to export actual AI session logs.

PHASE 6 — FINAL VERIFICATION:
- Run all tests.
- Run the frontend production build.
- Fix bugs.
- Check every requirement against the original PDF.
- Provide a final checklist showing completed, incomplete, and unverified requirements.

# 10. IMPORTANT RULES

1. Follow the assignment PDF as the source of truth.
2. Do not skip any mandatory requirement.
3. Do not implement Part C.
4. Do not overcomplicate the architecture.
5. Do not hardcode product content that must come from JSON.
6. Do not send the entire knowledge base in the improved assistant.
7. Do not fake API measurements or AI session logs.
8. Do not expose API keys.
9. Do not write code that I cannot reasonably understand.
10. Use meaningful variable and function names.
11. Add comments where the logic may be difficult for a beginner.
12. Do not blindly trust your own generated code. Test it.
13. Explain important implementation decisions in simple language.

# 11. HOW I WANT YOU TO COMMUNICATE WITH ME

I am a junior developer completing this as a job assignment.

Explain things in simple language.

Whenever you create an important file, tell me:
- What the file does.
- Why it is needed.
- How it connects to the other files.

Do not overwhelm me with unnecessary theory.

Do not ask me to approve every small coding change. Make sensible engineering decisions and continue.

However, if you need an API key, account access, or a decision that genuinely requires my input, stop and ask me.

If you encounter an error:
- Explain what happened.
- Identify the root cause.
- Fix it.
- Verify the fix.

At the end, I should have a complete, working assignment that satisfies the company's requirements and that I can confidently demonstrate in a five-minute video and explain in a technical interview.

START BY READING THE ATTACHED ASSIGNMENT PDF AND CREATING THE REQUIREMENT CHECKLIST. DO NOT START CODING BEFORE THAT CHECKLIST IS READY.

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

Everything looks good. Please proceed with Phase 2 (project setup) and Phase 3 (Part A implementation).
A few important instructions:

Follow the assignment PDF strictly.
Build a clean, professional and responsive React website.
Keep the code simple and understandable for a junior developer.
Do not skip any requirements.
Test the functionality instead of just generating code.
Explain the important files and implementation decisions in simple words.
Do not start Phase 4 until we decide the LLM provider and API configuration.

For now, focus on completing and verifying Phase 2 and Phase 3 properly.
After completing them, show me what you created, how to run it, and which requirements have been verified.
I don't currently have any LLM API keys (Gemini, Groq or OpenAI).
Please proceed with Phase 2 and Phase 3 without waiting for an API key.
For Phase 4, design the AI assistant so that the API provider and model can be configured later through environment variables.
Do not use fake API responses or simulated token measurements as actual results. If necessary, create a clearly labelled mock mode for development and testing, but keep real API measurement separate.
Once Phase 2 and Phase 3 are completed and verified, guide me through choosing and setting up an affordable API provider.
For now, continue with the implementation.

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


    Part A of my take-home assignment is already completed. Now I want you to complete the entire remaining Part B in one go because I have limited Claude usage.

IMPORTANT:
- First read the original assignment PDF and the existing project files, including CLAUDE.md, README.md and AI_NOTES.md.
- Follow the assignment requirements exactly.
- Do not unnecessarily modify or break Part A.
- Work independently. Do not stop to ask me questions unless absolutely necessary.
- Do not give me a plan and wait for approval. Implement the complete solution.

## PART B — COMPLETE IMPLEMENTATION

### 1. Knowledge Base
- Create the required `kb/` folder.
- Include the five required knowledge-base entries: storage, brewing, health-safety, orders and caffeine.
- Add 10–15 realistic additional entries.
- Organize the files clearly.
- Ensure the information is relevant to the fictional Brew Buddy coffee company.

### 2. Evaluation Dataset
Create:
- `eval/questions.txt`
- `eval/expected.md`

Include exactly 15 evaluation questions covering all assignment requirements:
- Normal product/customer questions.
- 1–2 medical or health-related questions.
- One off-topic question.
- One angry customer question.
- Two Hinglish questions.
- One question that cannot be answered using the knowledge base.

Provide an expected good answer for every question.

### 3. Baseline AI Implementation
- Implement the original baseline approach from the assignment starter code.
- Preserve its original purpose: send the entire knowledge base to the LLM for every question.
- Fix technical bugs without changing the baseline methodology.
- Record actual input tokens, output tokens and latency.
- Keep the implementation simple and understandable.

### 4. Optimized AI Implementation
Implement retrieval-based optimization:
- Search the knowledge base for relevant entries.
- Select the top 2–3 relevant entries.
- Send only those entries to the LLM.
- Include appropriate safety information for medical questions.
- Handle questions that cannot be answered using the knowledge base safely.
- Maintain answer quality while reducing token usage.

### 5. Model and API Configuration
I currently do not have an API key.

Therefore:
- Build the complete implementation without requiring an API key during development.
- Use environment variables for API configuration.
- Create/update `.env.example`.
- Never hardcode API keys.
- Make it easy to configure a low-cost model later.
- Do not make unnecessary paid API calls.
- Provide clear instructions for adding an API key when I have one.

### 6. Evaluation and Comparison
Prepare a script that runs both approaches against the exact same 15 questions.

It should record:
- Input tokens.
- Output tokens.
- Total tokens.
- Latency.
- Estimated cost per 1,000 questions in INR.
- Manually evaluated answer quality out of 15.

Create a comparison report showing:
- Baseline versus optimized approach.
- Token reduction percentage.
- Cost reduction percentage.
- Answer quality comparison.
- Formula used for cost calculation.
- Model pricing source/configuration.

IMPORTANT:
Do not invent or fabricate API results, token usage, latency, costs, accuracy or quality scores. Since I have no API key, clearly label these as pending until actual API tests are run. You may implement a mock mode for checking the code, but mock results must never be presented as real LLM measurements.

### 7. Testing
- Add tests for knowledge-base loading.
- Add tests for retrieval relevance.
- Add tests for medical safety handling.
- Add tests for unanswerable questions.
- Add tests for baseline and optimized workflows.
- Run all available tests and fix errors.
- Check that Part A still builds and its existing tests pass.

### 8. Documentation
Update or create:
- `README.md`
- `AI_NOTES.md`
- `CLAUDE.md`
- `ai-logs/README.md`

The README must explain:
- Project structure.
- How to install dependencies.
- How to run Part A.
- How to run Part B.
- How to configure the API key.
- How to run evaluation.
- How to compare results.
- Known limitations.
- What I would improve with another week.

AI_NOTES.md must contain three genuine mistakes made by AI and corrected, plus one genuine decision where I chose a different approach from an AI suggestion. Do not invent these experiences. If you cannot verify them from actual work/session history, leave clearly marked placeholders for me to complete.

Do not fabricate AI session logs. Explain how I can export and add my actual session logs.

### 9. Final Verification
Before finishing:
- Run all tests.
- Run the Part A production build.
- Check the folder structure.
- Check that no secrets or API keys are included.
- Check that all assignment requirements are addressed.
- Fix any implementation errors you find.

Finally, give me:
1. A list of files created or modified.
2. Exact PowerShell commands to run the project.
3. Exact commands to run Part B.
4. What is complete.
5. What still requires an API key.
6. What I personally need to do before submission.

Please prioritize a complete, working, beginner-friendly submission over unnecessary complexity. Do not stop after creating the files; implement, test and verify everything possible without an API key.
