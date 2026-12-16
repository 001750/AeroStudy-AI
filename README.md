# AeroStudy AI

## Problem statement
Aeronautical Engineering students spend time converting lengthy technical PDFs into revision notes and practice questions. AeroStudy AI helps students study from their own PDF material using a generative AI assistant.

## Features
- Upload and extract text from PDF notes.
- Generate short, medium, or detailed study notes.
- Ask questions grounded in the uploaded document.
- Generate multiple-choice questions with answers.
- Create revision flashcards.
- Explain concepts at different learning levels.

## Setup (Windows PowerShell)
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```
Create `.streamlit/secrets.toml`:
```toml
GEMINI_API_KEY = "your_actual_key"
```
Get a key from https://aistudio.google.com/apikey. Never upload the real key to GitHub.

Run:
```powershell
streamlit run app.py
```

Optional model override:
```powershell
$env:GEMINI_MODEL="gemini-2.5-flash"
```

## Test plan
1. Upload a selectable-text PDF.
2. Generate a summary and compare it with the source.
3. Ask an answerable question.
4. Ask a question not covered by the PDF and check that the app says it was not found.
5. Generate MCQs and flashcards; manually verify every answer.

Record real outcomes in `test_results_template.md`. Do not claim tests passed unless you ran them.

## Limitations and responsible AI
- Scanned/image-only PDFs are not supported because OCR is not included.
- The app sends extracted document text to Google's Gemini service. Do not upload confidential material.
- AI can make mistakes. Verify equations, units, and engineering decisions with course materials and an instructor.
- This starter sends up to 45,000 characters per request; very large PDFs require chunking.
