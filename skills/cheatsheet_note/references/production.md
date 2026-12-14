# Production checklist

1. Work from the most recent source and save revisions to a new file. Check lecture coverage, priority, IDs, answers and formulas against the user's material.
2. Use the [export commands](latex.md). Confirm that the notes include each English explanation once. Check visible headings, legends, questions, answer labels and examples for untranslated text. The scripts catch Chinese characters, but the writer must still check the wording.
3. Render Word output with a compatible document viewer. Inspect every page for broken equations, clipped text, stray markers and awkward page breaks. Check that a duplex sheet has two landscape A4 pages in the right order. A lecture document may have more pages.
4. If the sheet is too long, remove repetition, adjust column count and spacing, then adjust font size. Preserve conditions, worked steps, formulas and key distinctions. Recheck both pages after each layout change. If content cannot fit legibly, explain the trade-off to the user.
5. Deliver the requested document formats. Keep intermediate JSON, logs and verification images separate unless requested.

## A4 verification

```sh
python scripts/check_cheatsheet.py input.json sheet.docx
python scripts/check_cheatsheet.py input.json sheet.docx --pdf sheet.pdf --expected-pages 2
```

For `--pdf` use the PDF rendered from the same Word file. The checker compares the ordered IDs, text, formula content, page dimensions and styles. Confirm the visual layout separately. A PDF extractor may read equation symbols or columns out of order. Inspect reported differences against the actual pages.

For a title-only correction on a copy of a compatible A4 document, run `python scripts/restyle_titles.py copy.docx`. It updates that file in place and checks that the text is unchanged. Verify the result again before delivery.
