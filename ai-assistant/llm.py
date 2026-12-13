"""One place that talks to the LLM provider. Both baseline.py and main.py use call_llm()
so the comparison is fair (same provider, same model, same settings).

Settings come from environment variables (or a .env file, see .env.example):
  LLM_PROVIDER  mock | gemini | groq | openai
  LLM_MODEL     model name from your provider
  LLM_API_KEY   your secret key
  LLM_BASE_URL  (optional) override for OpenAI-compatible providers
  LLM_DELAY_S   (optional) pause between questions, helps with free-tier rate limits
Pricing for the cost estimate:
  PRICE_INPUT_PER_M_USD, PRICE_OUTPUT_PER_M_USD, USD_TO_INR
"""
import json
import os
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent

# On Windows the console may not default to UTF-8; this stops crashes when printing Rs / Hindi text.
for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass


def load_env_file(path=HERE / ".env"):
    """Tiny .env reader (so we do not need an extra package).
    Values already set in the real environment win over the file."""
    if not Path(path).exists():
        return
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        line = line.split("#", 1)[0].strip()
        if not line or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


load_env_file()


def provider():
    return os.environ.get("LLM_PROVIDER", "mock").strip().lower() or "mock"


def is_mock():
    return provider() == "mock"


def model_name():
    return "mock-model" if is_mock() else os.environ.get("LLM_MODEL", "").strip()


def results_path(base_name):
    """results_baseline.json for real runs; results_baseline.mock.json for mock runs.
    This keeps fake mock numbers from ever being saved in the real results files."""
    suffix = ".mock.json" if is_mock() else ".json"
    return HERE / f"{base_name}{suffix}"


# ---------------------------------------------------------------- mock mode
def _estimate_tokens(text):
    """Very rough: ~4 characters per token. ONLY used in mock mode, NOT a real measurement."""
    return max(1, len(text) // 4)


def _call_mock(system, user):
    # Deterministic fake answer. It does not understand anything; it only lets the code run offline.
    text = "[MOCK ANSWER: no real LLM was called] Question received: " + user[:80]
    return text, _estimate_tokens(system + user), _estimate_tokens(text)


# ---------------------------------------------------------------- real providers
def _post_json(url, headers, body):
    import requests  # imported here so mock mode and tests work without it installed

    last_error = None
    for attempt in range(4):  # retry on rate limit / temporary server errors
        response = requests.post(url, headers=headers, json=body, timeout=60)
        if response.status_code in (429, 500, 502, 503):
            last_error = f"HTTP {response.status_code}: {response.text[:200]}"
            time.sleep(5 * (attempt + 1))
            continue
        if response.status_code >= 400:
            raise RuntimeError(f"LLM API error {response.status_code}: {response.text[:300]}")
        return response.json()
    raise RuntimeError(f"LLM API still failing after retries: {last_error}")


def _call_gemini(system, user):
    key, model = os.environ["LLM_API_KEY"], model_name()
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    body = {
        "systemInstruction": {"parts": [{"text": system}]},
        "contents": [{"role": "user", "parts": [{"text": user}]}],
        "generationConfig": {"temperature": 0, "maxOutputTokens": 800},
    }
    data = _post_json(url, {"x-goog-api-key": key, "Content-Type": "application/json"}, body)
    parts = data["candidates"][0].get("content", {}).get("parts", [])
    text = "".join(p.get("text", "") for p in parts).strip()
    usage = data["usageMetadata"]
    # Some Gemini models "think" first; those hidden tokens are billed as output tokens.
    tok_out = usage.get("candidatesTokenCount", 0) + usage.get("thoughtsTokenCount", 0)
    return text, usage["promptTokenCount"], tok_out


def _call_openai_compatible(system, user):
    """Works for OpenAI and Groq (Groq offers an OpenAI-compatible API)."""
    default_urls = {"openai": "https://api.openai.com/v1", "groq": "https://api.groq.com/openai/v1"}
    base = os.environ.get("LLM_BASE_URL") or default_urls[provider()]
    body = {
        "model": model_name(),
        "temperature": 0,
        "max_tokens": 800,
        "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}],
    }
    headers = {"Authorization": f"Bearer {os.environ['LLM_API_KEY']}", "Content-Type": "application/json"}
    data = _post_json(f"{base}/chat/completions", headers, body)
    text = data["choices"][0]["message"]["content"].strip()
    return text, data["usage"]["prompt_tokens"], data["usage"]["completion_tokens"]


def call_llm(system, user):
    """Must return: (answer_text, input_tokens, output_tokens).
    Real providers return the token counts in the response; we use those numbers."""
    name = provider()
    if name == "mock":
        return _call_mock(system, user)
    if not os.environ.get("LLM_API_KEY") or not model_name():
        raise RuntimeError("Set LLM_API_KEY and LLM_MODEL in ai-assistant/.env (see .env.example), "
                           "or use LLM_PROVIDER=mock for offline code checks.")
    if name == "gemini":
        return _call_gemini(system, user)
    if name in ("openai", "groq"):
        return _call_openai_compatible(system, user)
    raise RuntimeError(f"Unknown LLM_PROVIDER '{name}'. Use mock, gemini, groq or openai.")


def pause_between_questions():
    delay = float(os.environ.get("LLM_DELAY_S", "0") or 0)
    if delay > 0 and not is_mock():
        time.sleep(delay)


# ---------------------------------------------------------------- cost
def cost_per_1000_inr(avg_input_tokens, avg_output_tokens):
    """cost per 1,000 questions (INR) =
         (avg_in * input_price_per_M + avg_out * output_price_per_M) / 1,000,000 * 1000 * USD_TO_INR
    Returns None if the pricing variables are not set (the report then says 'pending')."""
    try:
        price_in = float(os.environ["PRICE_INPUT_PER_M_USD"])
        price_out = float(os.environ["PRICE_OUTPUT_PER_M_USD"])
        usd_to_inr = float(os.environ["USD_TO_INR"])
    except (KeyError, ValueError):
        return None
    usd_per_question = (avg_input_tokens * price_in + avg_output_tokens * price_out) / 1_000_000
    return round(usd_per_question * 1000 * usd_to_inr, 2)


def read_questions(path=HERE / "eval" / "questions.txt"):
    return [q.strip() for q in open(path, encoding="utf-8") if q.strip()]


def save_results(base_name, results):
    path = results_path(base_name)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    return path
