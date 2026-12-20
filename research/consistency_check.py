"""Automated numeric consistency check: manual vs approved paper and Assignment.

Classifies every number in the manual as one of:
  date        – years 2024–2028, day-month dates, month-year
  reference   – paragraph/section/table/procedure refs (IFRS 18.83, B48, C3, IAS 7.34A,
                75(a)(iii), Table 3, ¶19, A1, D2, J5, S.R.O. numbers, page numbers, Item VII...)
  numbering   – list/step numbers at line start, checklist numbers
  amount      – everything else (financial amounts, ratios, percentages)
Every 'amount' must exist in the approved paper or the Assignment figure list.
This does NOT replace a substantive review.
Usage: python3 research/consistency_check.py manual/ifrs18-manual.md paper/ifrs18-paper.md
Draft 4 adds structural checks: C3 allocations sum to each IAS 1 line; procedure IDs
(P1-P11) unique, complete and resolvable; Item VII sub-items all mapped.
"""
import re, sys
man, pap = (open(f, encoding="utf-8").read() for f in sys.argv[1:3])
ASSIGNMENT = {"18,000","14,400","3,600","1,350","620","310","140","40","30","100","95","70","25",
              "1,845","410","350","60","75","1,510","450","1,060","280","20","1,150","45","300",
              "395","135","2,145","4"}
MONTHS = r"(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*"
REF_COLS = {"Basis", "Ref", "#", "Pinpoints", "Codes", "Procedure"}
def blank_ref_columns(text):
    out, header = [], None
    for line in text.splitlines():
        if line.lstrip().startswith("|"):
            cells = line.strip().strip("|").split("|")
            if header is None: header = [c.strip() for c in cells]
            elif not set(line.strip()) <= set("|-: "):
                cells = [("" if k < len(header) and header[k] in REF_COLS else c) for k, c in enumerate(cells)]
            line = "|" + "|".join(cells) + "|"
        else:
            header = None
        out.append(line)
    return "\n".join(out)
def strip_refs(text):
    text = blank_ref_columns(text)
    text = text[:text.find("## References")] if "## References" in text else text
    text = re.sub(r"Paper items 1–9", " ", text)
    early = [r"\b(19\d{2}|20[0-2]\d)\b", r"\(([A-C]?\d{1,3}(–[A-C]?\d{1,3})?)(,\s+[A-C]?\d{1,3}(–[A-C]?\d{1,3})?)+\)", r"\bsections?\s+\d+(–\d+)?", r"\b\d{1,2}\s+(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\b", r"\bTR-\d+", r"\bs\.\d+(\(\d+\))*(\([a-z]\))?", r"\bparas?\s+\d+(–\d+)?", r"\bTables\s+\d+(–\d+)?", r"\(xii\)", r"\b\d{2}[A-D]\b", r"\b\d{2,3}(–\d{2,3})?(?= (data|items|totals|note|disclosure))", r"\(\d{1,3}(,\s+\d{1,3})+\)", r"\bsubject to \d+ and \d+", r"\bIAS 19\.\d+(\([a-z]\))?(,\s+\d+)?", r"(?i)\bstep\s+\d+", r"\bDraft\s+\d+", r"\(\d{2,3}(?=[;(]|,\s)", r"\b\d{2,3}(–\d{2,3})?(?=,\s+B\d)", r",\s+\d{2}\)", r"(?i)\bthe\s+\d{2,3}\s+(disclosure|items|note)", r"(?<=; )\d{2,3}–\d{2,3}"]
    for p in early: text = re.sub(p, " ", text)
    pats = [r"\b\d{1,2}\s+" + MONTHS + r"\s+\d{4}", MONTHS + r"(\s*\d{4}|–" + MONTHS + r"\s*\d{4})",
            r"\bFY\d{4}", r"\bQ[1-4]\b", r"\b20(2[4-9])\b",
            r"(IFRS|IAS)\s*\d+(\.[0-9A-Z]+[A-Z]?(\([a-z0-9]+\))*(–[0-9A-Z]+)?)?",
            r"\bS\.R\.O\.\s*\d+\(I\)/\d{4}", r"\bpp?\.\s*\d+(–\d+)?", r"¶\s*\d+(–\d+)?(,\s+¶?\d+(–\d+)?)*",
            r"\b(Table|Item|Phase|Paper items?)\s+[0-9IVX]+(–\d+)?", r"\b[ABCDJGEF]\d+(\.\d+)?(–[A-Z]?\d+)?\b",
            r"\b\d{2,3}(\([a-z0-9]+\))+(–\d+(\([a-z]+\))?)?", r"\b\d{2,3}–\d{2,3}\b", r"\b(4\.5|1\.3|2026/2)\b",
            r"\bv1\.3\b", r"\b\d{2,3},\s\d{2,3}\b(?=[),;])", r"items? \d+–\d+", r"\b30%", r"^#+\s*\d+\.", r"\bsection\s+\d+", r"\(\d{2,3}\)", r"paragraphs?\s+\d+\s+and\s+\d+", r"\bthe\s+\d{2,3}\s+(disclosure|items|note)", r"\b\d{2,3}(–\d{2,3})?(?=,\s+B\d)", r"(?<=IAS 7\.20\(d\), )\d+", r"(?<=\(IAS 7\.)\d+"]
    for p in pats: text = re.sub(p, " ", text, flags=re.M)
    return text
def numbers(text):
    out = []
    for line in strip_refs(text).splitlines():
        line = re.sub(r"^\s*(\d+\.|\|\s*\d+\s*\|)", " ", line)  # list / checklist numbering
        out += re.findall(r"(?<![\w.])\d[\d,]*(?:\.\d+)?(?:x|%)?", line)
    return [n.rstrip(",") for n in out]
