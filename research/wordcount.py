"""Reproducible word count for paper/ifrs18-paper.md.

Rule: split the Markdown text on whitespace; a "word" is any token containing
at least one letter or digit. Markdown-only tokens such as |, ---, -, >, ** are
not words. Table cells are counted word by word like any other text.

Reported counts:
  total            whole file
  excl_refs        everything before the '## References' heading
  excl_refs_tables excl_refs minus every Markdown table row (lines starting '|')
  narrative        excl_refs_tables minus the front-matter block (before '## 1.'),
                   the 'Matters that could not be verified' section and headings
Usage: python3 research/wordcount.py paper/ifrs18-paper.md
"""
import re, sys
def words(s): return sum(1 for tok in s.split() if re.search(r"[A-Za-z0-9]", tok))
t = open(sys.argv[1], encoding="utf-8").read()
refs_i = t.find("## References")
excl_refs = t[:refs_i] if refs_i != -1 else t
no_tables = "\n".join(l for l in excl_refs.splitlines() if not l.lstrip().startswith("|"))
start = no_tables.find("## 1.")
body = no_tables[start:] if start != -1 else no_tables
m = re.search(r"\n## \d+\. Matters that could not be verified.*?(?=\n## |\Z)", body, re.S)
if m: body = body[:m.start()] + body[m.end():]
narrative = "\n".join(l for l in body.splitlines() if not l.lstrip().startswith("#"))
for k, v in [("total", words(t)), ("excl_refs", words(excl_refs)),
             ("excl_refs_tables", words(no_tables)), ("narrative", words(narrative))]:
    print(f"{k:18s}{v:6d}")
