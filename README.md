# Daily Brew – Take-Home Assignment

A fictional D2C coffee brand project consisting of two parts:

- **Part A (Optional):** A reusable, data-driven product page built with React and Vite, featuring a date-driven offer banner.
- **Part B (Mandatory):** Brew Buddy, an AI-powered customer support assistant optimized using retrieval to reduce LLM token usage and cost.

Part C is not implemented.

---

## Table of Contents

1. Project Overview
2. Technology Stack
3. Project Structure
4. Part A – Product Page
5. Part B – Brew Buddy AI Assistant
6. Retrieval Approach
7. Evaluation Methodology
8. Evaluation Results
9. Setup and Installation
10. Running the Project
11. API Configuration
12. Known Limitations
13. Future Improvements

---

## 1. Project Overview

The objective of this assignment was to build a reusable product page and improve the efficiency of an AI customer support assistant.

The main focus of Part B was to compare a baseline assistant that sends the entire knowledge base with every request against an improved assistant that retrieves only relevant knowledge base entries.

The comparison considers:

- Input and output token usage
- Total token consumption
- Estimated API cost
- Response latency
- Answer quality through manual grading

---

## 2. Technology Stack

| Area | Technologies |
|---|---|
| Frontend | React, Vite, JavaScript, CSS |
| Product Data | JSON |
| Backend / AI Assistant | Python |
| LLM Provider | Google Gemini |
| Retrieval | BM25, keyword matching, synonyms and Hinglish support |
| Testing | Python unittest, frontend tests |
| Version Control | Git and GitHub |

---

## 3. Project Structure

```text
daily-brew-assignment/
│
├── frontend/                   # Part A: React product page
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   ├── data/
│   │   ├── pages/
│   │   ├── styles/
│   │   └── utils/
│   ├── tests/
│   ├── package.json
│   └── vite.config.js
│
├── products/                   # Product JSON data
│   ├── classic-cold-brew.json
│   └── hazelnut-cold-brew.json
│
├── config/
│   └── offer.json              # Offer configuration
│
├── ai-assistant/               # Part B: Brew Buddy
│   ├── kb/                     # 20 knowledge base entries
│   ├── eval/
│   │   ├── questions.txt
│   │   ├── expected.md
│   │   ├── checks.json
│   │   ├── grades_baseline.json
│   │   └── grades_mine.json
│   ├── tests/
│   ├── baseline.py
│   ├── main.py
│   ├── retrieval.py
│   ├── llm.py
│   ├── kb_loader.py
│   ├── run_eval.py
│   ├── grade.py
│   ├── compare.py
│   ├── requirements.txt
│   ├── .env.example
│   ├── results_baseline.json
│   ├── results_mine.json
│   └── comparison_report.md
│
├── ai-logs/                    # AI development session logs
├── AI_NOTES.md
├── CLAUDE.md
├── .gitignore
└── README.md
```

---

## 4. Part A – Reusable Product Page

### Features

- Reusable React product page template.
- Two products: Classic Cold Brew and Hazelnut Cold Brew.
- Product information stored separately in JSON files.
- Product switcher to change between products.
- Product image gallery.
- Product benefits, ingredients and serving information.
- Pricing and reviews.
- Frequently Asked Questions section.
- Configurable offer banner driven by dates and offer settings.
- Responsive layout for different screen sizes.

### Product Data

Each product has its own JSON file inside the `products/` directory.

This separates product content from UI components and makes it easier to add more products without duplicating the page implementation.

### Offer Banner

The offer banner is configured through:

```text
config/offer.json
```

It supports:

- Enable/disable functionality.
- Offer code.
- Start and end dates.
- Date-driven visibility.

For testing, the frontend supports a date override through a URL query parameter.

Example:

```text
http://localhost:5173/?now=2027-01-05
```

This allows testing the banner against a simulated date.

---

## 5. Part B – Brew Buddy AI Assistant

Brew Buddy is a customer support assistant for the fictional Daily Brew coffee brand.

It uses a knowledge base containing 20 entries covering product information, delivery, returns, order support, health-related questions and other customer queries.

