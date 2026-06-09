import streamlit as st
import time
from pipeline import run_research_pipeline

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Research Agent",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=Space+Mono:wght@400;700&display=swap');

/* ── Base ── */
html, body, [class*="css"] {
    font-family: 'Space Grotesk', sans-serif;
}

.stApp {
    background-color: #0c0e14;
    color: #e8eaf0;
}

/* ── Hide Streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding-top: 2rem; padding-bottom: 4rem; max-width: 900px; }

/* ── Hero ── */
.hero {
    text-align: center;
    padding: 3rem 0 2rem;
}
.hero-label {
    font-family: 'Space Mono', monospace;
    font-size: 0.7rem;
    letter-spacing: 0.25em;
    color: #6ee7b7;
    text-transform: uppercase;
    margin-bottom: 0.75rem;
}
.hero-title {
    font-size: 3rem;
    font-weight: 700;
    line-height: 1.1;
    color: #f0f2ff;
    margin: 0;
}
.hero-title span {
    color: #6ee7b7;
}
.hero-sub {
    margin-top: 0.75rem;
    font-size: 1rem;
    color: #7b8299;
    font-weight: 400;
}

/* ── Input row ── */
.stTextInput > div > div > input {
    background: #161922 !important;
    border: 1.5px solid #272c3a !important;
    border-radius: 10px !important;
    color: #e8eaf0 !important;
    font-family: 'Space Grotesk', sans-serif !important;
    font-size: 1rem !important;
    padding: 0.75rem 1rem !important;
    transition: border-color 0.2s;
}
.stTextInput > div > div > input:focus {
    border-color: #6ee7b7 !important;
    box-shadow: 0 0 0 3px rgba(110,231,183,0.12) !important;
}
.stTextInput > div > div > input::placeholder { color: #4a5168 !important; }

/* ── Button ── */
.stButton > button {
    background: #6ee7b7 !important;
    color: #0c0e14 !important;
    font-family: 'Space Grotesk', sans-serif !important;
    font-weight: 600 !important;
    font-size: 0.95rem !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.7rem 2rem !important;
    cursor: pointer;
    transition: background 0.2s, transform 0.1s;
    width: 100%;
}
.stButton > button:hover {
    background: #34d399 !important;
    transform: translateY(-1px);
}
.stButton > button:active { transform: translateY(0); }

/* ── Pipeline stage cards ── */
.stage-card {
    background: #161922;
    border: 1.5px solid #272c3a;
    border-radius: 14px;
    padding: 1.25rem 1.5rem;
    margin-bottom: 1rem;
    position: relative;
    transition: border-color 0.3s;
}
.stage-card.active  { border-color: #6ee7b7; }
.stage-card.done    { border-color: #3b82f6; }
.stage-card.waiting { opacity: 0.45; }

.stage-header {
    display: flex;
    align-items: center;
    gap: 0.75rem;
    margin-bottom: 0.25rem;
}
.stage-icon {
    font-size: 1.2rem;
    width: 2rem;
    text-align: center;
}
.stage-name {
    font-family: 'Space Mono', monospace;
    font-size: 0.75rem;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: #9ca3c4;
}
.stage-status {
    margin-left: auto;
    font-family: 'Space Mono', monospace;
    font-size: 0.65rem;
    letter-spacing: 0.08em;
    text-transform: uppercase;
}
.stage-status.running { color: #6ee7b7; }
.stage-status.done    { color: #3b82f6; }
.stage-status.waiting { color: #4a5168; }

/* ── Result sections ── */
.result-section {
    background: #161922;
    border: 1.5px solid #272c3a;
    border-radius: 14px;
    padding: 1.5rem;
    margin-bottom: 1.25rem;
}
.result-label {
    font-family: 'Space Mono', monospace;
    font-size: 0.65rem;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    color: #6ee7b7;
    margin-bottom: 0.75rem;
}
.result-body {
    font-size: 0.95rem;
    line-height: 1.75;
    color: #c9cde0;
    white-space: pre-wrap;
    word-break: break-word;
}

/* ── Report box ── */
.report-box {
    background: #0f1520;
    border: 1.5px solid #3b82f6;
    border-radius: 14px;
    padding: 2rem;
    margin-bottom: 1.25rem;
}
.report-label {
    font-family: 'Space Mono', monospace;
    font-size: 0.65rem;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    color: #3b82f6;
    margin-bottom: 1rem;
}

/* ── Feedback / critic box ── */
.critic-box {
    background: #140f20;
    border: 1.5px solid #a78bfa;
    border-radius: 14px;
    padding: 1.5rem;
    margin-bottom: 1.25rem;
}
.critic-label {
    font-family: 'Space Mono', monospace;
    font-size: 0.65rem;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    color: #a78bfa;
    margin-bottom: 0.75rem;
}

/* ── Divider ── */
.divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, #272c3a 30%, #272c3a 70%, transparent);
    margin: 2rem 0;
}

/* ── Error box ── */
.error-box {
    background: #1a0f0f;
    border: 1.5px solid #ef4444;
    border-radius: 14px;
    padding: 1.25rem 1.5rem;
    color: #fca5a5;
    font-size: 0.9rem;
    line-height: 1.6;
}
</style>
""", unsafe_allow_html=True)


# ── Hero ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-label">Multi-Agent System</div>
    <h1 class="hero-title">Research <span>Intelligence</span></h1>
    <p class="hero-sub">Search · Scrape · Write · Critique — fully automated</p>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

# ── Input ─────────────────────────────────────────────────────────────────────
col1, col2 = st.columns([4, 1])
with col1:
    topic = st.text_input(
        "topic",
        placeholder="e.g.  Advances in quantum computing 2025",
        label_visibility="collapsed",
    )
with col2:
    run_btn = st.button("Run Research", use_container_width=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── Pipeline stages definition ────────────────────────────────────────────────
STAGES = [
    ("🔍", "Search Agent",  "Finding recent, reliable sources"),
    ("📄", "Reader Agent",  "Scraping the most relevant URL"),
    ("✍️",  "Writer",       "Drafting the research report"),
    ("🧠", "Critic",        "Reviewing and scoring the report"),
]

def render_stages(active_idx: int, done_up_to: int):
    for i, (icon, name, desc) in enumerate(STAGES):
        if i < done_up_to:
            cls, status_cls, status_txt = "done", "done", "✓ done"
        elif i == active_idx:
            cls, status_cls, status_txt = "active", "running", "● running"
        else:
            cls, status_cls, status_txt = "waiting", "waiting", "waiting"

        st.markdown(f"""
        <div class="stage-card {cls}">
            <div class="stage-header">
                <span class="stage-icon">{icon}</span>
                <span class="stage-name">{name}</span>
                <span class="stage-status {status_cls}">{status_txt}</span>
            </div>
            <div style="font-size:0.82rem;color:#4a5168;margin-left:2.75rem;">{desc}</div>
        </div>
        """, unsafe_allow_html=True)


# ── Run pipeline ──────────────────────────────────────────────────────────────
if run_btn:
    if not topic.strip():
        st.markdown('<div class="error-box">⚠️ Please enter a research topic before running.</div>', unsafe_allow_html=True)
        st.stop()

    stage_placeholder = st.empty()
    result_placeholder = st.empty()

    try:
        # ── Stage 0: Search ──
        with stage_placeholder.container():
            render_stages(active_idx=0, done_up_to=0)

        from agents import build_search_agent, build_reader_agent, writer_chain, critic_chain

        state = {}
        search_agent = build_search_agent()
        search_result = search_agent.invoke({
            "messages": [("user", f"Find recent and reliable information about {topic}")]
        })
        state["search_result"] = search_result["messages"][-1].content

        # ── Stage 1: Reader ──
        with stage_placeholder.container():
            render_stages(active_idx=1, done_up_to=1)

        reader_agent = build_reader_agent()
        reader_result = reader_agent.invoke({
            "messages": [("user",
                f"Based on the following search results about '{topic}',"
                f"pick the most relevant URL and scrape it for deeper content.\n\n"
                f"Search results:\n{state['search_result'][:800]}")]
        })
        state["scraped_content"] = reader_result["messages"][-1].content

        # ── Stage 2: Writer ──
        with stage_placeholder.container():
            render_stages(active_idx=2, done_up_to=2)

        research_combined = (
            f"SEARCH RESULTS: {state['search_result']}\n\n"
            f"SCRAPED RESULTS: {state['scraped_content']}"
        )
        state["report"] = writer_chain.invoke({
            "topic": topic,
            "research": research_combined
        })

        # ── Stage 3: Critic ──
        with stage_placeholder.container():
            render_stages(active_idx=3, done_up_to=3)

        state["feedback"] = critic_chain.invoke({"report": state["report"]})

        # ── All done ──
        with stage_placeholder.container():
            render_stages(active_idx=-1, done_up_to=4)

        # ── Results ──────────────────────────────────────────────────────────
        with result_placeholder.container():
            st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

            # Search results (collapsed by default — verbose)
            with st.expander("🔍 Search Results", expanded=False):
                st.markdown(f"""
                <div class="result-section" style="margin:0;border:none;padding:0;">
                    <div class="result-body">{state['search_result']}</div>
                </div>""", unsafe_allow_html=True)

            # Scraped content (collapsed)
            with st.expander("📄 Scraped Content", expanded=False):
                st.markdown(f"""
                <div class="result-section" style="margin:0;border:none;padding:0;">
                    <div class="result-body">{state['scraped_content']}</div>
                </div>""", unsafe_allow_html=True)

            # Report — prominent
            st.markdown(f"""
            <div class="report-box">
                <div class="report-label">✍️ &nbsp; Research Report</div>
                <div class="result-body" style="color:#dde1f5;">{state['report']}</div>
            </div>""", unsafe_allow_html=True)

            # Critic feedback
            st.markdown(f"""
            <div class="critic-box">
                <div class="critic-label">🧠 &nbsp; Critic Feedback</div>
                <div class="result-body" style="color:#c4b5fd;">{state['feedback']}</div>
            </div>""", unsafe_allow_html=True)

            # Download buttons
            dl_col1, dl_col2 = st.columns(2)
            with dl_col1:
                st.download_button(
                    "⬇ Download Report (.txt)",
                    data=state["report"],
                    file_name=f"report_{topic[:30].replace(' ','_')}.txt",
                    mime="text/plain",
                    use_container_width=True,
                )
            with dl_col2:
                combined_export = (
                    f"TOPIC: {topic}\n\n"
                    f"{'='*60}\nSEARCH RESULTS\n{'='*60}\n{state['search_result']}\n\n"
                    f"{'='*60}\nSCRAPED CONTENT\n{'='*60}\n{state['scraped_content']}\n\n"
                    f"{'='*60}\nREPORT\n{'='*60}\n{state['report']}\n\n"
                    f"{'='*60}\nCRITIC FEEDBACK\n{'='*60}\n{state['feedback']}"
                )
                st.download_button(
                    "⬇ Download Full Output (.txt)",
                    data=combined_export,
                    file_name=f"full_research_{topic[:30].replace(' ','_')}.txt",
                    mime="text/plain",
                    use_container_width=True,
                )

    except Exception as e:
        with result_placeholder.container():
            st.markdown(f'<div class="error-box">❌ Pipeline error: {e}</div>', unsafe_allow_html=True)