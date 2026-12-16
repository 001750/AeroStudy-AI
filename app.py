import os
import streamlit as st
from pypdf import PdfReader
from google import genai
from google.genai import types, errors

# --------------------------------------------------
# PAGE SETTINGS
# --------------------------------------------------

st.set_page_config(
    page_title="AeroStudy AI",
    page_icon="✈️",
    layout="wide"
)

st.title("✈️ AeroStudy AI")
st.caption("An AI-powered study assistant for Aeronautical Engineering students")

st.warning(
    "Educational support only. Verify equations, units, "
    "and engineering facts against trusted course materials."
)

# --------------------------------------------------
# API KEY
# --------------------------------------------------

def get_key():
    try:
        return st.secrets["GEMINI_API_KEY"]
    except Exception:
        return os.getenv("GEMINI_API_KEY")


# --------------------------------------------------
# PDF EXTRACTION
# --------------------------------------------------

def extract_pdf(file):
    try:
        reader = PdfReader(file)

        if reader.is_encrypted:
            try:
                reader.decrypt("")
            except Exception:
                raise ValueError("This PDF is password protected.")

        pages = []

        for i, page in enumerate(reader.pages, start=1):
            page_text = page.extract_text() or ""

            if page_text.strip():
                pages.append(f"[Page {i}]\n{page_text}")

        return "\n\n".join(pages).strip()

    except Exception as error:
        raise ValueError(f"Could not read PDF: {error}")


# --------------------------------------------------
# GEMINI AI RESPONSE
# --------------------------------------------------

def generate(prompt, document, max_output_tokens=2048):

    key = get_key()

    if not key:
        st.error(
            "Gemini API key is missing. "
            "Add GEMINI_API_KEY in Streamlit Secrets."
        )
        return None

    if not document or not document.strip():
        st.error("No readable text was found in the uploaded PDF.")
        return None

    try:
        client = genai.Client(api_key=key)

        model = os.getenv(
            "GEMINI_MODEL",
            "gemini-3.5-flash-lite"
        )

        # Limit document size to avoid excessively large requests
        document_text = document[:30000]

        response = client.models.generate_content(
            model=model,
            contents=(
                f"STUDENT REQUEST:\n{prompt}\n\n"
                f"UPLOADED DOCUMENT:\n{document_text}"
            ),
            config=types.GenerateContentConfig(
                system_instruction=(
                    "You are AeroStudy AI, an assistant for "
                    "aeronautical engineering students. "
                    "Use the uploaded document as the main factual source. "
                    "If information is missing, clearly say so. "
                    "Do not invent equations, numerical values, "
                    "citations, or page references. "
                    "Explain technical concepts clearly."
                ),
                temperature=0.2,
                max_output_tokens=max_output_tokens
            ),
        )

        if response.text:
            return response.text

        return "The AI did not return any text. Please try again."

    except errors.APIError as error:
        st.error(
            f"Gemini API Error ({error.code}): {error.message}"
        )
        return None

    except Exception as error:
        st.error(
            f"Unexpected error: {type(error).__name__}: {error}"
        )
        return None


# --------------------------------------------------
# PDF UPLOAD
# --------------------------------------------------

uploaded = st.file_uploader(
    "Upload a text-based engineering PDF",
    type=["pdf"]
)

if not uploaded:
    st.markdown(
        """
        ### How to begin

        Upload your Gas Dynamics, Aircraft Propulsion,
        Aircraft Design, or other engineering notes.
        """
    )
    st.stop()

try:
    document = extract_pdf(uploaded)

except Exception as error:
    st.error(f"PDF reading failed: {error}")
    st.stop()

if not document:
    st.error(
        "No selectable text was found. "
        "This version does not support scanned PDFs without OCR."
    )
    st.stop()

st.success(
    f"PDF loaded successfully: approximately {len(document):,} characters extracted."
)

with st.expander("Preview extracted text"):
    st.text(document[:3500])


# --------------------------------------------------
# APPLICATION TABS
# --------------------------------------------------

