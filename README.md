# Cheatsheet Note · English edition

Turn course material into English-only study notes. The skill keeps the original formatting options, highlighted terms, equations and worked examples. It writes each explanation once in English.

| Format | Contents | Sample |
| --- | --- | --- |
| Lecture notes | Questions and answers grouped by topic, with highlighted terms and priorities | [Word notes](skills/cheatsheet_note/assets/lecture-notes.docx) |
| Double-sided A4 | Concepts on the front, formulas and worked examples on the back | [Word sheet](skills/cheatsheet_note/assets/reference.docx) |

## Use in Codex

1. On GitHub, select **Code → Download ZIP** and extract the archive.
2. Inside the extracted repository, copy [`skills/cheatsheet_note`](skills/cheatsheet_note) into `~/.codex/skills/`. Rename the copied folder to `cheatsheet-note` and copy the [license](LICENSE) into it.
3. Check that `~/.codex/skills/cheatsheet-note/SKILL.md` exists.
4. Open a new Codex chat, attach the course material and use one of these prompts.

```text
$cheatsheet-note Make concise English Q&A notes from these lecture slides.
```

```text
$cheatsheet-note Turn these notes into a double-sided A4 sheet. Keep the formulas and worked examples.
```

## Generate files from reviewed JSON

Run these commands from the skill directory. Use Python with `python-docx`, `lxml` and `pypdf`. Word equations use Pandoc. Compiling a PDF from LaTeX uses XeLaTeX.

```sh
python scripts/export_cheatsheet.py assets/example.json notes
python scripts/export_cheatsheet.py assets/duplex-example.json sheet --columns 2
python -m unittest discover -s scripts -v
```

The [skill guide](skills/cheatsheet_note/SKILL.md) describes the writing process and input formats. The [export guide](skills/cheatsheet_note/references/latex.md) covers optional LaTeX and PDF output. Use English headings and answers when reusing older JSON. The duplex renderer ignores the old `zh` field.

This edition adapts [rwang181-oss/cheatsheet_note](https://github.com/rwang181-oss/cheatsheet_note) under the [MIT license](LICENSE).
