
import streamlit as st
from summarizer import summarize_text

# ---------------- PAGE CONFIGURATION ----------------
st.set_page_config(
    page_title="Midnight AI | Text Summariser",
    page_icon="✨",
    layout="wide"
)

# ---------------- SESSION STATE ----------------
if "input_text" not in st.session_state:
    st.session_state.input_text = ""

if "summary" not in st.session_state:
    st.session_state.summary = ""

def clear_app():
    st.session_state.input_text = ""
    st.session_state.summary = ""

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0b0b18, #14132b, #101629);
    color: #f5f5ff;
}

.block-container {
    max-width: 1050px;
    padding-top: 2.5rem;
    padding-bottom: 3rem;
}

.hero {
    text-align: center;
    padding: 35px 20px 25px;
    border: 1px solid rgba(160, 130, 255, 0.2);
    border-radius: 22px;
    background: linear-gradient(120deg,
        rgba(105, 70, 210, 0.18),
        rgba(35, 110, 190, 0.12));
    margin-bottom: 28px;
}

.hero h1 {
    font-size: 42px;
    font-weight: 800;
    background: linear-gradient(90deg, #c7a6ff, #7dd3fc);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero p {
    color: #aaa9c5;
    font-size: 17px;
}

.section-title {
    font-size: 22px;
    font-weight: 700;
    margin-bottom: 12px;
    color: #e7ddff;
}

div[data-testid="stMetric"] {
    background: rgba(125, 100, 220, 0.12);
    border: 1px solid rgba(170, 145, 255, 0.2);
    padding: 17px;
    border-radius: 14px;
}

div[data-testid="stMetricValue"] {
    color: #c5a8ff;
}

.stTextArea textarea {
    background-color: #191a30 !important;
    color: #ffffff !important;
    border: 1px solid #51447e !important;
    border-radius: 14px !important;
    font-size: 15px !important;
}

.stButton button {
    border-radius: 12px;
    min-height: 46px;
    font-weight: 650;
    border: 1px solid #7661bd;
    transition: 0.2s ease;
}

.stButton button:hover {
    border-color: #b99aff;
    color: #d9c8ff;
}

.summary-card {
    background: linear-gradient(135deg,
        rgba(112, 76, 190, 0.18),
        rgba(40, 110, 170, 0.12));
    border: 1px solid rgba(180, 150, 255, 0.3);
    padding: 24px;
    border-radius: 18px;
    margin-top: 12px;
    line-height: 1.8;
}

.footer {
    text-align: center;
    color: #8887a5;
    font-size: 13px;
    padding: 30px 0 5px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HERO SECTION ----------------
st.markdown("""
<div class="hero">
    <h1>✨ Midnight AI Studio</h1>
    <p>Turn lengthy content into clear, meaningful summaries.</p>
    <p>Powered by Google Gemini AI</p>
</div>
""", unsafe_allow_html=True)

# ---------------- INPUT SECTION ----------------
st.markdown('<div class="section-title">📝 Your Content</div>',
            unsafe_allow_html=True)

text = st.text_area(
    "Paste your text below",
    key="input_text",
    height=230,
    placeholder="Paste an article, paragraph, notes or any long text here..."
)

# ---------------- LIVE STATISTICS ----------------
word_count = len(text.split())
character_count = len(text)
reading_time = round(word_count / 200, 1)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("📝 Total Words", word_count)

with col2:
    st.metric("🔤 Characters", character_count)

with col3:
    st.metric("⏱️ Reading Time", f"{reading_time} min")

st.write("")

# ---------------- ACTION BUTTONS ----------------
col1, col2 = st.columns([3, 1])

with col1:
    summarize_button = st.button(
        "✨ Generate Summary",
        type="primary",
        use_container_width=True
    )

with col2:
    st.button(
        "🗑️ Clear All",
        on_click=clear_app,
        use_container_width=True
    )

# ---------------- SUMMARIZATION ----------------
if summarize_button:

    if text.strip():

        with st.spinner("✨ Gemini AI is reading your content..."):

            try:
                st.session_state.summary = summarize_text(text)

            except Exception as e:
                st.session_state.summary = ""
                st.error(f"Something went wrong: {e}")

    else:
        st.warning("Please enter some text before generating a summary.")

# ---------------- OUTPUT SECTION ----------------
if st.session_state.summary:

    st.divider()

    st.markdown("""
    <div class="section-title">
        📄 Your AI Generated Summary
    </div>
    """, unsafe_allow_html=True)

    st.success("Your summary is ready!")

    with st.container(border=True):
        st.markdown(st.session_state.summary)

    st.caption("Tip: Use the select and copy feature to save your summary.")

# ---------------- FOOTER ----------------
st.markdown("""
<div class="footer">
    Made with ❤️ using Python, Streamlit and Google Gemini AI
</div>
""", unsafe_allow_html=True)
