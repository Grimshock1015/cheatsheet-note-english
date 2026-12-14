# Lecture input and layout

Use a UTF-8 JSON object with a title and a list of sections. Each item has a single-line English question, an English answer and a priority of `high` or `secondary`. The renderer adds consecutive question numbers.

```json
{
  "title": "Serving language models",
  "sections": [
    {
      "heading": "Request lifecycle",
      "items": [
        {
          "question": "What does prefill do?",
          "answer": "The model processes the prompt and saves its attention keys and values in the [[KV cache]].",
          "priority": "high"
        },
        {
          "question": "How does continuous batching reduce idle time?",
          "answer": "[Mechanism] The scheduler replaces completed requests between steps. [Benefit] New requests can start while longer ones continue.",
          "priority": "secondary"
        }
      ]
    }
  ]
}
```

Use `[[term]]` to highlight an English term directly in a sentence. Use `[Label]` for answer parts. If using labels, start the answer with one and follow each label with its text. Keep markers separate. Use `[[F:key]]` to insert a reviewed [equation](latex.md). See the [full example](../assets/example.json).

The default Word layout uses portrait A4, one column, 1.25 cm top and bottom margins, 1.35 cm side margins and 10 pt Arial. The title is 14 pt and section headings are 11 pt. Core questions have a yellow background and supporting questions a blue one. Key terms appear in red and answer labels in dark blue.

Use `python scripts/render_cheatsheet.py input.json notes.docx` to render a fresh file. Options include `--font-size 9.5` and `--no-legend`. Use [the export command](latex.md) for overwrite protection or a LaTeX copy.
