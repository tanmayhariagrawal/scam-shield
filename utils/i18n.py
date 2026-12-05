"""Bilingual (English & Hindi) UI strings and cybercrime reporting info."""

from typing import Dict

TRANSLATIONS: Dict[str, Dict[str, str]] = {
    "en": {
        "app_title": "SCAM SHIELD",
        "app_tagline": "Think Before You Click. Detect Before You Trust.",
        "team_badge": "Team SynapTri",
        "hero_heading": "Check Before You Trust",
        "hero_desc": "Paste a suspicious SMS, WhatsApp, UPI, or banking message—or upload a screenshot—for instant AI and rule-based risk analysis.",
        "language_label": "Language / भाषा",
        "tab_text": "Analyze Message",
        "tab_image": "Analyze Screenshot",
        "text_input_label": "Paste suspicious SMS, WhatsApp, UPI, or banking message:",
        "text_input_placeholder": "e.g., Dear customer, your SBI YONO account will be blocked today. Update KYC immediately: http://bit.ly/sbi-kyc-now",
        "sample_label": "Quick Demo Samples:",
        "sample_kyc": "Fake KYC SMS",
        "sample_upi": "UPI PIN Scam",
        "sample_safe": "Normal Bank Alert",
        "analyze_btn": "Analyze Risk",
        "analyze_img_btn": "Analyze Screenshot",
        "upload_label": "Drag and drop a screenshot or click Browse files",
        "upload_help": "Supported formats: PNG, JPG, JPEG, WEBP (Max 10 MB)",
        "upload_ready": "Ready for analysis",
        "image_caption": "Uploaded Screenshot Preview",
        "empty_text_error": "Please enter a message to analyze.",
        "empty_image_error": "Please upload a screenshot image to analyze.",
        "analyzing_spinner": "Analyzing with Rule Engine & Gemini AI...",
        "result_header": "Threat Assessment",
        "risk_class_label": "Risk Classification",
        "low_risk_note": "Low risk does not guarantee authenticity. Always verify independently with your bank or official app.",
        "summary_header": "Analysis Summary",
        "red_flags_header": "Detected Red Flags",
        "no_red_flags": "No specific red flags were detected.",
        "actions_header": "Recommended Safety Actions",
        "ai_badge_on": "Hybrid Mode: Rule Engine + Gemini AI",
        "ai_badge_off": "Fallback Mode: Rule Engine Only",
        "helpline_title": "Report Cybercrime in India",
        "helpline_body": (
            "- **National Cybercrime Helpline:** Call **1930** immediately for financial fraud.\n"
            "- **Online Portal:** [cybercrime.gov.in](https://cybercrime.gov.in)\n"
            "- **Report Fraudulent Calls/SMS:** [Chakshu (Sanchar Saathi)](https://sancharsaathi.gov.in/sfc/)"
        ),
        "disclaimer": (
            "Disclaimer: Scam Shield provides AI-assisted and rule-based risk analysis. "
            "It does not guarantee 100% scam detection. Always verify directly with your bank or official app."
        ),
    },
    "hi": {
        "app_title": "स्कैम शील्ड (SCAM SHIELD)",
        "app_tagline": "क्लिक करने से पहले सोचें। भरोसा करने से पहले जांचें।",
        "team_badge": "टीम SynapTri",
        "hero_heading": "भरोसा करने से पहले जांचें",
        "hero_desc": "तुरंत AI और नियम-आधारित जोखिम विश्लेषण के लिए कोई भी संदिग्ध SMS, WhatsApp, UPI या बैंकिंग संदेश पेस्ट करें या स्क्रीनशॉट अपलोड करें।",
        "language_label": "Language / भाषा",
        "tab_text": "संदेश (Message) जांचें",
        "tab_image": "स्क्रीनशॉट (Screenshot) जांचें",
        "text_input_label": "संदिग्ध SMS, WhatsApp, UPI या बैंकिंग संदेश यहाँ पेस्ट करें:",
        "text_input_placeholder": "उदा., आपका SBI खाता आज बंद हो जाएगा। तुरंत KYC अपडेट करें: http://bit.ly/sbi-kyc-now",
        "sample_label": "त्वरित डेमो उदाहरण:",
        "sample_kyc": "नकली KYC SMS",
        "sample_upi": "UPI PIN धोखाधड़ी",
        "sample_safe": "सामान्य बैंक अलर्ट",
        "analyze_btn": "जोखिम जांचें",
        "analyze_img_btn": "स्क्रीनशॉट जांचें",
        "upload_label": "स्क्रीनशॉट यहाँ ड्रैग और ड्रॉप करें या फ़ाइल चुनें",
        "upload_help": "समर्थित फ़ॉर्मेट: PNG, JPG, JPEG, WEBP (अधिकतम 10 MB)",
        "upload_ready": "जांच के लिए तैयार",
        "image_caption": "अपलोड किया गया स्क्रीनशॉट",
        "empty_text_error": "कृपया जांच के लिए कोई संदेश दर्ज करें।",
        "empty_image_error": "कृपया जांच के लिए कोई स्क्रीनशॉट अपलोड करें।",
        "analyzing_spinner": "नियम इंजन और Gemini AI से जांच हो रही है...",
        "result_header": "जोखिम मूल्यांकन",
        "risk_class_label": "जोखिम श्रेणी",
        "low_risk_note": "कम जोखिम (LOW RISK) प्रामाणिकता की गारंटी नहीं देता। हमेशा अपने बैंक या आधिकारिक ऐप से स्वतंत्र रूप से पुष्टि करें।",
        "summary_header": "विश्लेषण सारांश",
        "red_flags_header": "पहचाने गए खतरे के संकेत (Red Flags)",
        "no_red_flags": "कोई विशेष खतरे का संकेत नहीं मिला।",
        "actions_header": "सुझाए गए सुरक्षा कदम",
        "ai_badge_on": "हाइब्रिड मोड: नियम इंजन + Gemini AI",
        "ai_badge_off": "फ़ॉलबैक मोड: केवल नियम इंजन",
        "helpline_title": "भारत में साइबर अपराध की रिपोर्ट करें",
        "helpline_body": (
            "- **राष्ट्रीय साइबर क्राइम हेल्पलाइन:** वित्तीय धोखाधड़ी के लिए तुरंत **1930** पर कॉल करें।\n"
            "- **ऑनलाइन पोर्टल:** [cybercrime.gov.in](https://cybercrime.gov.in)\n"
            "- **फर्जी कॉल/SMS रिपोर्ट करें:** [चक्षु (संचार साथी)](https://sancharsaathi.gov.in/sfc/)"
        ),
        "disclaimer": (
            "अस्वीकरण: Scam Shield AI और नियम-आधारित जोखिम विश्लेषण प्रदान करता है। "
            "यह 100% स्कैम पहचान की गारंटी नहीं देता। हमेशा अपने बैंक या आधिकारिक ऐप से सीधे सत्यापन करें।"
        ),
    },
}

SAMPLE_MESSAGES: Dict[str, str] = {
    "kyc": (
        "URGENT: Your SBI YONO account will be blocked within 2 hours due to incomplete KYC. "
        "Update your PAN and KYC immediately at http://bit.ly/sbi-kyc-verify to avoid suspension."
    ),
    "upi": (
        "Congratulations! You have won Rs. 15,000 cashback on PhonePe. "
        "To receive the amount in your bank account, open your UPI app and enter your UPI PIN on the collect request."
    ),
    "safe": (
        "Your A/c XX4821 is debited for Rs. 450.00 on 05-12-26 via UPI Ref 434019283712. "
        "If not done by you, call 1800112211."
    ),
}


def t(lang: str, key: str) -> str:
    """Return translated string for the given language and key."""
    return TRANSLATIONS.get(lang, TRANSLATIONS["en"]).get(key, key)
