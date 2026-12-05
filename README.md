# 🛡️ Scam Shield

**AI-Powered Fraud & Scam Detection for Indian Users**  
*Built by Team SynapTri for Buildathon 1.0*

## 🌐 Live Demo
- **Live Website:** [https://synaptri-scamshield.streamlit.app/](https://synaptri-scamshield.streamlit.app/)
- **GitHub Repository:** [https://github.com/tanmayhariagrawal/scam-shield](https://github.com/tanmayhariagrawal/scam-shield)

Scam Shield helps Indian users detect fraudulent SMS messages, WhatsApp scams, UPI/QR traps, and fake banking notifications using a hybrid Google Gemini AI + rule-based engine with English and Hindi support.

---

## 1. Problem Statement
Digital payments and messaging platforms in India (UPI, WhatsApp, SMS) have seen a surge in targeted social-engineering scams—including fake KYC suspension alerts, UPI PIN/QR collect traps, digital arrest extortion, electricity bill disconnection threats, and part-time job/investment scams. Everyday users often struggle to distinguish urgent, official-looking messages from genuine bank notifications.

## 2. Solution & Unique Features
**Scam Shield** is a bilingual (English & Hindi) cybersecurity web application that analyzes suspicious messages and screenshots in seconds.

**Key Features:**
- **Dual Input Modes:** Analyze pasted text (SMS/WhatsApp/UPI) or uploaded screenshots (`PNG`, `JPG`, `JPEG`, `WEBP`).
- **Hybrid Detection Engine:** Combines deterministic Indian fraud heuristics with Google Gemini multimodal AI.
- **3-Tier Risk Classification:** `🟢 SAFE / LOW RISK`, `🟠 SUSPICIOUS`, and `🔴 SCAM`—with a fail-safe guardrail that never auto-classifies unverified inputs as safe.
- **Actionable Guidance:** Explains detected red flags and provides concrete safety actions.
- **Bilingual Support:** Full English and Hindi (`हिन्दी`) UI and AI analysis.
- **Indian Cybercrime Reporting:** Persistent **1930** National Cybercrime Helpline, `cybercrime.gov.in`, and Chakshu reporting links.

## 3. System Architecture
```text
Streamlit UI (app.py + assets/styles.css + utils/i18n.py)
        │
        ▼
Analysis Orchestrator (core/analyzer.py)
  ├── Input Validation & Pillow Image Preprocessing (core/image_processor.py)
  ├── Rule-Based Fraud Engine (core/rules.py)
  └── Google Gemini Multimodal Client (core/gemini_client.py)
        │
        ▼
Fail-Safe Risk Fusion -> Risk Badge + Red Flags + Safety Actions + 1930 Helpline
```

## 4. Technology Stack
- **Frontend:** Python, Streamlit, Custom Dark-Navy/Cyan CSS
- **AI Engine:** Google Gemini API (`google-genai`, `gemini-3.5-flash-lite`)
- **Image Processing:** Pillow (`PIL`)
- **Configuration & Security:** `python-dotenv` (`.env` excluded via `.gitignore`)

## 5. Gemini AI Integration
- Uses `google-genai` with structured JSON output (`response_mime_type="application/json"`).
- Evaluates complete message context, manipulation techniques, and urgency tactics across 12 Indian fraud categories, rather than relying on isolated keywords.
- Supports multimodal screenshot analysis directly from in-memory Pillow `RGB` images.

## 6. Rule-Based Fallback
- If `GEMINI_API_KEY` is missing or the Gemini API is temporarily unavailable, `core/analyzer.py` automatically falls back to `core/rules.py`.
- Scans for high-confidence Indian scam patterns (UPI PIN traps, OTP/CVV requests, `.apk` malware links, shortened URLs, KYC/account suspension threats, fake job/investment lures).
- **Fail-Safe Guardrail:** Unverified messages when AI is unavailable are never marked `LOW RISK`.

## 7. Complete User Workflow
1. Select language (**English** or **हिन्दी**).
2. Choose **Analyze Message Text** (or click a quick demo sample) or **Analyze Screenshot**.
3. Click **Analyze Risk**.
4. Review the **Threat Assessment** banner, **Detected Red Flags**, and **Recommended Safety Actions**.
5. If a scam is detected, use the **1930** helpline or `cybercrime.gov.in` card to report it.

## 8. Demonstration Scenarios (5+ Scams)
1. **Fake KYC SMS:** `"URGENT: Your SBI YONO account will be blocked within 2 hours due to incomplete KYC. Update at http://bit.ly/sbi-kyc-verify"` → `SCAM`
2. **UPI PIN Scam:** `"Congratulations! You have won Rs. 15,000 cashback on PhonePe. Enter your UPI PIN on the collect request to receive."` → `SCAM`
3. **Digital Arrest Scam:** `"TRAI: Your mobile number will be disconnected in 2 hours due to illegal activities. Speak with CBI officer for digital arrest verification."` → `SCAM`
4. **Fake Job Offer:** `"Part-time job! Earn Rs 3000 daily from home by liking YouTube videos. Join our Telegram VIP group now."` → `SUSPICIOUS` / `SCAM`
5. **Screenshot Scam:** Upload a screenshot of a fake bank/UPI alert → `SCAM`
6. **Legitimate Bank Debit:** `"Rs. 1,250.00 debited from A/c **4821 on 05-12-26 to Zomato via UPI. Avl Bal: Rs. 18,430.50."` → `LOW RISK`

## 9. Limitations & Future Improvements
- **Limitations:** AI-assisted risk assessment is probabilistic and does not guarantee 100% scam detection; live AI mode requires internet access and a valid Gemini API key.
- **Future Improvements:** Regional Indian language expansion (Tamil, Telugu, Bengali, Marathi), direct URL reputation lookup, and WhatsApp/SMS bot integration.

## 10. Running on Another Computer
```bash
# 1. Clone or copy the project folder
cd scam_shield

# 2. Create virtual environment & install dependencies
python3 -m venv .venv
source .venv/bin/activate   # On Windows: .venv\Scripts\activate
pip install -r requirements.txt

# 3. Configure environment variables
cp .env.example .env
# Edit .env and add your GEMINI_API_KEY

# 4. Run the application
streamlit run app.py
```
