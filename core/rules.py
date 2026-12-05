"""Rule-based Indian scam detection engine."""

import re
from dataclasses import dataclass
from typing import Dict, List, Pattern


@dataclass(frozen=True)
class RuleMatch:
    """Represents a single triggered fraud heuristic."""

    rule_id: str
    severity: int  # 1 = low, 2 = medium, 3 = high
    label_en: str
    label_hi: str
    matched_text: str


@dataclass(frozen=True)
class RuleDefinition:
    """Definition of a fraud detection rule."""

    rule_id: str
    severity: int
    label_en: str
    label_hi: str
    patterns: List[Pattern[str]]


_RULES: List[RuleDefinition] = [
    RuleDefinition(
        rule_id="upi_pin_trap",
        severity=3,
        label_en="Asks for UPI PIN / QR scan to receive money (classic UPI scam)",
        label_hi="पैसे प्राप्त करने के लिए UPI PIN या QR कोड स्कैन करने को कहा गया है (UPI धोखाधड़ी)",
        patterns=[
            re.compile(r"\b(enter|share|type)\s+(your\s+)?(upi\s*pin|mpin)\b", re.I),
            re.compile(r"\b(scan\s*(the\s*)?qr|approve\s*(the\s*)?collect).{0,30}\b(receive|get|claim)\b", re.I),
            re.compile(r"\b(receive|claim)\b.{0,30}\b(upi\s*pin|collect\s*request)\b", re.I),
        ],
    ),
    RuleDefinition(
        rule_id="otp_credentials",
        severity=3,
        label_en="Requests sensitive OTP, CVV, or banking PIN",
        label_hi="संवेदनशील OTP, CVV या बैंकिंग PIN मांगा गया है",
        patterns=[
            re.compile(r"\b(share|send|tell|enter|verify)\s+(your\s+)?(otp|cvv|atm\s*pin|netbanking\s*password)\b", re.I),
            re.compile(r"\bdo\s+not\s+share\b", re.I),  # handled carefully? No, skip negative advice
        ],
    ),
    RuleDefinition(
        rule_id="apk_malware",
        severity=3,
        label_en="Contains Android .apk download link (high malware risk)",
        label_hi="इसमें Android .apk डाउनलोड लिंक है (मैलवेयर का उच्च जोखिम)",
        patterns=[
            re.compile(r"https?://\S+\.apk\b", re.I),
            re.compile(r"\b\w+\.apk\b", re.I),
        ],
    ),
    RuleDefinition(
        rule_id="urgency_threat",
        severity=2,
        label_en="Uses artificial urgency or threat of account/service suspension",
        label_hi="खाता या सेवा बंद होने की धमकी देकर जल्दबाज़ी दिखाई जा रही है",
        patterns=[
            re.compile(r"\b(account|kyc|pan|aadhaar|sim|electricity|power)\s+(?:(?:is|has\s+been|will\s+be)\s+)?(blocked|suspended|deactivated|disconnected|frozen)\b", re.I),
            re.compile(r"\b(update|complete|verify)\s+(your\s+)?(kyc|pan|aadhaar)\s+(immediately|today|within\s+\d+\s+hours?)\b", re.I),
            re.compile(r"\b(legal\s+action|arrest\s+warrant|cbi|ncb|customs\s+parcel|digital\s+arrest)\b", re.I),
            re.compile(r"(खाता\s+बंद|केवाईसी\s+अपडेट|बिजली\s+कटेगी|सिम\s+बंद)", re.I),
        ],
    ),
    RuleDefinition(
        rule_id="suspicious_links",
        severity=2,
        label_en="Contains shortened or obfuscated URL",
        label_hi="इसमें संदिग्ध या छोटा किया गया (shortened) वेब लिंक है",
        patterns=[
            re.compile(r"https?://(bit\.ly|tinyurl\.com|t\.co|rb\.gy|cutt\.ly|is\.gd|goo\.gl|ow\.ly)/\S+", re.I),
            re.compile(r"https?://\d{1,3}(?:\.\d{1,3}){3}\S*", re.I),
        ],
    ),
    RuleDefinition(
        rule_id="lottery_reward",
        severity=2,
        label_en="Promises unexpected lottery, prize, or cashback reward",
        label_hi="अप्रत्याशित लॉटरी, इनाम या कैशबैक का लालच दिया गया है",
        patterns=[
            re.compile(r"\b(won|winner|congratulations).{0,35}\b(lottery|prize|jackpot|kbc|lakh|crore|iphone)\b", re.I),
            re.compile(r"\b(claim\s+your\s+(free\s+)?(reward|cashback|gift|prize))\b", re.I),
            re.compile(r"(लॉटरी|इनाम\s+जीता|कैशबैक\s+पाएं)", re.I),
        ],
    ),
    RuleDefinition(
        rule_id="fake_job_investment",
        severity=2,
        label_en="Promises easy part-time job income or guaranteed investment returns",
        label_hi="आसान पार्ट-टाइम नौकरी या गारंटीड निवेश रिटर्न का लालच दिया गया है",
        patterns=[
            re.compile(r"\b(earn|make)\s+(?:rs\.?|inr|₹)?\s*\d[\d,]*\s*(?:daily|per\s+day|weekly|monthly)\s+(?:from\s+home|part[\s-]?time|telegram|whatsapp)\b", re.I),
            re.compile(r"\b(guaranteed\s+returns?|double\s+your\s+money|vip\s+trading\s+group|task\s+scam)\b", re.I),
        ],
    ),
    RuleDefinition(
        rule_id="impersonation_keywords",
        severity=1,
        label_en="Mentions major Indian bank, UPI app, or government agency",
        label_hi="प्रमुख भारतीय बैंक, UPI ऐप या सरकारी संस्था का नाम उपयोग किया गया है",
        patterns=[
            re.compile(r"\b(sbi|hdfc|icici|axis\s*bank|pnb|rbi|trai|income\s*tax|india\s*post|paytm|phonepe|gpay|google\s*pay)\b", re.I),
        ],
    ),
]

