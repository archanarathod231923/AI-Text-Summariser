
import streamlit as st
from summarizer import summarize_text

# Page Configuration
st.set_page_config(
    page_title="AI Text Summariser",
    page_icon="📝",
    layout="centered"
)

# Main Heading
st.title("📝 AI Text Summariser")
st.write("Summarize your long text using Google Gemini AI.")

st.divider()

# Text Input
text = st.text_area(
    "Enter your text here:",
    height=250,
    placeholder="Paste your paragraph or article here..."
)

# Word and Character Counter
word_count = len(text.split())
character_count = len(text)

col1, col2 = st.columns(2)

with col1:
    st.metric("Total Words", word_count)

with col2:
    st.metric("Total Characters", character_count)

st.divider()

# Summarize Button
if st.button("✨ Summarize Text", use_container_width=True):

    if text.strip():

        with st.spinner("Generating summary..."):

            try:
                summary = summarize_text(text)

                st.subheader("📄 Generated Summary")

                st.success("Summary generated successfully!")

                st.text_area(
                    "Your Summary:",
                    value=summary,
                    height=200
                )

            except Exception as e:
                st.error(f"Error: {e}")

    else:
        st.warning("Please enter some text first.")

# Clear Text Button
if st.button("🗑️ Clear Text", use_container_width=True):
    st.rerun()
