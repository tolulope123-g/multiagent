import html
from datetime import datetime

import streamlit as st

from src.pipeline.pipeline import run_research_pipeline


st.set_page_config(
    page_title="Nexus AI Research",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded",
)


st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@700;800&display=swap');

    :html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
    .stApp {
        background:
            radial-gradient(circle at 85% 5%, rgba(99, 102, 241, .12), transparent 24rem),
            radial-gradient(circle at 5% 40%, rgba(16, 185, 129, .08), transparent 22rem),
            #f7f8fc;
    }
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #111827 0%, #1e293b 100%);
        border-right: 1px solid rgba(255,255,255,.06);
    }
    [data-testid="stSidebar"] * { color: #f8fafc; }
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p { color: #cbd5e1; }
    [data-testid="stSidebar"] hr { border-color: rgba(255,255,255,.10); }

    .block-container { padding-top: 2.1rem; padding-bottom: 3rem; max-width: 1180px; }
    h1, h2, h3 { font-family: 'Manrope', sans-serif !important; color: #111827; }

    .hero {
        position: relative;
        overflow: hidden;
        padding: 2.2rem 2.4rem;
        border-radius: 24px;
        color: white;
        background: linear-gradient(125deg, #4f46e5 0%, #7c3aed 58%, #9333ea 100%);
        box-shadow: 0 18px 50px rgba(79,70,229,.20);
        margin-bottom: 1.25rem;
    }
    .hero::after {
        content: ''; position: absolute; width: 250px; height: 250px; border-radius: 50%;
        right: -70px; top: -150px; background: rgba(255,255,255,.12);
        box-shadow: 80px 130px 0 rgba(255,255,255,.05);
    }
    .hero-title { font-family: 'Manrope', sans-serif; font-size: 2.25rem; font-weight: 800; letter-spacing: -.04em; margin-bottom: .35rem; }
    .hero-subtitle { color: #e0e7ff; max-width: 680px; font-size: 1rem; line-height: 1.6; }

    .search-card, .result-card, .metric-card {
        background: rgba(255,255,255,.92);
        border: 1px solid #e8eaf2;
        border-radius: 18px;
        box-shadow: 0 8px 30px rgba(15,23,42,.06);
    }
    .search-card { padding: 1.35rem 1.35rem .7rem 1.35rem; }
    .result-card { padding: 1.6rem; }
    .metric-card { padding: 1rem; text-align: center; }
    .metric-value { font: 800 1.45rem 'Manrope', sans-serif; color: #4f46e5; }
    .metric-label { color: #64748b; font-size: .78rem; text-transform: uppercase; letter-spacing: .08em; }

    .stTextInput input, .stTextArea textarea {
        border-radius: 12px !important;
        border: 1px solid #dfe3ef !important;
        background: #fff !important;
        color: #111827 !important;
    }
    .stTextInput input:focus, .stTextArea textarea:focus {
        border-color: #7c3aed !important;
        box-shadow: 0 0 0 3px rgba(124,58,237,.10) !important;
    }
    .stButton > button, [data-testid="stFormSubmitButton"] button {
        border-radius: 12px !important;
        border: 1px solid #dfe3ef !important;
        font-weight: 700 !important;
        min-height: 42px;
        transition: all .18s ease;
    }
    [data-testid="stFormSubmitButton"] button {
        background: linear-gradient(135deg, #4f46e5, #7c3aed) !important;
        color: white !important;
        border: none !important;
        box-shadow: 0 10px 24px rgba(79,70,229,.18);
    }
    [data-testid="stFormSubmitButton"] button:hover { transform: translateY(-1px); box-shadow: 0 13px 28px rgba(79,70,229,.24); }

    .chip {
        display: inline-block; padding: .36rem .68rem; margin: .18rem;
        border-radius: 999px; background: #eef2ff; color: #4f46e5;
        font-size: .78rem; font-weight: 700;
    }
    .status-dot {
        display:inline-block; width:.55rem; height:.55rem; border-radius:50%;
        background:#10b981; margin-right:.45rem; box-shadow:0 0 0 4px rgba(16,185,129,.12);
    }
    [data-testid="stTabs"] [data-baseweb="tab-list"] { gap: 8px; }
    [data-testid="stTabs"] [data-baseweb="tab"] {
        height: 48px; border-radius: 10px; padding: 0 18px; background: #f1f3f8;
        color: #64748b;
    }
    [data-testid="stTabs"] [aria-selected="true"] { background: #eef2ff; color: #4f46e5; }
    </style>
    """,
    unsafe_allow_html=True,
)


if "history" not in st.session_state:
    st.session_state.history = []
if "latest" not in st.session_state:
    st.session_state.latest = None


with st.sidebar:
    st.markdown("### ✦ Nexus AI")
    st.caption("Intelligent Research Workspace")
    st.markdown("---")

    st.markdown("**Research engine**")
    st.markdown('<span class="status-dot"></span>Agents online', unsafe_allow_html=True)

    depth = st.selectbox("Research depth", ["Standard", "Comprehensive", "Fast scan"])
    tone = st.selectbox("Report tone", ["Professional", "Academic", "Executive", "Explainer"])

    st.markdown("<br>**Recent research**", unsafe_allow_html=True)
    if not st.session_state.history:
        st.caption("Your completed reports will appear here.")
    else:
        for item in reversed(st.session_state.history[-6:]):
            if st.button(item["topic"][:34] + ("…" if len(item["topic"]) > 34 else ""), key=f"history_{item['id']}", use_container_width=True):
                st.session_state.latest = item["state"]

    st.markdown("---")
    if st.button("Clear workspace", use_container_width=True):
        st.session_state.history = []
        st.session_state.latest = None
        st.rerun()


st.markdown(
    """
    <div class="hero">
      <div class="hero-title">Research beyond the obvious.</div>
      <div class="hero-subtitle">Search, analyze, synthesize, and challenge your topic with a coordinated team of AI research agents.</div>
    </div>
    """,
    unsafe_allow_html=True,
)


examples = [
    "The future of quantum computing",
    "Impact of artificial intelligence on healthcare",
    "Best strategies for remote team productivity",
]

st.markdown('<div class="search-card">', unsafe_allow_html=True)
with st.form("research_form", clear_on_submit=False):
    topic = st.text_input(
        "What would you like to explore?",
        placeholder="Try: Emerging trends in renewable energy",
        label_visibility="visible",
    )
    submitted = st.form_submit_button("Generate research report", use_container_width=True)
st.markdown('</div>', unsafe_allow_html=True)

st.markdown("<div style='margin:.85rem 0 .45rem'><span style='font-size:.78rem;font-weight:700;color:#64748b'>POPULAR STARTING POINTS</span></div>", unsafe_allow_html=True)
example_cols = st.columns(3)
for col, example in zip(example_cols, examples):
    with col:
        if st.button(example, key=f"example_{example}", use_container_width=True):
            topic = example
            submitted = True


if submitted:
    topic = topic.strip()
    if not topic:
        st.warning("Enter a research topic to begin.")
    else:
        try:
            with st.status("Orchestrating your research team…", expanded=True) as status:
                st.write("① Searching for recent, reliable sources")
                state = run_research_pipeline(topic)
                st.write("② Reading the strongest source in depth")
                st.write("③ Synthesizing findings into a structured report")
                st.write("④ Running a critical quality review")
                status.update(label="Research complete", state="complete", expanded=False)

            st.session_state.latest = state
            st.session_state.history.append(
                {
                    "id": datetime.now().strftime("%H%M%S%f"),
                    "topic": topic,
                    "state": state,
                }
            )
        except Exception as exc:
            st.error("The research pipeline could not complete. Check your API keys and connection, then try again.")
            with st.expander("Technical details"):
                st.code(str(exc))


state = st.session_state.latest
if state:
    report = str(state.get("report", "No report was generated."))
    search_results = str(state.get("search_results", "No search results available."))
    scraped_content = str(state.get("scraped_content", "No scraped content available."))
    feedback = str(state.get("feedback", "No critique was generated."))

    st.markdown("<br>", unsafe_allow_html=True)
    m1, m2, m3 = st.columns(3)
    with m1:
        st.markdown('<div class="metric-card"><div class="metric-value">4</div><div class="metric-label">AI agents</div></div>', unsafe_allow_html=True)
    with m2:
        st.markdown('<div class="metric-card"><div class="metric-value">Live</div><div class="metric-label">Web sources</div></div>', unsafe_allow_html=True)
    with m3:
        word_count = len(report.split())
        st.markdown(f'<div class="metric-card"><div class="metric-value">{word_count:,}</div><div class="metric-label">Report words</div></div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    tab_report, tab_sources, tab_critique = st.tabs(["📄 Research report", "🌐 Sources & evidence", "🎯 Quality review"])

    with tab_report:
        st.markdown('<div class="result-card">', unsafe_allow_html=True)
        st.markdown(report)
        st.markdown('</div>', unsafe_allow_html=True)
        c1, c2 = st.columns([1, 1])
        with c1:
            st.download_button(
                "Download report",
                data=report,
                file_name="nexus_research_report.md",
                mime="text/markdown",
                use_container_width=True,
            )
        with c2:
            if st.button("Copy topic to clipboard", use_container_width=True):
                st.toast("Use your browser to copy text from the report.")

    with tab_sources:
        st.markdown('<div class="result-card">', unsafe_allow_html=True)
        st.subheader("Search evidence")
        st.text(search_results)
        st.subheader("Deep source extract")
        st.text(scraped_content)
        st.markdown('</div>', unsafe_allow_html=True)

    with tab_critique:
        st.markdown('<div class="result-card">', unsafe_allow_html=True)
        st.markdown(feedback)
        st.markdown('</div>', unsafe_allow_html=True)
