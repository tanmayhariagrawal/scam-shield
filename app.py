"""Scam Shield - AI-Powered Scam Detection Web Application (Team SynapTri)."""

import html
from pathlib import Path
import streamlit as st

from core.analyzer import AnalysisResult, analyze_message
from core.config import AppConfig, get_config
from core.image_processor import ImageValidationError, process_uploaded_image
from utils.i18n import SAMPLE_MESSAGES, t

st.set_page_config(
    page_title="Scam Shield | Team SynapTri",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed",
)


def _load_css() -> None:
    css_path = Path(__file__).parent / "assets" / "styles.css"
    if css_path.exists():
        st.markdown(f"<style>{css_path.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)


def _render_result(result: AnalysisResult, lang: str) -> None:
    risk_meta = {
        "LOW RISK": ("risk-low", "result-safe", "🟢 LOW RISK"),
        "SUSPICIOUS": ("risk-suspicious", "result-suspicious", "🟠 SUSPICIOUS"),
        "SCAM": ("risk-scam", "result-scam", "🔴 SCAM"),
    }.get(result.risk_level, ("risk-suspicious", "result-suspicious", "🟠 SUSPICIOUS"))

    badge_class, banner_class, display_label = risk_meta
    mode_label = t(lang, "ai_badge_on") if result.ai_used else t(lang, "ai_badge_off")

    rule_score = sum(m.severity for m in result.rule_matches)
    score_badge = f" • Rule Signals: {len(result.rule_matches)} (Score {rule_score})" if result.rule_matches else ""

    if result.ai_error:
        st.warning(result.ai_error)

    summary_html = html.escape(result.summary) if result.summary else ""
    low_note_html = (
        f'<div class="result-note">{html.escape(t(lang, "low_risk_note"))}</div>'
        if result.risk_level == "LOW RISK"
        else ""
    )

    st.markdown(
        f"""
        <div class="result-banner {banner_class}">
            <div class="result-top-row">
                <span class="risk-badge {badge_class}">{display_label}</span>
                <span class="mode-pill">{html.escape(mode_label + score_badge)}</span>
            </div>
            <div class="saas-card-title">{html.escape(t(lang, 'result_header'))} — {html.escape(t(lang, 'summary_header'))}</div>
            <p class="result-summary">{summary_html}</p>
            {low_note_html}
        </div>
        """,
        unsafe_allow_html=True,
    )

    if result.red_flags:
        flags_items = "".join(f"<li>{html.escape(f)}</li>" for f in result.red_flags)
    else:
        flags_items = f"<li>{html.escape(t(lang, 'no_red_flags'))}</li>"

    actions_items = "".join(f"<li>{html.escape(a)}</li>" for a in result.recommended_actions)

    st.markdown(
        f"""
        <div class="result-cols">
            <div class="saas-card">
                <div class="saas-card-title">🚩 {html.escape(t(lang, 'red_flags_header'))}</div>
                <ul class="result-list">{flags_items}</ul>
            </div>
            <div class="saas-card">
                <div class="saas-card-title">✅ {html.escape(t(lang, 'actions_header'))}</div>
                <ul class="result-list">{actions_items}</ul>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def _render_home(lang: str) -> None:
    st.markdown(
        f"""
        <div class="landing-hero">
            <span class="landing-eyebrow">🛡️ {html.escape(t(lang, 'team_badge'))} • Cybersecurity Suite</span>
            <h2 class="landing-headline">{html.escape(t(lang, 'landing_headline'))}</h2>
            <p class="landing-sub">{html.escape(t(lang, 'landing_sub'))}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    c1, c2, _spacer = st.columns([1.2, 1.2, 2.6])
    if c1.button(f"🔍 {t(lang, 'start_scanning_btn')}", type="primary", use_container_width=True):
        st.session_state.active_page = "message"
        st.rerun()
    if c2.button(f"🖼️ {t(lang, 'scan_screenshot_btn')}", use_container_width=True):
        st.session_state.active_page = "screenshot"
        st.rerun()

    st.markdown(
        f"""
        <div class="card-grid-3">
            <div class="saas-card">
                <div class="saas-card-title">🧠 {html.escape(t(lang, 'feature_1_title'))}</div>
                <p class="saas-card-text">{html.escape(t(lang, 'feature_1_desc'))}</p>
            </div>
            <div class="saas-card">
                <div class="saas-card-title">📸 {html.escape(t(lang, 'feature_2_title'))}</div>
                <p class="saas-card-text">{html.escape(t(lang, 'feature_2_desc'))}</p>
            </div>
            <div class="saas-card">
                <div class="saas-card-title">🇮🇳 {html.escape(t(lang, 'feature_3_title'))}</div>
                <p class="saas-card-text">{html.escape(t(lang, 'feature_3_desc'))}</p>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def _render_message_scanner(config: AppConfig, lang: str) -> None:
    st.markdown(
        f"""
        <div class="section-header">
            <h2 class="section-title">💬 {html.escape(t(lang, 'tab_text'))}</h2>
            <p class="section-sub">{html.escape(t(lang, 'hero_desc'))}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if "message_input" not in st.session_state:
        st.session_state.message_input = ""

    st.caption(t(lang, "sample_label"))
    s1, s2, s3 = st.columns(3)
    if s1.button(t(lang, "sample_kyc"), use_container_width=True):
        st.session_state.message_input = SAMPLE_MESSAGES["kyc"]
    if s2.button(t(lang, "sample_upi"), use_container_width=True):
        st.session_state.message_input = SAMPLE_MESSAGES["upi"]
    if s3.button(t(lang, "sample_safe"), use_container_width=True):
        st.session_state.message_input = SAMPLE_MESSAGES["safe"]

    user_text = st.text_area(
        t(lang, "text_input_label"),
        key="message_input",
        height=155,
        max_chars=config.max_text_length,
        placeholder=t(lang, "text_input_placeholder"),
    )

    if st.button(t(lang, "analyze_btn"), key="analyze_text_btn", type="primary", use_container_width=True):
        if not user_text.strip():
            st.error(t(lang, "empty_text_error"))
        else:
            with st.spinner(t(lang, "analyzing_spinner")):
                res = analyze_message(config=config, language=lang, text=user_text)
            _render_result(res, lang)


def _render_screenshot_scanner(config: AppConfig, lang: str) -> None:
    st.markdown(
        f"""
        <div class="section-header">
            <h2 class="section-title">🖼️ {html.escape(t(lang, 'tab_image'))}</h2>
            <p class="section-sub">{html.escape(t(lang, 'upload_help'))}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    uploaded = st.file_uploader(
        t(lang, "upload_label"),
        type=["png", "jpg", "jpeg", "webp"],
        help=t(lang, "upload_help"),
    )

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
                    <span>📄 <strong>{html.escape(uploaded.name)}</strong> ({meta['size_mb']} MB • {meta['processed_size'][0]}×{meta['processed_size'][1]})</span>
                    <span style="color:#34d399;">● {html.escape(t(lang, 'upload_ready'))}</span>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.image(processed_img, caption=t(lang, "image_caption"), use_container_width=True)
            if st.button(t(lang, "analyze_img_btn"), key="analyze_img_btn", type="primary", use_container_width=True):
                with st.spinner(t(lang, "analyzing_spinner")):
                    res = analyze_message(config=config, language=lang, image=processed_img)
                _render_result(res, lang)
        except ImageValidationError as exc:
            st.error(str(exc))
    else:
        if st.button(t(lang, "analyze_img_btn"), key="analyze_img_empty_btn", type="primary", use_container_width=True):
            st.error(t(lang, "empty_image_error"))


def _render_how_it_works(lang: str) -> None:
    st.markdown(
        f"""
        <div class="section-header">
            <h2 class="section-title">⚙️ {html.escape(t(lang, 'how_title'))}</h2>
            <p class="section-sub">{html.escape(t(lang, 'hero_desc'))}</p>
        </div>
        <div class="card-grid-3">
            <div class="saas-card">
                <div class="saas-card-title">{html.escape(t(lang, 'how_step_1_title'))}</div>
                <p class="saas-card-text">{html.escape(t(lang, 'how_step_1_desc'))}</p>
            </div>
            <div class="saas-card">
                <div class="saas-card-title">{html.escape(t(lang, 'how_step_2_title'))}</div>
                <p class="saas-card-text">{html.escape(t(lang, 'how_step_2_desc'))}</p>
            </div>
            <div class="saas-card">
                <div class="saas-card-title">{html.escape(t(lang, 'how_step_3_title'))}</div>
                <p class="saas-card-text">{html.escape(t(lang, 'how_step_3_desc'))}</p>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def main() -> None:
    _load_css()
    config = get_config()

    if "active_page" not in st.session_state:
        st.session_state.active_page = "home"

    # Top Header + Language Selector
    top_left, top_right = st.columns([3.6, 1.4])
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
            <div class="brand-bar">
                <div class="brand-icon">🛡️</div>
                <div>
                    <div class="brand-title-row">
                        <h1 class="brand-title">{html.escape(t(lang_choice, 'app_title'))}</h1>
                        <span class="team-pill">{html.escape(t(lang_choice, 'team_badge'))}</span>
                    </div>
                    <p class="brand-tagline">{html.escape(t(lang_choice, 'app_tagline'))}</p>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # Clean Navigation Bar
    n1, n2, n3, n4 = st.columns(4)
    nav_items = [
        (n1, "home", f"🏠 {t(lang_choice, 'nav_home')}"),
        (n2, "message", f"💬 {t(lang_choice, 'nav_message')}"),
        (n3, "screenshot", f"🖼️ {t(lang_choice, 'nav_screenshot')}"),
        (n4, "how", f"⚙️ {t(lang_choice, 'nav_how')}"),
    ]
    for col, key, label in nav_items:
        btn_type = "primary" if st.session_state.active_page == key else "secondary"
        if col.button(label, key=f"nav_{key}", type=btn_type, use_container_width=True):
            st.session_state.active_page = key
            st.rerun()

    # Active View
    page = st.session_state.active_page
    if page == "home":
        _render_home(lang_choice)
    elif page == "message":
        _render_message_scanner(config, lang_choice)
    elif page == "screenshot":
        _render_screenshot_scanner(config, lang_choice)
    else:
        _render_how_it_works(lang_choice)

    # Footer with Team SynapTri & 1930 Helpline
    st.markdown(
        f"""
        <div class="app-footer">
            <div class="footer-helpline">
                <div><strong>🚨 {html.escape(t(lang_choice, 'helpline_title'))}:</strong> Call <strong>1930</strong></div>
                <div class="footer-links">
                    <a href="https://cybercrime.gov.in" target="_blank">cybercrime.gov.in</a> &nbsp;|&nbsp;
                    <a href="https://sancharsaathi.gov.in/sfc/" target="_blank">Chakshu (Sanchar Saathi)</a>
                </div>
            </div>
            <div style="color:#94a3b8; font-size:0.84rem;">{html.escape(t(lang_choice, 'footer_credit'))}</div>
            <p class="disclaimer-text">{html.escape(t(lang_choice, 'disclaimer'))}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


if __name__ == "__main__":
    main()
