import streamlit as st
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from app.generator import generate_content

st.set_page_config(page_title="AI Content Generator", page_icon="✍️", layout="wide")
st.title("✍️ AI Content Generator")
st.caption("Research → Outline → Draft → Refine → Score — all automated.")

# ── SIDEBAR: All input controls ──────────────────────────────────────────────
with st.sidebar:
    st.header("⚙️ Settings")

    topic = st.text_area(
        "📝 Topic *",
        placeholder="e.g. How AI is changing healthcare in 2025",
        height=80,
        help="Be specific for better results.",
    )

    content_type = st.selectbox(
        "📄 Content Type",
        ["Blog", "LinkedIn", "Twitter Thread", "Email Newsletter"],
        help="Blog = long paragraphs. LinkedIn = short + CTA.",
    )

    tone = st.selectbox(
        "🎭 Tone", ["Professional", "Casual", "Humorous", "Inspirational", "Formal"]
    )

    audience = st.selectbox(
        "👥 Audience", ["General", "Developers", "Executives", "Students", "Marketers"]
    )

    word_count = st.slider(
        "📏 Word Count", 200, 1500, 600, 50, help="LinkedIn: 200-400. Blog: 600-1200."
    )

    keywords = st.text_input(
        "🔑 SEO Keywords",
        placeholder="AI, machine learning, healthcare",
        help="Comma-separated. Woven naturally into content.",
    )

    language = st.selectbox("🌍 Language", ["English", "Hindi", "Hinglish"])

    st.divider()
    go = st.button("🚀 Generate", use_container_width=True, type="primary")

# ── TABS ─────────────────────────────────────────────────────────────────────
t1, t2, t3, t4 = st.tabs(["✍️ Content", "📊 Scores", "🔍 Research", "🕐 History"])

# ── GENERATE ─────────────────────────────────────────────────────────────────
if go:
    if not topic.strip():
        st.error("⚠️ Please enter a topic first!")
    else:
        with st.spinner("Generating... (45-90 seconds)"):
            try:
                result = generate_content(
                    topic=topic,
                    content_type=content_type,
                    tone=tone,
                    word_count=word_count,
                    audience=audience,
                    keywords=keywords,
                    language=language,
                )
                # session_state keeps result when user clicks tabs
                st.session_state["result"] = result
                st.success(f"✅ Generated {len(result['content'].split())} words!")
            except Exception as e:
                st.error(f"Error: {e}")

# ── TAB 1: CONTENT ───────────────────────────────────────────────────────────
with t1:
    if "result" in st.session_state:
        r = st.session_state["result"]
        edited = st.text_area("Generated Content (editable)", r["content"], height=500)
        c1, c2, c3 = st.columns(3)
        c1.download_button("⬇️ .txt", edited, f"{topic[:20]}.txt")
        c2.download_button("⬇️ .md", edited, f"{topic[:20]}.md")
        c3.metric("Words", len(edited.split()))
        with st.expander("📋 View Outline"):
            st.text(r["outline"])
    else:
        st.info("Enter a topic in the sidebar and click Generate.")

# ── TAB 2: SCORES ────────────────────────────────────────────────────────────
with t2:
    if "result" in st.session_state:
        sc = st.session_state["result"]["scores"]
        a, b, c, d = st.columns(4)
        a.metric("🎭 Tone", f"{sc.get('tone_score', '?')}/10")
        b.metric("🎯 Relevance", f"{sc.get('relevance_score', '?')}/10")
        c.metric("🔑 Keywords", f"{sc.get('keyword_score', '?')}/10")
        d.metric("⭐ Overall", f"{sc.get('overall_score', '?')}/10")
        e, f_col = st.columns(2)
        e.metric("📖 Reading Ease", sc.get("reading_ease", "?"))
        f_col.metric("📝 Actual Words", sc.get("word_count_actual", "?"))
        if sc.get("tip"):
            st.info(f"💡 {sc['tip']}")
    else:
        st.info("Generate content first.")

# ── TAB 3: RESEARCH ──────────────────────────────────────────────────────────
with t3:
    if "result" in st.session_state:
        st.subheader("Web Research Used")
        st.text(st.session_state["result"]["research"])
    else:
        st.info("Generate content first.")

# ── TAB 4: HISTORY ───────────────────────────────────────────────────────────
with t4:
    st.subheader("Previously Generated Content")
    if os.path.exists("history"):
        files = sorted(os.listdir("history"), reverse=True)[:10]
        for fn in files:
            if fn.endswith(".json"):
                with open(f"history/{fn}") as fh:
                    h = json.load(fh)
                m = h.get("metadata", {})
                label = f"{m.get('topic', '?')} — {m.get('content_type', '?')} — {m.get('timestamp', '')[:10]}"
                with st.expander(label):
                    st.write(h["content"][:400] + "...")
    else:
        st.info("No history yet. Generate content first!")
