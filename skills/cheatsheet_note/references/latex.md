# Equations and export

Use Python 3 with `python-docx`, `lxml` and `pypdf`. Run the scripts from the installed skill directory. Use a fresh output prefix for each version. The export command refuses to overwrite files unless `--overwrite` is given.

## Formulas

Insert `[[F:mean]]` in the answer where the equation belongs. Give the document a top-level `formulas` mapping with an entry such as `"mean": {"latex": "m=\\frac{S}{n}"}`. Use one reviewed expression per key and double backslashes in JSON. Use each key at least once. Keep delimiters, document commands, comments and unreviewed instructions out of expressions.

Word export converts each expression to a native, editable equation using Pandoc. Put `pandoc` on the execution path. On Windows the script can also use `~/.cache/cheatsheet-note/pandoc.exe`. Plain English notes without equations need no Pandoc installation. For an older Word-only A4 sheet, the renderer also accepts formatted `runs` or reviewed `omml` with a matching `plain_text` value. Supply LaTeX for any formulas that need both formats.

## Export commands

```sh
python scripts/export_cheatsheet.py assets/example.json notes
python scripts/export_cheatsheet.py assets/duplex-example.json sheet --columns 2 --format both
python scripts/render_latex.py assets/example.json notes-only.tex
```

The default is `--format word`. Use `--format latex` to generate a TeX source file and compiled PDF, or `--format both` to include Word too. The last command writes only TeX source and needs no compiler.

For PDF compilation use XeLaTeX with the standard `fontspec`, `geometry`, `xcolor`, `multicol`, `amsmath`, `amssymb` and `fix-cm` packages. The English layouts use Latin font fallbacks. Check the output for missing glyphs, overflowing lines and equations cut off by tight spacing. Compare every symbol, subscript and denominator with the source.