# Remove the overly broad "do not share" pattern from otp_credentials
_RULES[1] = RuleDefinition(
    rule_id="otp_credentials",
    severity=3,
    label_en="Requests sensitive OTP, CVV, or banking PIN",
    label_hi="संवेदनशील OTP, CVV या बैंकिंग PIN मांगा गया है",
    patterns=[
        re.compile(r"\b(share|send|tell|enter|provide|forward)\s+(your\s+)?(otp|cvv|atm\s*pin|netbanking\s*password)\b", re.I),
    ],
)


def evaluate_rules(text: str) -> Dict[str, object]:
    """Scan text against Indian scam heuristics and return structured findings."""
    if not text or not text.strip():
        return {"matches": [], "total_score": 0, "suggested_risk": "SUSPICIOUS"}

    matches: List[RuleMatch] = []
    seen_ids = set()

    for rule in _RULES:
        for pattern in rule.patterns:
            found = pattern.search(text)
            if found and rule.rule_id not in seen_ids:
                seen_ids.add(rule.rule_id)
                matches.append(
                    RuleMatch(
                        rule_id=rule.rule_id,
                        severity=rule.severity,
                        label_en=rule.label_en,
                        label_hi=rule.label_hi,
                        matched_text=found.group(0),
                    )
                )
                break

    total_score = sum(m.severity for m in matches)
    has_high = any(m.severity >= 3 for m in matches)

    if has_high or total_score >= 4:
        suggested_risk = "SCAM"
    elif total_score >= 2:
        suggested_risk = "SUSPICIOUS"
    else:
        suggested_risk = "LOW RISK"

    return {
        "matches": matches,
        "total_score": total_score,
        "suggested_risk": suggested_risk,
    }
