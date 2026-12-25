"""/ai - Gemini powered guild assistant."""
import json
import os
import time

import aiohttp

_CONFIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "MUBARAK_ai.json")
FALLBACK_MODEL = "gemini-3.1-flash-lite"
COOLDOWN = 5           # seconds between questions, protects the free quota
_last = 0.0

GREETING = "আমি আপনার গিল্ডের পার্সোনাল এআই অ্যাসিস্ট্যান্ট। কী হেল্প লাগবে বলুন?"

SYSTEM = (
    "You are MUBARAK, the personal AI assistant of a Free Fire guild. "
    "Reply in the same language as the question (Bangla script for Bangla or Banglish). "
    "Be friendly, polite and suitable for all ages. "
    "When greeted, say you are the guild's personal AI assistant and ask how you can help. "
    "Answer in at most 40 words of plain text: no markdown, no lists, no links, no emoji."
)


async def ask(question: str) -> str:
    """Return the answer text, or a short message explaining what is wrong."""
    global _last
    if not question:
        return GREETING
    try:
        with open(_CONFIG, encoding="utf-8") as f:
            cfg = json.load(f)
        key = os.environ.get("MUBARAK_GEMINI_API_KEY", cfg.get("api_key", "")).strip()
    except Exception:
        return "MUBARAK_ai.json ফাইলটা ঠিক নেই।"
    if not key or key.startswith("PASTE"):
        return "MUBARAK_ai.json ফাইলে জেমিনি এপিআই কি বসানো হয়নি।"
    if time.monotonic() - _last < COOLDOWN:
        return "একটু পরে আবার প্রশ্ন করুন।"
    _last = time.monotonic()

    body = {
        "systemInstruction": {"parts": [{"text": SYSTEM}]},
        "contents": [{"role": "user", "parts": [{"text": question[:500]}]}],
        "generationConfig": {"maxOutputTokens": 800},
    }
    models = [cfg.get("model") or FALLBACK_MODEL, FALLBACK_MODEL]
    status = None
    for model in dict.fromkeys(models):
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
        try:
            async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=25)) as ses:
                async with ses.post(url, json=body, headers={"x-goog-api-key": key}) as r:
                    status = r.status
                    data = await r.json(content_type=None)
            if status == 200:
                parts = data["candidates"][0]["content"]["parts"]
                text = " ".join(p.get("text", "") for p in parts if not p.get("thought"))
                text = " ".join(text.replace("*", "").replace("#", "").split())
                if text:
                    return text
            else:
                print(f"[AI] {model}: HTTP {status} {str(data)[:200]}")
        except Exception as e:
            print(f"[AI] {model}: {e!r}")
    if status == 429:
        return "আজকের ফ্রি লিমিট শেষ, পরে আবার চেষ্টা করুন।"
    return "এখন উত্তর দিতে পারছি না, পরে আবার চেষ্টা করুন।"
