"""Analysis orchestrator combining rule-based heuristics and Gemini AI."""

from dataclasses import dataclass, field
from typing import List, Optional
from PIL import Image

from core.config import AppConfig
from core.gemini_client import GeminiAnalysisError, analyze_with_gemini
from core.rules import RuleMatch, evaluate_rules

RISK_ORDER = {"LOW RISK": 0, "SUSPICIOUS": 1, "SCAM": 2}


@dataclass
class AnalysisResult:
    """Unified output returned to the UI."""

    risk_level: str
    summary: str
    red_flags: List[str] = field(default_factory=list)
    recommended_actions: List[str] = field(default_factory=list)
    rule_matches: List[RuleMatch] = field(default_factory=list)
    ai_used: bool = False
    ai_error: Optional[str] = None


def _default_actions(risk_level: str, language: str) -> List[str]:
    """Return fallback safety actions when AI is unavailable."""
    if language == "hi":
        if risk_level == "SCAM":
            return [
                "किसी भी लिंक पर क्लिक न करें और न ही कोई ऐप (.apk) डाउनलोड करें।",
                "अपना OTP, UPI PIN, CVV या पासवर्ड किसी के साथ साझा न करें।",
                "भेजने वाले को ब्लॉक करें और 1930 या cybercrime.gov.in पर रिपोर्ट करें।",
            ]
        return [
            "आधिकारिक बैंक ऐप या वेबसाइट से स्वतंत्र रूप से पुष्टि करें।",
            "सत्यापन से पहले कोई भुगतान न करें और न ही व्यक्तिगत जानकारी साझा करें।",
        ]

    if risk_level == "SCAM":
        return [
            "Do not click any links or download any attachments (.apk).",
            "Never share your OTP, UPI PIN, CVV, or banking passwords.",
            "Block the sender and report immediately at 1930 or cybercrime.gov.in.",
        ]
    return [
        "Verify independently using your bank or service provider's official app.",
        "Do not make payments or share personal details until verified.",
    ]


def analyze_message(
    config: AppConfig,
    language: str = "en",
    text: Optional[str] = None,
    image: Optional[Image.Image] = None,
) -> AnalysisResult:
    """Run hybrid rule-based + Gemini AI analysis with fail-safe guardrails."""
    clean_text = (text or "").strip()
    rule_output = evaluate_rules(clean_text) if clean_text else {
        "matches": [],
        "total_score": 0,
        "suggested_risk": "SUSPICIOUS",
    }
    matches: List[RuleMatch] = rule_output["matches"]  # type: ignore[assignment]
    rule_risk: str = rule_output["suggested_risk"]  # type: ignore[assignment]

    rule_labels = [
        m.label_hi if language == "hi" else m.label_en for m in matches
    ]

    ai_result = None
    ai_error: Optional[str] = None

    if config.has_api_key:
        try:
            ai_result = analyze_with_gemini(
                api_key=config.gemini_api_key,
                model_name=config.gemini_model,
                language=language,
                text=clean_text or None,
                image=image,
                rule_hints=rule_labels,
            )
        except GeminiAnalysisError as exc:
            ai_error = str(exc)
    else:
        ai_error = (
            "GEMINI_API_KEY is not configured. Running in rule-based fallback mode."
        )

    if ai_result is not None:
        ai_risk = ai_result["risk_level"]
        # Take the higher risk between deterministic rules and AI
        final_risk = (
            rule_risk
            if RISK_ORDER[rule_risk] > RISK_ORDER[ai_risk]
            else ai_risk
        )
        combined_flags = list(dict.fromkeys(rule_labels + ai_result["red_flags"]))
        actions = ai_result["recommended_actions"] or _default_actions(final_risk, language)
        summary = ai_result["summary"]
        return AnalysisResult(
            risk_level=final_risk,
            summary=summary,
            red_flags=combined_flags,
            recommended_actions=actions,
            rule_matches=matches,
            ai_used=True,
            ai_error=None,
        )

    # Fail-safe fallback: never classify unverified input as LOW RISK
    fallback_risk = rule_risk if rule_risk in ("SCAM", "SUSPICIOUS") else "SUSPICIOUS"
    if language == "hi":
        fallback_summary = (
            "AI विश्लेषण उपलब्ध नहीं है। नियम-आधारित जांच के आधार पर परिणाम दिखाया जा रहा है; "
            "कृपया पूरी तरह सत्यापित किए बिना इस संदेश पर भरोसा न करें।"
        )
    else:
        fallback_summary = (
            "AI verification is currently unavailable. Showing rule-based findings only; "
            "do not treat this unverified message as safe."
        )

    return AnalysisResult(
        risk_level=fallback_risk,
        summary=fallback_summary,
        red_flags=rule_labels,
        recommended_actions=_default_actions(fallback_risk, language),
        rule_matches=matches,
        ai_used=False,
        ai_error=ai_error,
    )
