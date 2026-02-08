import io
import re
import streamlit as st

try:
    from PyPDF2 import PdfReader
except Exception:
    PdfReader = None

st.set_page_config(page_title="AI Study Assistant", page_icon="📚", layout="wide")

st.title("📚 AI Study Assistant")
st.write("Upload notes or paste text to get a summary and quiz questions.")

# Input options
col1, col2 = st.columns(2)
with col1:
    uploaded_file = st.file_uploader("Upload PDF notes (optional)", type=["pdf"])
with col2:
    pasted_text = st.text_area("Or paste your notes here", height=200)

text = ""

if uploaded_file is not None and PdfReader is not None:
    reader = PdfReader(uploaded_file)
    pages = [p.extract_text() or "" for p in reader.pages]
    text = "\n".join(pages)

if pasted_text.strip():
    text = pasted_text

# Simple summarizer: extract key sentences

def summarize(text, n=5):
    sentences = re.split(r"(?<=[.!?])\s+", text.strip())
    sentences = [s for s in sentences if len(s.split()) > 5]
    return "\n".join(sentences[:n]) if sentences else "(Not enough text to summarize)"

# Simple quiz generator

def generate_quiz(text, n=5):
    sentences = re.split(r"(?<=[.!?])\s+", text.strip())
    sentences = [s for s in sentences if len(s.split()) > 8]
    questions = []
    for s in sentences[:n]:
        q = re.sub(r"\b(is|are|was|were|has|have|had)\b", "____", s, flags=re.IGNORECASE)
        questions.append(f"Fill in the blank: {q}")
    return questions if questions else ["Not enough text to generate questions."]

if st.button("Generate Summary + Quiz"):
    if not text.strip():
        st.warning("Please upload a PDF or paste notes.")
    else:
        st.subheader("Summary")
        st.write(summarize(text))

        st.subheader("Quiz Questions")
        for i, q in enumerate(generate_quiz(text), 1):
            st.write(f"{i}. {q}")

st.caption("Basic summarizer/quiz generator. Can be upgraded to LLM later.")