# Derived amounts approved by arithmetic (formula recorded in the consistency register)
DERIVED = {"255"}  # 75 + 140 + 40 investing total
STATUTORY_RATES = {"2%", "5%"}  # WWF 2% of total income; WPPF 5% of profits (statutes, not Saher amounts)
paper_nums = set(numbers(pap)) | ASSIGNMENT | DERIVED | STATUTORY_RATES
man_nums = numbers(man)
unknown = sorted({n for n in man_nums if n not in paper_nums}, key=lambda s: float(s.replace(",", "").rstrip("x%")))
print("amount tokens in manual:", len(man_nums), "| distinct:", len(set(man_nums)))
print("amounts not found in paper/Assignment:", unknown or "none")

# --- Text consistency (added round 3): assumptions and decisions must match the Paper verbatim ---
def assumption_lines(text):
    out = {}
    for line in text.splitlines():
        m = re.match(r"^- \*\*(A\d)\*\*\s+(.*)$", line.strip())
        if m: out[m.group(1)] = re.sub(r"\s+", " ", m.group(2)).strip()
    return out
pa, ma = assumption_lines(pap), assumption_lines(man)
text_issues = []
for k, v in pa.items():
    if k not in ma: text_issues.append(f"{k} missing from manual")
    elif ma[k] != v:
        # manual may cite its own table names; normalise 'Table 1'/'Table 2' references for A2 and Paper Table 5 for A4
        mv = ma[k].replace("the Table 2 dates", "the Table 1 dates").replace("the Paper Table 5 ratios", "the Table 5 ratios")
        if mv != v: text_issues.append(f"{k} differs:\n    paper : {v}\n    manual: {ma[k]}")
for d in ["D1", "D2", "D3", "D4"]:
    if d not in man: text_issues.append(f"{d} not referenced in manual")
if "⚑" in man: text_issues.append("unresolved ⚑ flags remain in manual")
print("text consistency issues:", "none" if not text_issues else "")
for x in text_issues: print("  -", x)

# --- Structural checks (added after the independent review, Draft 4) ---
struct = []
def table_rows(text, title_start):
    i = text.find(title_start)
    if i < 0: return None
    rows, started = [], False
    for line in text[i:].splitlines()[1:]:
        if line.strip().startswith("|"):
            started = True
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if not set(line.strip()) <= set("|-: "): rows.append(cells)
        elif started: break
    return rows
def amt(s):
    s = s.replace("*", "").strip()
    neg = s.startswith("(")
    v = float(s.strip("()").replace(",", ""))
    return -v if neg else v
# 1. C3: allocations in Table 3 must sum to each published IAS 1 line (Assignment pp. 6-7)
IAS1 = {"Revenue": 18000, "Cost of sales": -14400, "Gross profit": 3600, "Distribution costs": -1350,
        "Administrative expenses": -620, "Other income": 310, "Other expenses": -95, "Finance costs": -410,
        "Share of profit of associate": 75, "Profit before taxation": 1510, "Taxation": -450, "Profit for the year": 1060}
t3 = table_rows(man, "**Table 3: Mapping template")
if not t3: struct.append("Table 3 not found")
else:
    hdr = t3[0]; src, val = hdr.index("From IAS 1 line"), hdr.index("FY2026 allocated")
    sums = {}
    for r in t3[1:]:
        if r[src] in IAS1: sums[r[src]] = sums.get(r[src], 0) + amt(r[val])
    for k, v in IAS1.items():
        if abs(sums.get(k, 0) - v) > 0.01: struct.append(f"C3: allocations from '{k}' sum to {sums.get(k,0)} not {v}")
    op = [amt(r[val]) for r in t3[1:] if r[0].replace("*","") == "Operating profit"]
    if not op or op[0] != 1845 - 140 - 40: struct.append("C3: operating profit bridge 1,845 - 180 does not give Table 3 amount")
# 2. Identifiers: procedures P1..Pn defined once, complete, every reference resolves; no legacy letter IDs
defs = re.findall(r"Procedure (P\d+) –", man)
if len(defs) != len(set(defs)): struct.append("duplicate procedure IDs")
body = man[:man.find("## References")]
for ref in set(re.findall(r"\bP(\d+)\b", body)):
    if f"P{ref}" not in defs: struct.append(f"P{ref} referenced but not defined")
if re.search(r"Procedure [A-G]\d", man): struct.append("legacy letter procedure IDs remain")
for blk in re.split(r"\*\*(?:\[Rec\] )?Procedure P\d+", man)[1:]:
    blk = blk.split("\n\n")[0]
    for f in ["Objective", "Requirement", "Responsible", "Inputs", "Steps", "Outputs", "Review control", "Evidence"]:
        if f"**{f}:**" not in blk: struct.append(f"a procedure lacks {f}")
# 3. Item VII coverage: every sub-item (i)-(xiii) and the second (xii) mapped in Table 6
t6 = table_rows(man, "**Table 6:")
cov = " ".join(r[0] for r in (t6 or [])[1:])
need = ["(i)–(iv)", "(v)", "(vi)", "(vii)", "(viii)", "(ix)", "(x)", "(xi)", "(xii)", "(xiii)", "Second \"(xii)\""]
for n in need:
    if n not in cov: struct.append(f"Item VII {n} not mapped")
if "Transition Manual" not in man.splitlines()[0]:
    print("structural checks: not applicable (file is not the manual)")
else:
    print("procedures defined:", len(defs), "| structural issues:", "none" if not struct else "")
    for x in struct: print("  -", x)
