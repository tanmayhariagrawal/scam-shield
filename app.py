"""Scam Shield - AI-Powered Scam Detection Web Application (Team SynapTri)."""

from pathlib import Path
import streamlit as st

from core.analyzer import AnalysisResult, analyze_message
from core.config import get_config
from core.image_processor import ImageValidationError, process_uploaded_image
from utils.i18n import SAMPLE_MESSAGES, t

st.set_page_config(
    page_title="Scam Shield | Team SynapTri",
    page_icon="🛡️",
    layout="centered",
    initial_sidebar_state="collapsed",
)


def _load_css() -> None:
    css_path = Path(__file__).parent / "assets" / "styles.css"
    if css_path.exists():
        st.markdown(f"<style>{css_path.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)


def _render_result(result: AnalysisResult, lang: str) -> None:
    risk_meta = {
        "LOW RISK": ("risk-low", "threat-safe", "🟢 LOW RISK"),
        "SUSPICIOUS": ("risk-suspicious", "threat-suspicious", "🟠 SUSPICIOUS"),
        "SCAM": ("risk-scam", "threat-scam", "🔴 SCAM"),
    }.get(result.risk_level, ("risk-suspicious", "threat-suspicious", "🟠 SUSPICIOUS"))

    badge_class, banner_class, display_label = risk_meta
    mode_label = t(lang, "ai_badge_on") if result.ai_used else t(lang, "ai_badge_off")

    # 1. Threat Assessment & 2. Risk Classification
    st.markdown(f'<div class="threat-banner {banner_class}">', unsafe_allow_html=True)
    st.markdown(f"**{t(lang, 'result_header')} — {t(lang, 'risk_class_label')}**")
    st.markdown(
        f'<div style="margin-top:0.35rem;"><span class="risk-badge {badge_class}">{display_label}</span></div>',
        unsafe_allow_html=True,
    )
    st.caption(mode_label)
    if result.ai_error:
        st.warning(result.ai_error)

    # 3. Analysis Summary
    if result.summary:
        st.markdown(f"**{t(lang, 'summary_header')}**")
        st.write(result.summary)
    if result.risk_level == "LOW RISK":
        st.info(t(lang, "low_risk_note"))
    st.markdown("</div>", unsafe_allow_html=True)

    # 4. Detected Red Flags & 5. Recommended Safety Actions
    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown(f'<div class="card-heading">🚩 {t(lang, "red_flags_header")}</div>', unsafe_allow_html=True)
        if result.red_flags:
            for flag in result.red_flags:
                st.markdown(f"- {flag}")
        else:
            st.write(t(lang, "no_red_flags"))
        st.markdown("</div>", unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown(f'<div class="card-heading">✅ {t(lang, "actions_header")}</div>', unsafe_allow_html=True)
        for action in result.recommended_actions:
            st.markdown(f"- {action}")
        st.markdown("</div>", unsafe_allow_html=True)


def main() -> None:
    _load_css()
    config = get_config()

    top_left, top_right = st.columns([3.2, 1])
    with top_right:
        lang_choice = st.selectbox(
            "Language / भाषा",
            options=["en", "hi"],
            format_func=lambda x: "English" if x == "en" else "हिन्दी (Hindi)",
            label_visibility="collapsed",
        )

    with top_left:
        st.markdown(
            f"""
            <div class="shield-hero">
                <div class="shield-logo-box">🛡️</div>
                <div>
                    <div class="shield-title-row">
                        <h1 class="shield-title">{t(lang_choice, 'app_title')}</h1>
                        <span class="team-pill">{t(lang_choice, 'team_badge')}</span>
                    </div>
                    <p class="shield-tagline">{t(lang_choice, 'app_tagline')}</p>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown(
        f"""
        <div class="section-intro">
            <h2 class="section-heading">{t(lang_choice, 'hero_heading')}</h2>
            <p class="section-desc">{t(lang_choice, 'hero_desc')}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    tab_text, tab_image = st.tabs([t(lang_choice, "tab_text"), t(lang_choice, "tab_image")])

    with tab_text:
        if "message_input" not in st.session_state:
            st.session_state.message_input = ""

        st.caption(t(lang_choice, "sample_label"))
        s1, s2, s3 = st.columns(3)
        if s1.button(t(lang_choice, "sample_kyc"), use_container_width=True):
            st.session_state.message_input = SAMPLE_MESSAGES["kyc"]
        if s2.button(t(lang_choice, "sample_upi"), use_container_width=True):
            st.session_state.message_input = SAMPLE_MESSAGES["upi"]
        if s3.button(t(lang_choice, "sample_safe"), use_container_width=True):
            st.session_state.message_input = SAMPLE_MESSAGES["safe"]

        user_text = st.text_area(
            t(lang_choice, "text_input_label"),
            key="message_input",
            height=150,
            max_chars=config.max_text_length,
            placeholder=t(lang_choice, "text_input_placeholder"),
        )

        if st.button(t(lang_choice, "analyze_btn"), key="analyze_text_btn", type="primary", use_container_width=True):
            if not user_text.strip():
                st.error(t(lang_choice, "empty_text_error"))
            else:
                with st.spinner(t(lang_choice, "analyzing_spinner")):
                    res = analyze_message(config=config, language=lang_choice, text=user_text)
                _render_result(res, lang_choice)

    with tab_image:
        uploaded = st.file_uploader(
            t(lang_choice, "upload_label"),
            type=["png", "jpg", "jpeg", "webp"],
            help=t(lang_choice, "upload_help"),
        )
        st.caption(t(lang_choice, "upload_help"))

        if uploaded is not None:
            try:
                processed_img, meta = process_uploaded_image(
                    uploaded.getvalue(),
                    max_size_mb=config.max_image_size_mb,
                    max_dimension=config.max_image_dimension,
                )
                st.markdown(
                    f"""
                    <div class="file-status-bar">
                        <span>📄 <strong>{uploaded.name}</strong> ({meta['size_mb']} MB)</span>
                        <span style="color:#34d399;">● {t(lang_choice, 'upload_ready')}</span>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                st.image(processed_img, caption=t(lang_choice, "image_caption"), use_container_width=True)
                if st.button(t(lang_choice, "analyze_img_btn"), key="analyze_img_btn", type="primary", use_container_width=True):
                    with st.spinner(t(lang_choice, "analyzing_spinner")):
                        res = analyze_message(config=config, language=lang_choice, image=processed_img)
                    _render_result(res, lang_choice)
            except ImageValidationError as exc:
                st.error(str(exc))
        else:
            if st.button(t(lang_choice, "analyze_img_btn"), key="analyze_img_empty_btn", type="primary", use_container_width=True):
                st.error(t(lang_choice, "empty_image_error"))

    st.markdown('<div class="helpline-card">', unsafe_allow_html=True)
    st.markdown(f"### 🚨 {t(lang_choice, 'helpline_title')}")
    st.markdown(t(lang_choice, "helpline_body"))
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown(
        f'<p class="disclaimer-text">{t(lang_choice, "disclaimer")}</p>',
        unsafe_allow_html=True,
    )


if __name__ == "__main__":
    main()