tab_summary, tab_ask, tab_quiz, tab_cards, tab_explain = st.tabs(
    [
        "Study Notes",
        "Ask Your PDF",
        "MCQ Quiz",
        "Flashcards",
        "Simple Explanation"
    ]
)


# --------------------------------------------------
# TAB 1: STUDY NOTES
# --------------------------------------------------

with tab_summary:

    st.subheader("Generate Study Notes")

    length = st.selectbox(
        "Summary length",
        ["Short", "Medium", "Detailed"],
        key="summary_length"
    )

    if st.button("Generate study notes"):

        with st.spinner("Generating study notes..."):

            result = generate(
                f"""
                Create {length.lower()} revision notes.

                Include:
                1. Important headings
                2. Key definitions
                3. Important concepts
                4. Equations available in the document
                5. Important points for examinations

                Use only the uploaded document.
                """,
                document,
                max_output_tokens=3000
            )

        if result:
            st.markdown(result)


# --------------------------------------------------
# TAB 2: ASK YOUR PDF
# --------------------------------------------------

with tab_ask:

    st.subheader("Ask Questions from Your PDF")

    question = st.text_input(
        "Enter your question",
        key="pdf_question"
    )

    if st.button("Get answer"):

        if question.strip():

            with st.spinner("Searching your notes..."):

                result = generate(
                    f"""
                    Answer this student question clearly:

                    {question}

                    Use only information supported by the uploaded document.
                    Explain the answer step by step when appropriate.
                    """,
                    document,
                    max_output_tokens=2000
                )

            if result:
                st.markdown(result)

        else:
            st.info("Please enter a question first.")


# --------------------------------------------------
# TAB 3: MCQ QUIZ
# --------------------------------------------------

with tab_quiz:

    st.subheader("Create an MCQ Quiz")

    n = st.slider(
        "Number of MCQs",
        3,
        10,
        5,
        key="quiz_number"
    )

    level = st.selectbox(
        "Difficulty",
        ["Beginner", "Intermediate", "Advanced"],
        key="quiz_level"
    )

    if st.button("Create quiz"):

        with st.spinner("Creating your quiz..."):

            result = generate(
                f"""
                Create exactly {n} multiple-choice questions.

                Difficulty: {level}

                For each question provide:
                - Question number
                - Question
                - Four answer options (A, B, C, D)
                - Correct answer
                - Brief explanation

                Use only the uploaded document.
                Avoid repeating questions.
                """,
                document,
                max_output_tokens=3000
            )

        if result:
            st.markdown(result)


# --------------------------------------------------
# TAB 4: FLASHCARDS
# --------------------------------------------------

with tab_cards:

    st.subheader("Create Revision Flashcards")

    n = st.slider(
        "Number of flashcards",
        3,
        15,
        5,
        key="flashcard_number"
    )

    if st.button("Create flashcards"):

        with st.spinner("Creating flashcards..."):

            result = generate(
                f"""
                Create exactly {n} revision flashcards.

                Format:

                Flashcard 1
                Question:
                Answer:

                Keep the answers short and easy to remember.
                Use only the uploaded document.
                """,
                document,
                max_output_tokens=2000
            )

        if result:
            st.markdown(result)


# --------------------------------------------------
# TAB 5: SIMPLE EXPLANATION
# --------------------------------------------------

with tab_explain:

    st.subheader("Understand Difficult Concepts")

    concept = st.text_input(
        "Concept to explain",
        placeholder="Example: Normal shock wave",
        key="explain_concept"
    )

    audience = st.selectbox(
        "Explanation level",
        [
            "Beginner",
            "First-year engineering student",
            "Aeronautical engineering student"
        ],
        key="explain_level"
    )

    if st.button("Explain concept"):

        if concept.strip():

            with st.spinner("Preparing a simple explanation..."):

                result = generate(
                    f"""
                    Explain the concept: {concept}

                    Target audience: {audience}

                    Use:
                    - Simple language
                    - Step-by-step explanation
                    - Important technical terms
                    - Equations only if supported by the document

                    Use only document-supported facts.
                    """,
                    document,
                    max_output_tokens=2000
                )

            if result:
                st.markdown(result)

        else:
            st.info("Please enter a concept first.")
