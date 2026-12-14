# Lecture Q&A

Group related ideas under short English headings. Keep the order of lectures and the terms the course uses. Make each question understandable on its own. Put the most useful answer first and explain why it works.

A short factual question can have a plain answer. For a multi-part question, use a short English label for each part in the same order as the question. Highlight a key term at its first useful occurrence. Leave out translations, commentary about slides and repeated explanations.

## Example

**Why can a slow report delay checkout in a monolith?**

[Cause] Report generation and checkout share the same CPU and memory. A large report can leave too little capacity for checkout. [Fix] Move report generation to a separate worker so it can scale independently.

## Review

- Explain what changes, why it matters, and when a trade-off applies.
- Give a small worked example for calculations. Preserve units, intermediate steps, and rounding rules.
- Merge equivalent prompts, keeping any distinct assumptions or exceptions. Mark priority according to the [coverage guide](coverage-and-priority.md).
- Check the finished notes against the [input format](output-format.md) and the [sample Word document](../assets/lecture-notes.docx).
