# Prompt workflow

1. **Summarization:** Create revision notes at the requested length. Preserve definitions, equations, units, and technical terms. Do not add unsupported facts.
2. **Document Q&A:** Answer the question using only the supplied document. If unsupported, state that the information was not found.
3. **Quiz:** Create the requested number of MCQs with four options, correct answer, and explanation. Every question must be grounded in the document.
4. **Flashcards:** Create concise question-answer pairs from the document.
5. **Simple explanation:** Explain the concept at the requested learning level without adding unsupported details.

## Improvement
The improved system instruction explicitly requires the model to disclose when information is absent and forbids invented equations, values, citations, or page references. Compare this with a baseline prompt that merely says "Answer the question" and record real results.