Two implementations are compared.

### Baseline Assistant

The baseline implementation sends the entire knowledge base with every user question.

This provides the model with all available information but increases input token usage and API cost.

Implementation:

```text
ai-assistant/baseline.py
```

### Improved Assistant

The improved implementation uses retrieval to select relevant knowledge base entries before sending the prompt to the LLM.

Instead of including all 20 entries, it generally includes only 2–3 relevant entries.

Implementation:

```text
ai-assistant/main.py
```

---

## 6. Retrieval Approach

The retrieval implementation uses BM25-based keyword ranking with additional synonym and Hinglish support.

The retrieval process works as follows:

1. **Text preprocessing:** Converts the query to lowercase, removes filler words and lightly normalizes words.
2. **Synonym expansion:** Adds helper terms for common synonyms and Hinglish expressions.
3. **BM25 scoring:** Scores the knowledge base entries based on their relevance to the user's query.
4. **Safety rules:** Ensures important medical and order-related information is included for relevant questions.
5. **Entry selection:** Selects up to three relevant entries. Entries with zero relevance are not added as filler.

### Safety and Response Rules

The improved assistant also includes prompt-level rules to:

- Handle angry customers with empathy.
- Support Hinglish queries.
- Avoid guessing order status.
- Avoid inventing information.
- Provide concise responses.
- Handle medical questions carefully using the relevant knowledge base information.

For example, medical-looking queries trigger the inclusion of the relevant medical knowledge base entry (`kb-003`), while order-status questions include `kb-004`.

---

## 7. Evaluation Methodology

Both assistants were evaluated using the same set of 15 questions.

The evaluation process:

1. Run the baseline assistant on all 15 questions.
2. Run the improved retrieval assistant on the same questions.
3. Record token usage, response time and estimated cost.
4. Manually grade the generated answers against the expected answer criteria.
5. Generate a comparison report.

### Evaluation Files

| File | Purpose |
|---|---|
| `eval/questions.txt` | Evaluation questions |
| `eval/expected.md` | Expected answer criteria |
| `eval/grades_baseline.json` | Manual grading for baseline |
| `eval/grades_mine.json` | Manual grading for improved assistant |
| `results_baseline.json` | Baseline evaluation results |
| `results_mine.json` | Improved evaluation results |
| `comparison_report.md` | Generated comparison report |

The evaluation used the Gemini API through environment-based configuration.

---

## 8. Evaluation Results

The following results were obtained from the real Gemini evaluation and manual grading.

### Baseline vs Improved Assistant

| Metric | Baseline | Improved |
|---|---:|---:|
| Average input tokens | 1,174 | 438 |
| Average output tokens | 43 | 42 |
| Average total tokens | 1,218 | 480 |
| Estimated cost per 1,000 questions | ₹42.56 | ₹21.92 |
| Average latency | 0.96 sec | 1.20 sec |
| Good answers | 15/15 | 15/15 |

### Key Observations

**1. Input token reduction**

The improved assistant reduced average input token usage by approximately 62.7%.

**2. Total token reduction**

Average total token consumption decreased by approximately 60.6%.

**3. Cost reduction**

Estimated API cost per 1,000 questions decreased by approximately 48.5%.

**4. Answer quality**

Both implementations received 15 out of 15 good answers in manual grading.

**5. Latency trade-off**

Average response latency increased by approximately 25.1% in the improved implementation.

This is an important trade-off because retrieval introduces additional processing time.

### Conclusion

The retrieval-based assistant significantly reduced token consumption and estimated API cost while maintaining the same manually graded answer quality on the evaluation set.

However, the improved implementation had slightly higher average latency.

For this experiment, retrieval was effective in reducing prompt size and estimated cost, although latency remains an area for further optimization.

*Note: Cost figures are estimates based on the configured Gemini pricing and recorded token usage. Actual charges may vary depending on the provider, model and account tier.*

---

## 9. Setup and Installation

### Prerequisites

- Node.js 18 or later.
- Python 3.10 or later.
- Git.
- A Gemini API key for real LLM evaluations.

Mock mode and automated Python tests do not require an API key.

