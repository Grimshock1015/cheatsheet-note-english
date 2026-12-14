# A4 input format

Use a UTF-8 JSON object. The `sections` object maps short IDs to printed English headings. List the items in reading order, with every front item before the first back item.

```json
{
  "title": "System capacity",
  "sections": {"C": "Concepts", "F": "Formula bank"},
  "items": [
    {
      "id": "C01", "kind": "concept", "side": "front", "section": "C",
      "title": "Throughput", "priority": "core",
      "en": [
        "Throughput measures how much work a system completes per unit of time.",
        "A web service often measures it in requests per second."
      ]
    },
    {
      "id": "F01", "kind": "formula", "side": "back", "section": "F",
      "title": "Average throughput", "priority": "normal",
      "answer": "[[F:rate]] where n is the number of requests completed in t seconds and t is positive."
    }
  ],
  "formulas": {"rate": {"latex": "r=\\frac{n}{t}"}}
}
```

- Each item needs a unique `id` without spaces and a valid `section`. Priorities are `core`, `normal` (default) and `case`. Use `front` or `back` for `side`.
- A `concept` needs a short noun phrase in `title` and an `en` list containing two or three English sentences. The renderer joins the sentences with spaces. Omit the legacy `zh` field. The generator ignores it when reading older files. Convert any remaining non-English headings or labels to English before export.
- A `formula` or `example` needs `title` and `answer`. A `qa` item needs `question` and `answer`. Each supports [formula references](latex.md).
- Optional lists `core_terms`, `logic_terms` and `case_terms` highlight literal matches in the body. Avoid overlapping phrases. Keep any source tracking in separate working notes.
- Optional `layout` settings set point sizes for each side. For example, `"layout": {"front": {"font": 16.5, "line": 22}, "back": {"font": 16, "line": 23}}` matches the [two-column example](../assets/duplex-example.json). Use half-point font increments and line spacing at least as large as the font. Dense defaults are 6 pt on the front and 4.5 pt on the back. Adjust for legibility.

Run `python scripts/export_cheatsheet.py input.json sheet --columns 2` to produce `sheet.docx`. For explicit Word settings, use `python scripts/build_cheatsheet.py input.json --output sheet.docx --font 10 --line 12 --columns 3 --margin 4`. Per-side settings take precedence over the default body sizes.
