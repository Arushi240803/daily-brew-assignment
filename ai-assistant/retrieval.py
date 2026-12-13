"""Retrieval: pick the 2-3 most relevant knowledge base entries for a question.

How it works (simple on purpose):
1. Turn the question into lowercase word pieces ("tokens"), drop filler words, and lightly stem them.
2. Add a few extra search words for common synonyms and Hinglish (e.g. "kitne din" -> "days").
3. Score every entry with BM25 (a standard keyword-ranking formula).
4. SAFETY RULES: if the question looks medical, entry kb-003 (health-safety) is ALWAYS included,
   even if its keywords did not match. If it looks like an order-status question, kb-004 is always included.
5. Return at most `top_k` entries. Entries with a score of 0 are never added just to fill space.
"""
import math
import re

ALWAYS_FOR_MEDICAL = "kb-003"
ALWAYS_FOR_ORDER_STATUS = "kb-004"

STOPWORDS = set("""a an the is are was were am be been do does did can could should would will shall may might
i me my mine we our you your it its this that these those there here of to in on at for from with by about as
and or but if so than then too very just not no yes any some how what when where who whom which why
have has had having get got please tell want need hi hello hey ok okay also still right now every
ka ki ke ko hai hain hota hoti hote se me mein par aur ya kya nahi""".split())

# Words that suggest a medical / health question (matched as prefixes). English + Hinglish.
MEDICAL_PREFIXES = ("pregnan", "heart", "cardiac", "medic", "doctor", "bp", "pressure", "diabet", "breastfe",
                    "anxiety", "disease", "health", "condition", "symptom", "dose", "dil", "dawai", "dawa",
                    "garbh", "baby", "thyroid", "ulcer", "insomnia", "palpitation")

# Patterns that suggest "where is my order?" questions.
ORDER_STATUS_PATTERNS = (
    r"hasn'?t arrived", r"not arrived", r"haven'?t (received|got)", r"never (got|received|arrived)",
    r"not received", r"where is my order", r"order status", r"\btrack", r"\blate\b", r"\bdelay",
    r"kab (tak )?(aa|mil|pahu)", r"nahi (aaya|mila|pahuncha)", r"\bkahan\b",
)

# Extra search words. Left side = word the customer might use, right side = words used in our KB.
SYNONYMS = {
    "last": "storage within days open", "long": "days", "keep": "store storage", "stored": "store storage",
    "store": "storage", "fridge": "refrigerated", "refrigerate": "refrigerated", "expire": "within days open",
    "expiry": "within days open", "fresh": "within days", "discount": "offer code", "coupon": "offer code",
    "promo": "offer code", "sale": "offer", "cost": "price", "free": "shipping", "leaking": "damaged returns",
    "leak": "damaged returns", "broken": "damaged returns", "damaged": "returns", "refund": "refund returns",
    "return": "returns", "money": "refund", "contact": "support", "email": "support", "call": "support",
    "phone": "support", "cancel": "cancelled", "address": "address cancelled", "make": "brew", "recipe": "brew",
    "arrive": "delivery", "arrived": "delivery", "late": "delivery", "caffeine": "caffeine mg",
    # Hinglish
    "kitne": "days", "din": "days", "chalega": "storage last open", "khulne": "open", "kab": "delivery days",
    "aayega": "delivery days", "aaya": "delivery", "kitna": "days", "paisa": "refund", "wapas": "refund returns",
    "kaise": "make brew", "banaye": "make brew", "banate": "make brew", "banau": "make brew",
    "dawai": "medication", "dawa": "medication", "garbh": "pregnancy", "garbhavastha": "pregnancy",
    "dil": "heart",
}


def stem(word):
    """Very light stemming so 'days'/'day' and 'brewing'/'brew' match."""
    if word.endswith("ies") and len(word) > 4:
        return word[:-3] + "y"
    for suffix in ("ing", "ed", "es"):
        if word.endswith(suffix) and len(word) - len(suffix) >= 3:
            return word[: -len(suffix)]
    if word.endswith("s") and not word.endswith("ss") and len(word) > 3:
        return word[:-1]
    return word


def raw_tokens(text):
    return re.findall(r"[a-z0-9₹]+", text.lower().replace("’", "'"))


def tokenize(text):
    return [stem(t) for t in raw_tokens(text) if t not in STOPWORDS]


def expand_query(question):
    """Return the question's tokens plus synonym/Hinglish helper words."""
    tokens = tokenize(question)
    extra = []
    for word in raw_tokens(question):
        if word in SYNONYMS:
            extra.extend(tokenize(SYNONYMS[word]))
    return tokens + extra


def is_medical_question(question):
    return any(token.startswith(MEDICAL_PREFIXES) for token in raw_tokens(question))


def is_order_status_question(question):
    text = question.lower().replace("’", "'")
    return any(re.search(pattern, text) for pattern in ORDER_STATUS_PATTERNS)


class BM25Index:
    """BM25 over knowledge base entries (topic + text). k1 and b are the usual defaults."""

    def __init__(self, entries, k1=1.5, b=0.75):
        self.entries, self.k1, self.b = entries, k1, b
        self.docs = [tokenize(f"{e['topic']} {e['text']}") for e in entries]
        self.avg_len = sum(len(d) for d in self.docs) / max(1, len(self.docs))
        self.doc_freq = {}
        for doc in self.docs:
            for term in set(doc):
                self.doc_freq[term] = self.doc_freq.get(term, 0) + 1

    def score(self, query_tokens):
        n = len(self.docs)
        scores = []
        for doc in self.docs:
            total = 0.0
            for term in set(query_tokens):
                tf = doc.count(term)
                if tf == 0:
                    continue
                idf = math.log(1 + (n - self.doc_freq[term] + 0.5) / (self.doc_freq[term] + 0.5))
                total += idf * tf * (self.k1 + 1) / (tf + self.k1 * (1 - self.b + self.b * len(doc) / self.avg_len))
            scores.append(total)
        return scores


def retrieve(question, entries, top_k=3, index=None):
    """Return up to top_k entries as dicts: {entry, score, reason}. reason is 'safety rule' or 'keyword match'."""
    index = index or BM25Index(entries)
    scores = index.score(expand_query(question))
    by_id = {e["id"]: (e, s) for e, s in zip(entries, scores)}

    chosen = []  # safety entries go first so they can never be pushed out by keyword matches
    if is_medical_question(question) and ALWAYS_FOR_MEDICAL in by_id:
        chosen.append({"entry": by_id[ALWAYS_FOR_MEDICAL][0], "score": by_id[ALWAYS_FOR_MEDICAL][1], "reason": "safety rule"})
    if is_order_status_question(question) and ALWAYS_FOR_ORDER_STATUS in by_id:
        chosen.append({"entry": by_id[ALWAYS_FOR_ORDER_STATUS][0], "score": by_id[ALWAYS_FOR_ORDER_STATUS][1], "reason": "safety rule"})

    taken = {c["entry"]["id"] for c in chosen}
    ranked = sorted(zip(entries, scores), key=lambda pair: pair[1], reverse=True)
    for entry, score in ranked:
        if len(chosen) >= top_k:
            break
        if score > 0 and entry["id"] not in taken:
            chosen.append({"entry": entry, "score": round(score, 3), "reason": "keyword match"})
    return chosen[:top_k]
