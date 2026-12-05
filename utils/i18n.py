"""Bilingual (English & Hindi) UI strings and cybercrime reporting info."""

from typing import Dict

TRANSLATIONS: Dict[str, Dict[str, str]] = {
    "en": {
        "app_title": "SCAM SHIELD",
        "app_tagline": "Think Before You Click. Detect Before You Trust.",
        "team_badge": "Team SynapTri",
        "nav_home": "Home",
        "nav_message": "Analyze Message",
        "nav_screenshot": "Analyze Screenshot",
        "nav_how": "How It Works",
        "landing_headline": "AI-Powered Fraud Detection for Indian Digital Payments & Messaging",
        "landing_sub": "Instantly analyze suspicious SMS, WhatsApp messages, UPI requests, and fake banking screenshots before you click or pay.",
        "start_scanning_btn": "Start Scanning",
        "scan_screenshot_btn": "Scan a Screenshot",
        "feature_1_title": "Hybrid AI + Rule Engine",
        "feature_1_desc": "Combines deterministic Indian fraud heuristics with Google Gemini contextual analysis.",
        "feature_2_title": "Screenshot OCR & Vision",
        "feature_2_desc": "Upload payment, KYC, or WhatsApp screenshots for multimodal inspection.",
        "feature_3_title": "Bilingual & Actionable",
        "feature_3_desc": "Clear risk levels, red-flag explanations, and 1930 cybercrime guidance in English & Hindi.",
        "how_title": "How Scam Shield Works",
        "how_step_1_title": "1. Submit Message or Screenshot",
        "how_step_1_desc": "Paste any suspicious SMS/WhatsApp text or upload a screenshot (PNG, JPG, WEBP). Images are validated and resized in-memory with Pillow.",
        "how_step_2_title": "2. Hybrid Fraud Analysis",
        "how_step_2_desc": "Our rule engine checks known Indian scam patterns (UPI PIN traps, fake KYC, .apk links) while Gemini AI evaluates full context and manipulation tactics.",
        "how_step_3_title": "3. Fail-Safe Risk Assessment",
        "how_step_3_desc": "You receive a clear SCAM, SUSPICIOUS, or LOW RISK rating, detected red flags, and safety steps. Unverified messages are never auto-marked safe.",
        "footer_credit": "Built by Team SynapTri • National Cybercrime Helpline: 1930 • cybercrime.gov.in",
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
        "nav_home": "होम",
        "nav_message": "संदेश जांचें",
        "nav_screenshot": "स्क्रीनशॉट जांचें",
        "nav_how": "यह कैसे काम करता है",
        "landing_headline": "भारतीय डिजिटल भुगतान और मैसेजिंग के लिए AI-आधारित धोखाधड़ी पहचान",
        "landing_sub": "क्लिक या भुगतान करने से पहले संदिग्ध SMS, WhatsApp संदेश, UPI अनुरोध और नकली बैंकिंग स्क्रीनशॉट की तुरंत जांच करें।",
        "start_scanning_btn": "स्कैनिंग शुरू करें",
        "scan_screenshot_btn": "स्क्रीनशॉट स्कैन करें",
        "feature_1_title": "हाइब्रिड AI + नियम इंजन",
        "feature_1_desc": "भारतीय धोखाधड़ी नियमों और Google Gemini संदर्भ विश्लेषण का संयोजन।",
        "feature_2_title": "स्क्रीनशॉट OCR और विज़न",
        "feature_2_desc": "मल्टीमॉडल जांच के लिए भुगतान, KYC या WhatsApp स्क्रीनशॉट अपलोड करें।",
        "feature_3_title": "द्विभाषी और व्यावहारिक",
        "feature_3_desc": "अंग्रेजी और हिंदी में स्पष्ट जोखिम स्तर, खतरे के संकेत और 1930 हेल्पलाइन मार्गदर्शन।",
        "how_title": "Scam Shield कैसे काम करता है",
        "how_step_1_title": "1. संदेश या स्क्रीनशॉट दें",
        "how_step_1_desc": "कोई भी संदिग्ध SMS/WhatsApp टेक्स्ट पेस्ट करें या स्क्रीनशॉट (PNG, JPG, WEBP) अपलोड करें।",
        "how_step_2_title": "2. हाइब्रिड धोखाधड़ी विश्लेषण",
        "how_step_2_desc": "नियम इंजन ज्ञात भारतीय स्कैम पैटर्न जांचता है और Gemini AI पूरे संदर्भ व दबाव की रणनीतियों का विश्लेषण करता है।",
        "how_step_3_title": "3. सुरक्षित जोखिम मूल्यांकन",
        "how_step_3_desc": "आपको SCAM, SUSPICIOUS या LOW RISK रेटिंग, खतरे के संकेत और सुरक्षा कदम मिलते हैं। असत्यापित संदेश कभी सुरक्षित नहीं माने जाते।",
        "footer_credit": "टीम SynapTri द्वारा निर्मित • राष्ट्रीय साइबर क्राइम हेल्पलाइन: 1930 • cybercrime.gov.in",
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
    """Return translated string for the given language and key, falling back to English."""
    lang_map = TRANSLATIONS.get(lang, TRANSLATIONS["en"])
    if key in lang_map and lang_map[key]:
        return lang_map[key]
    if key in TRANSLATIONS["en"] and TRANSLATIONS["en"][key]:
        return TRANSLATIONS["en"][key]
    return key.replace("_", " ").title()
