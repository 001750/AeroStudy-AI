# AeroStudy AI test results

Fill this in only after running the application with your own API key and sample PDFs.

Provider/model: gemini-3.5-flash-lite
Date: 16 December 2026
PDF used: Gas Dynamics Notes.pdf

| Test | Expected outcome | Actual outcome | Pass/Fail |
|---|---|---|---|
| PDF extraction | Text is extracted |PDF uploaded and text extracted successfully. |PASS |
| Summary | Notes match source |Revision notes generated using PDF content. |PASS |
| In-document question | Supported answer |AI answered the question based on uploaded notes. |PASS |
| Out-of-document question | Says not found |AI indicated that the answer was not found in the document. |PASS |
| MCQ generation | Questions and answers match source |MCQs, options and correct answers generated. |PASS |
| Flashcards | Accurate source-based cards |Flashcards generated with questions and answers. |PASS |

## Improvement experiment
Baseline prompt: Create study notes from the uploaded PDF.__
Improved prompt: Create structured revision notes with headings, definitions and document-supported equations.
Baseline score: 10 / 10
Improved score: 10 / 10
Observed difference and remaining errors: Both prompts generated accurate results based on the uploaded PDF. The improved prompt produced more structured notes with clear headings, definitions and equations. No errors were observed during this comparison.