---

## 10. Running the Project

### Part A – Frontend

Open PowerShell and run:

```powershell
cd frontend
npm install
npm run dev
```

Open:

```text
http://localhost:5173
```

To run frontend tests:

```powershell
npm test
```

To create a production build:

```powershell
npm run build
```

### Part B – AI Assistant

Open another PowerShell terminal:

```powershell
cd ai-assistant
```

Create and activate a virtual environment:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

Run automated tests:

```powershell
python -m unittest discover -s tests -v
```

The project contains 34 Python tests.

### Run Mock Evaluation

```powershell
python run_eval.py --mock
```

Mock mode is useful for checking the application flow without making real API calls. Mock results should not be treated as real evaluation measurements.

### Run Real Evaluation

```powershell
python run_eval.py
```

Run manual grading:

```powershell
python grade.py
```

Generate the comparison report:

```powershell
python compare.py
```

The generated report is saved as:

```text
comparison_report.md
```

---

## 11. API Configuration

The project supports mock mode and real API providers.

For the real evaluation, Google Gemini was used.

### Configure Gemini

1. Create an API key through Google AI Studio.
2. Navigate to the `ai-assistant` directory.
3. Copy the example configuration:

```powershell
Copy-Item .env.example .env
```

4. Open the `.env` file and configure:

```env
LLM_PROVIDER=gemini
LLM_MODEL=gemini-3.5-flash-lite
LLM_API_KEY=your_api_key

```

Also configure the pricing and other settings present in `.env.example`.

5. Run the evaluation using the real provider.

### Security

- The actual `.env` file is excluded through `.gitignore`.
- `.env.example` contains only placeholder configuration.
- Never commit API keys, passwords or other credentials to GitHub.

The API key is required only for real API calls. Automated tests and mock mode do not require it.

---

## 12. Known Limitations

- The evaluation contains only 15 questions, which is a relatively small test set.
- Both assistants were manually graded using the same expected-answer criteria. Results may differ on a larger or more diverse test set.
- The improved implementation changes both retrieval and the prompt. Therefore, token reductions cannot be attributed to retrieval alone.
- Retrieval is keyword-based and may miss paraphrases that are not covered by the synonym rules.
- Embedding-based semantic retrieval could improve matching but would add complexity.
- The knowledge base and evaluation questions were created for this assignment. Some additional product and policy entries contain fictional demo information.
- The knowledge base was tuned after an initial retrieval check, including splitting `kb-009` to improve price-question matching. This may affect generalization to unseen questions.
- Latency can vary due to network conditions and additional retrieval processing.
- Real-provider integration was evaluated using Gemini. Other provider integrations have not been verified through equivalent live evaluations.
- Part A uses sample reviews, generated product images and a demo Add to Cart button. It is not connected to a real e-commerce backend.

---

## 13. Future Improvements

If given more development time, I would focus on:

1. Expanding the evaluation set from 15 to at least 50 questions.
2. Testing retrieval against more varied customer queries and paraphrases.
3. Comparing BM25 with embedding-based semantic retrieval.
4. Running multiple evaluation rounds to understand latency variation.
5. Adding an LLM-based evaluation judge alongside manual grading.
6. Implementing response caching to reduce repeated API calls.
7. Exploring model routing for simple and complex customer questions.
8. Adding a feedback loop to identify unanswered customer questions and improve the knowledge base.
9. Extending the product page with cart functionality and visual regression testing.

---

## Final Summary

This project demonstrates:

- A reusable React product page driven by JSON data.
- A configurable, date-driven promotional banner.
- A Python-based customer support assistant.
- BM25-based knowledge retrieval with synonym and Hinglish support.
- Safety-focused retrieval and response rules.
- A comparison between full-knowledge-base prompting and retrieval-based prompting.
- Real Gemini evaluation with manual answer grading.
- Measured reductions in token usage and estimated API cost, alongside an observed latency trade-off.

The key outcome of Part B is that the retrieval-based assistant achieved the same manually graded answer quality on the 15-question evaluation set while using fewer tokens and reducing estimated API cost.
