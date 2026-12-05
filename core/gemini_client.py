"""Google Gemini API client for text and screenshot scam analysis."""

import json
import re
import time
from typing import Any, Dict, List, Optional
from PIL import Image
from google import genai
from google.genai import errors as genai_errors
from google.genai import types


class GeminiAnalysisError(Exception):
    """Raised when Gemini API analysis fails or returns invalid data."""


_SYSTEM_INSTRUCTION = """You are Scam Shield, a senior cybersecurity analyst specializing in Indian digital fraud:
- Fake KYC updates (SBI, HDFC, ICICI, PAN, Aadhaar)
- UPI PIN & QR code payment scams (entering PIN or scanning QR to "receive" money)
- OTP / CVV / banking credential theft
- Fake bank alerts & phishing links
- Fake job offers & part-time task scams (WhatsApp/Telegram)
- Investment & guaranteed-return scams
- Electricity bill disconnection scams
- Digital arrest / CBI / NCB / TRAI / customs parcel extortion
- WhatsApp impersonation & fake customer support numbers

Analyze the COMPLETE message context, manipulation techniques, and urgency tactics—not just isolated keywords.
Return ONLY a valid JSON object with these exact keys:
{
  "risk_level": "LOW RISK" | "SUSPICIOUS" | "SCAM",
  "summary": "2-3 sentence contextual explanation in the requested language explaining why it is safe, suspicious, or a scam, including any manipulation/urgency tactics.",
  "red_flags": ["specific red flags observed, or empty if legitimate"],
  "recommended_actions": ["2-4 practical safety recommendations in the requested language"]
}

Guidelines:
- Do NOT mark legitimate transactional bank/UPI alerts (e.g., standard debit/credit notifications with no phishing link, no request for OTP/PIN, and no coercion) as SCAM.
- Never claim 100% guaranteed detection.
- If the image is unreadable, blurry, or lacks context, set risk_level to "SUSPICIOUS" and explain why.
- Respond in {language_name} for summary, red_flags, and recommended_actions. Keep risk_level strictly as one of: "LOW RISK", "SUSPICIOUS", "SCAM"."""


def _extract_json(raw_text: str) -> Dict[str, Any]:
    """Parse JSON from model output, stripping markdown fences if present."""
    cleaned = raw_text.strip()
    fence_match = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", cleaned, re.S)
    if fence_match:
        cleaned = fence_match.group(1)
    try:
        data = json.loads(cleaned)
    except json.JSONDecodeError as exc:
        raise GeminiAnalysisError("AI returned an unreadable response format.") from exc

    if not isinstance(data, dict):
        raise GeminiAnalysisError("AI response was not a JSON object.")
    return data


_RETRYABLE_STATUS_CODES = {429, 500, 502, 503, 504}


def _classify_api_error(exc: Exception) -> str:
    """Return a sanitized, user-safe error message distinguishing failure types."""
    code = getattr(exc, "code", None)
    if code in (401, 403):
        return "Gemini API authentication failed. Please check your GEMINI_API_KEY configuration."
    if code == 404:
        return "Configured Gemini model is unavailable or not found."
    if code == 429:
        return "Gemini API rate limit or quota exceeded. Please try again shortly."
    if isinstance(exc, genai_errors.ServerError) or (isinstance(code, int) and 500 <= code < 600):
        return f"Gemini API temporary server error (HTTP {code or '5xx'})."
    return f"Gemini API request failed ({type(exc).__name__})."


def _is_retryable(exc: Exception) -> bool:
    """Return True if the error is a transient 429 or 5xx error."""
    code = getattr(exc, "code", None)
    if code in _RETRYABLE_STATUS_CODES:
        return True
    return isinstance(exc, genai_errors.ServerError)


def analyze_with_gemini(
    api_key: str,
    model_name: str,
    language: str = "en",
    text: Optional[str] = None,
    image: Optional[Image.Image] = None,
    rule_hints: Optional[List[str]] = None,
) -> Dict[str, Any]:
    """Run scam analysis using Google Gemini API."""
    if not api_key:
        raise GeminiAnalysisError("Gemini API key is not configured.")
    if not text and image is None:
        raise GeminiAnalysisError("No text or image provided for analysis.")

    language_name = "Hindi (Devanagari script)" if language == "hi" else "English"
    system_prompt = _SYSTEM_INSTRUCTION.replace("{language_name}", language_name)

    contents: List[Any] = []
    if text:
        prompt_text = f"Analyze this message for Indian scam indicators:\n\n\"\"\"\n{text}\n\"\"\""
        if rule_hints:
            prompt_text += "\n\nAutomated rule-based signals already detected:\n- " + "\n- ".join(rule_hints)
        contents.append(prompt_text)

    if image is not None:
        img_prompt = (
            "Analyze this screenshot (SMS, WhatsApp, UPI, or banking notification) for scam indicators. "
            "Read all visible text, sender details, URLs, QR codes, and payment requests."
        )
        if not text:
            contents.append(img_prompt)
        contents.append(image)

    client = genai.Client(api_key=api_key)
    gen_config = types.GenerateContentConfig(
        system_instruction=system_prompt,
        temperature=0.2,
        response_mime_type="application/json",
    )

    max_attempts = 3
    response = None
    last_exc: Optional[Exception] = None

    for attempt in range(max_attempts):
        try:
            response = client.models.generate_content(
                model=model_name,
                contents=contents,
                config=gen_config,
            )
            last_exc = None
            break
        except Exception as exc:
            last_exc = exc
            if _is_retryable(exc) and attempt < max_attempts - 1:
                time.sleep(1.0 * (2 ** attempt))
                continue
            raise GeminiAnalysisError(_classify_api_error(exc)) from exc

    if last_exc is not None:
        raise GeminiAnalysisError(_classify_api_error(last_exc)) from last_exc

    if not response or not getattr(response, "text", None):
        raise GeminiAnalysisError("Gemini API returned an empty response.")

    parsed = _extract_json(response.text)
    risk = str(parsed.get("risk_level", "SUSPICIOUS")).upper().strip()
    if risk not in {"LOW RISK", "SUSPICIOUS", "SCAM"}:
        risk = "SUSPICIOUS"

    return {
        "risk_level": risk,
        "summary": str(parsed.get("summary", "")).strip(),
        "red_flags": [str(x).strip() for x in parsed.get("red_flags", []) if str(x).strip()],
        "recommended_actions": [
            str(x).strip() for x in parsed.get("recommended_actions", []) if str(x).strip()
        ],
    }
