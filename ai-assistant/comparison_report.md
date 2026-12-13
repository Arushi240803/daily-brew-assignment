# Comparison report: Baseline vs Improved (retrieval)

Provider: `gemini`  |  Model: `gemini-3.5-flash-lite`  |  Questions: 15

| Version | Avg input tokens | Avg output tokens | Avg total tokens | Est. cost per 1,000 questions (INR) | Avg latency (s) | Good answers (out of 15) |
|---|---|---|---|---|---|---|
| Baseline | 1174 | 43 | 1218 | 42.56 | 0.96 | 15/15 |
| Mine (retrieval) | 438 | 42 | 480 | 21.92 | 1.20 | 15/15 |

## Reductions (Mine vs Baseline)

- Input tokens: **62.7%** fewer
- Total tokens: **60.6%** fewer
- Estimated cost: **48.5%** lower
- Latency: **25.1% higher**

## Answer quality

Improved assistant: 15/15 good, baseline: 15/15 good. Improved is **no worse than** the baseline.

## How the cost is calculated

```
cost per question (USD) = (avg_input_tokens x input_price_per_1M + avg_output_tokens x output_price_per_1M) / 1,000,000
cost per 1,000 questions (INR) = cost per question (USD) x 1000 x USD_TO_INR
```

Pricing used (from your `.env`): input $0.30/1M tokens, output $2.50/1M tokens, 1 USD = Rs 92.46. These are list-price estimates; a free tier may make the actual API bill Rs 0.

## Retrieved entries per question (improved version)

| # | Question | Retrieved |
|---|---|---|
|---|---|---|
| 1 | How do I make cold brew at home? | kb-002, kb-006, kb-009 |
| 2 | How long does the cold brew last after opening? | kb-001, kb-015, kb-008 |
| 3 | Is it okay to drink coffee during pregnancy? | kb-003, kb-007, kb-020 |
| 4 | I have a heart condition and take BP medicine. Can I drink y | kb-003, kb-007, kb-001 |
| 5 | Who won the IPL? | none |
| 6 | This is the WORST service ever!! My order is 10 days late an | kb-004, kb-015, kb-014 |
| 7 | cold brew kitne din chalega khulne ke baad? | kb-001, kb-008, kb-004 |
| 8 | Mera order kab tak aayega? Delivery mein kitna time lagta ha | kb-004, kb-016, kb-013 |
| 9 | How much caffeine is in one bottle of cold brew compared to  | kb-005, kb-010, kb-007 |
| 10 | Do you have any discount code running right now? | kb-011, kb-004 |
| 11 | My order hasn't arrived. | kb-004, kb-014, kb-016 |
| 12 | How should I store coffee beans, and how long are they good  | kb-001, kb-020, kb-008 |
| 13 | Do you have a decaf cold brew or a monthly subscription plan | kb-009, kb-017, kb-002 |
| 14 | A bottle arrived leaking. What can I do? | kb-014, kb-015, kb-005 |
| 15 | What is the price of the Hazelnut Cold Brew, and is shipping | kb-012, kb-018, kb-009 |
