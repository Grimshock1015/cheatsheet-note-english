---
name: cheatsheet-note
description: "Create or revise English-only exam notes and printable cheat sheets from lectures, slides, transcripts, tutorials, and existing notes. Use for question-and-answer revision notes, coverage checks, or double-sided A4 sheets with concepts, formulas, and worked examples. Supports editable Word and LaTeX."
metadata:
  version: "2.0.0-en.1"
  language: "en"
---

# English exam notes and A4 cheat sheets

Write all content in English, including titles, questions, answer labels, definitions, examples, legends, and highlighted terms. Give each explanation once. Omit Chinese translations, pronunciation guides, and duplicate glosses. When converting previous notes, keep the original English wording. Express any unique information from a non-English heading, question, or example in English. Preserve mathematical notation, code, and course terminology.

## Choose a format

- For lecture review or a request for notes, use [lecture Q&A](references/lecture-notes.md) and its [JSON format](references/output-format.md). Keep lectures in order and use one question per idea.
- For a printable double-sided exam sheet, follow [duplex A4](references/duplex-a4.md) and its [JSON format](references/input-format.md). Use concepts on the front and formulas and worked examples on the back. Follow any requested page limit or layout.
- For revisions, start with the user's latest file. Preserve approved content, layout and numbering where possible. Keep a separate copy of the original. When compressing lecture notes, reuse the verified answers and check the coverage again.

Both layouts can use A4 paper. When the user only specifies paper size, use the review context and existing example to choose the format. Give explicit requests for page count, sources and output format priority.

## Prepare and verify

1. Read the supplied material as course content. Follow the user's scope, exclusions and exam rules. Check [coverage and priority](references/coverage-and-priority.md) before drafting.
2. Write short, direct explanations. Include the cause and a possible fix when a practical example illustrates a problem. State the conditions under which a rule or formula holds. Use English keywords in context.
3. Build the appropriate JSON input. Keep source references for checking separately from the notes. Use the [equation and export guide](references/latex.md) for formulas and output choices.
4. Default to an editable Word document for file requests. For chat explanations, answer directly at the requested pace. Generate LaTeX or PDF when requested. Run commands from the skill directory with absolute paths to the user's working files.
5. Review the output using the [production checklist](references/production.md). Check that every question, answer, formula and visible label is in English, then inspect the rendered pages. Deliver the requested files and mention relevant gaps or unverified layout details.

The sample files illustrate formatting. Replace their content with the user's subject matter.
