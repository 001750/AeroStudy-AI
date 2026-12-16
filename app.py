import os
import streamlit as st
from pypdf import PdfReader
from google import genai
from google.genai import types

st.set_page_config(page_title="AeroStudy AI", page_icon="✈️", layout="wide")
st.title("✈️ AeroStudy AI")
st.caption("An AI-powered study assistant for Aeronautical Engineering students")

st.warning("Educational support only. Verify equations, units, and engineering facts against trusted course materials.")

def get_key():
    try:
        return st.secrets["GEMINI_API_KEY"]
    except Exception:
        return os.getenv("GEMINI_API_KEY")

def extract_pdf(file):
    reader = PdfReader(file)
    return "\n\n".join(
        f"[Page {i}]\n{page.extract_text() or ''}"
        for i, page in enumerate(reader.pages, start=1)
    ).strip()

def generate(prompt,text):
    key = get_key()
    if not key:
        st.error("Gemini API key is missing. Add GEMINI_API_KEY to .streamlit/secrets.toml.")
        return None
    client = genai.Client(api_key=key)
    model = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")    
    response = client.models.generate_content(
        model=model,
        contents=f"STUDENT REQUEST:\n{prompt}\n\nUPLOADED DOCUMENT:\n{text[:45000]}",
        config=types.GenerateContentConfig(
            system_instruction=(
                "You are AeroStudy AI, an assistant for aeronautical engineering students. "
                "Use only the uploaded document as the factual source. If the answer is not "
                "supported by it, say that it was not found in the uploaded document. "
                "Do not invent equations, values, citations, or page references."
            ),
            temperature=0.2,
        ),
    )
    return response.text or "No text response was returned."

uploaded = st.file_uploader("Upload a text-based engineering PDF", type=["pdf"])
if not uploaded:
    st.markdown("### How to begin\nUpload your Gas Dynamics, Aircraft Propulsion, Aircraft Design, or other engineering notes.")
    st.stop()

try:
    document = extract_pdf(uploaded)
except Exception as error:
    st.error(f"PDF reading failed: {error}")
    st.stop()

if not document:
    st.error("No selectable text was found. This starter version does not include OCR for scanned PDFs.")
    st.stop()

st.success(f"PDF loaded: approximately {len(document):,} characters extracted.")
with st.expander("Preview extracted text"):
    st.text(document[:3500])

tab_summary, tab_ask, tab_quiz, tab_cards, tab_explain = st.tabs(
    ["Study Notes", "Ask Your PDF", "MCQ Quiz", "Flashcards", "Simple Explanation"]
)
with tab_summary:
    length = st.selectbox("Summary length", ["Short", "Medium", "Detailed"])
    if st.button("Generate study notes"):
        with st.spinner("Generating notes..."):
            result = generate(f"Create {length.lower()} revision notes with headings and bullet points. Preserve technical terms and equations.", document)
        if result: st.markdown(result)
with tab_ask:
    question = st.text_input("Ask a question about your uploaded notes")
    if st.button("Get answer"):
        if question.strip():
            with st.spinner("Reading your notes..."):
                result = generate(f"Answer this question using only the document: {question}", document)
            if result: st.markdown(result)
        else:
            st.info("Enter a question first.")
with tab_quiz:
    n = st.slider("Number of MCQs", 3, 10, 5)
    level = st.selectbox("Difficulty", ["Beginner", "Intermediate", "Advanced"])
    if st.button("Create quiz"):
        with st.spinner("Creating quiz..."):
            result = generate(f"Create {n} {level.lower()} MCQs. Give four options, correct answer, and brief explanation. Use only the document.", document)
        if result: st.markdown(result)
with tab_cards:
    n = st.slider("Number of flashcards", 3, 15, 5)
    if st.button("Create flashcards"):
        with st.spinner("Creating flashcards..."):
            result = generate(f"Create {n} revision flashcards. Format each as Question and Answer. Use only the document.", document)
        if result: st.markdown(result)
with tab_explain:
    concept = st.text_input("Concept to explain", placeholder="Example: normal shock wave")
    audience = st.selectbox("Explanation level", ["Beginner", "First-year engineering student", "Aeronautical engineering student"])
    if st.button("Explain concept"):
        if concept.strip():
            with st.spinner("Preparing explanation..."):
                result = generate(f"Explain {concept} for a {audience}. Use simple language and only document-supported facts.", document)
            if result: st.markdown(result)
        else:
            st.info("Enter a concept first.")
