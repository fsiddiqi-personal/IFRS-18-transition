# Consistency register – Manual (Draft 3) vs approved Paper (Draft 5)

Automated check: `python3 research/consistency_check.py manual/ifrs18-manual.md paper/ifrs18-paper.md`.
The script classifies numbers as dates, references, numbering or amounts. Every amount must appear in the Paper or the Assignment figure list, or be an approved derived amount (below). Draft 2 result: **0 unmatched amounts** (78 amount tokens). The validator is now table-aware (it ignores Basis, Ref, #, Codes and Procedure columns) and excludes statute years, statutory rates (2%, 5%) and IAS 19 references.

A defect found in round 2 is fixed: a list-reference pattern had been swallowing bracketed amounts such as (1,350). The planted-error test now flags all of 18,500, (1,305) and +230. The validator also returns 0 unmatched on the Paper itself. **This check does not replace the substantive review in sections B–E.**

## A. Figures (Rs million, FY2026 illustrative)

| Figure | Source | Paper location | Manual location |
|---|---|---|---|
| Revenue 18,000; cost of sales (14,400) | Assignment pp. 6–7 | Table 2 | Table 3 |
| Distribution (1,350); administrative (620) | Assignment p. 6 | Table 2 | Tables 3, 4 |
| Other income 310 = 140 + 40 + 30 + 100 | Assignment p. 7 | Table 2, ¶16 | Tables 3, 4 |
| Other expenses (95) = (70) + (25) | Assignment p. 7 | Table 2, ¶16 | Tables 3, 4 |
| Finance costs (410) = (350) + (60) | Assignment p. 7 | Table 2, ¶16 | Tables 3, 4 |
| Associate 75; taxation (450) | Assignment p. 7 | Table 2 | Tables 3, 4 |
| IAS 1 operating profit 1,845 → IFRS 18 operating profit 1,665 (−180) | Paper | ¶2, ¶16, Table 2 | Table 4 |
| Investing total 255 (75 + 140 + 40) | **Derived** (arithmetic; not printed in Paper's final text) | implied by Table 2 (1,920 − 1,665) | Removed in Draft 2 (Table 3 shows the lines instead) |
| Profit before financing and income taxes 1,920 | Paper | Table 2 | Table 4, glossary |
| PBT 1,510; profit 1,060 | Assignment p. 7 | Table 2 | Table 4 |
| D 280, A 20, employee benefits 1,150, write-downs 45 | Assignment p. 6 | Table 3 | Tables 4, 7 (D&A, vehicle gain 30 in cash flow template) |
| EBITDA 2,145 = 1,845 + 300; rebuilt 1,965 | Assignment p. 6; Paper | ¶19, Table 4 | C2, Table 6, glossary |
| Adjusted PAT 1,030 + tax effect (incomplete) | Paper | ¶20, Table 4 | Table 6 |
| Interest cover 5.23x / 4.79x; 1,640; 505 / 325 | Paper | Table 5, ¶22 | Not repeated (A4 points to Paper Table 5) |
| A3 sensitivity: PBT 1,580 | Paper | A3 | A3 |
| Cash flows 395 / 135 / 40 / 300; +220 / +175 / (395) | Assignment p. 6; Paper | Table 6 | Table 8 |

## B. Classifications

All 14 component rows in Manual Table 3 match Paper Table 2: same category, same line name, same basis.
- One addition: B48 is added as basis for the vehicle gain (operating assets do not generate independent returns). It supports, and does not change, Paper ¶16.
- Deposit and T-bill line: label kept as in the Paper, pending J5 (75(b)(i)). See section E.

## C. Terms, assumptions, decisions

| Item | Paper | Manual | Status |
|---|---|---|---|
| Labels [R]/[F]/[J]/[Rec] | Front matter | Front matter | Same ([C] not used in manual) |
| D1–D4 | Exec box, Table 7 | Table 1 | Same wording substance |
| A1–A6 | Section 8 | Section 11 | Copied; manual adds A3.4 (manual-only, labelled) |
| MPM conditionality (written communications, B119) | ¶13, ¶19–20, A5 | C2, glossary, A5 | Same |
| WPPF/WWF unsettled; ED not in force | ¶17 | J2, Table 2, checklist 13 | Same |
| Early adoption: no legal conclusion | ¶8 | Not restated; A2 carried | Same |
| Covenant: illustrations, not compliance; contract decides | ¶21–22 | D2, A4 | Same |
| Item VII "probably applies" | ¶9 | C4 | Same |
| Roles | Table 7 (suggested) | Section 0 (adds FC as reviewer, per decision 6.3) | Consistent |
| Timetable dates | Table 1, Table 7 | Table 2 | Same dates; finer milestones added |

## D. Limitations carried

Paper unverified items 1–9 are carried in Manual section 11. New item 10: IFRS 9 measurement basis of deposits and T-bills.

## E. Substantive review notes

1. **IFRS 18.75(b)(i) observation (not a material Paper issue).** IFRS 18 lists interest revenue calculated using the effective interest method as a required line item, subject to paras 19 and 23. The case does not give the IFRS 9 measurement basis of the deposits and T-bills, so the label "Profit on bank deposits and T-bills" cannot be confirmed or rejected. No amount, category or conclusion in the Paper changes, because the line is investing under 53(b)/(c) either way. The manual handles this as procedure A1 step 4, judgement J5 and assumption A3.4. Raised with Faisal for information. No Paper change made.
2. Manual-only requirements added (cited, all verified): IAS 7.20, 31, 35–36; IAS 8.31; IFRS 18 B84, B48, 75(b)(i), 19, 23. None conflicts with the Paper.
3. Table 9 (interim comparative periods) applies C5 to Saher's quarters. This is consistent with Paper ¶6 and Table 1.

## F. Draft 2 changes affecting consistency

| Change | Paper position | Manual Draft 2 | Status |
|---|---|---|---|
| Table 3 rebuilt per IFRS 18 line (C3 template) | Table 2 (same lines and amounts) | Table 3 | Consistent |
| Cash flow template (Table 7) using 1,665, 280, 20, (30) | Not in Paper (Paper does not restate the full cash flow) | Table 7; other lines "obtain" | Consistent extension; no new figures |
| Timetable: Q3 restated Apr 2027, Q4 Jul 2027 | Table 7 action 3 "Q3–Q4 on close" | Table 2 | Now consistent (Draft 1 was not) |
| **WPPF as IAS 19 employee benefit (J2a)** ⚑ | Silent. A3 treats WPPF and WWF together; Table 3 shows employee benefits 1,150 "available". | Conditional: 83 employee benefits = 1,150 + WPPF portion if J2a; A3 flagged | **Raised with Faisal. Paper unchanged pending decision.** |
| **A3 sensitivity (PBT 1,580)** ⚑ | Assumes all 70 moves if A3 wrong | Paper text retained, plus a flag that only the WWF portion could move | **Raised. Possible overstatement in Paper.** |
| **Combined "WPPF and WWF" line** ⚑ | Table 2 single line | A1 step 5 asks to consider splitting (41–42) | **Raised. Presentation judgement.** |

## G. Round 3 (Manual Draft 3 vs Paper Draft 5)

**Validator extended.**
- (1) **Text consistency:** assumptions A1–A6 must match the Paper verbatim, allowing only table-name differences. D1–D4 must be referenced. Any "⚑" fails.
- (2) Statute years (1900–2029, no comma) are skipped.

**Results.**
- Before the edits, the check failed on Draft 2 as expected: 1,580 unmatched, A1/A3/A5/A6 differences, ⚑ present.
- After the edits: **0 unmatched amounts; text consistency: none**.
- Planted errors 18,500 and +230 were flagged numerically. A planted A3 change ("no more than 75") was flagged **only by the text check**, because 75 is a valid Paper amount (the associate). This shows the numeric check alone is insufficient.
- The Paper self-check shows 0.

| Item | Paper Draft 5 | Manual Draft 3 | Status |
|---|---|---|---|
| A1–A6 | §8 | §11 (verbatim; Table 2 and Paper Table 5 references) | Consistent (script) |
| WPPF | "appears to be" IAS 19 benefit, operating (¶17) | J2a "Judged IAS 19"; C1 note "appears to be" | Consistent (wording aligned after a substantive review found "concluded"/"is") |
| WWF | Not an employee benefit; IAS 12 unsettled (¶17, A3) | J2b, note, A3 | Consistent |
| Presentation of WPPF/WWF | Separate where material; split not given (¶17) | A1 step 5; Table 3 row label | Consistent |
| 83 employee benefits | 1,150 (in function lines) + WPPF part to obtain (Table 3) | C1 step 2; Table 4 | Consistent |
| A3 ceiling (no 1,580) | A3 | A3 | Consistent |
| Unverified | Item 8 = split of 70 and Sindh Act scope | Carried forward; manual adds 10 (J5) and 11 (WWF amendments) | Consistent |
| ⚑ items from round 2 | Resolved by Paper Draft 5 | Removed | Resolved |

## H. Draft 4 (after the independent review)

**Validator extended (structural checks).**
- (1) **C3 arithmetic:** the Table 3 allocations must sum to each published IAS 1 line amount (Assignment pp. 6–7). The operating profit bridge must equal 1,845 − 140 − 40.
- (2) **Identifiers:** procedures P1–P11 must be unique and complete (all eight fields), every P-reference must resolve, and no legacy letter IDs may remain.
- (3) **Item VII:** every sub-item, (i)–(xiii) and the second "(xii)", must be mapped in Table 6.

**Results.** 0 unmatched amounts. Text consistency: none. Structural: none. 11 procedures.

**Planted errors.**
- Scrap sales 110 → flagged numerically (110) **and** by the C3 sum (320 ≠ 310).
- Renaming P6 to "D2" → flagged twice (P6 unresolved; legacy ID).

**Paper self-check:** 0 unmatched. The structural checks do not apply to the Paper.

| Change | Paper position | Manual Draft 4 | Status |
|---|---|---|---|
| Gross profit 3,600 added to Table 3 | Table 2 | Table 3 | Now consistent (Draft 3 omitted it) |
| C3 by IAS 1 line (Table 3A) | ¶16 bridge (310, 95, 410; 1,845 − 180) | Table 3A | Same amounts |
| J4 alternatives include the 118(b) subtotal (123(c)) | ¶20 names profit before financing and income taxes only | J4, P5 step 4 | **Extension; raised with Faisal; Paper unchanged** |
| Public communications: confidential presentations excluded (agenda decision, Dec 2026) | ¶13, ¶20, A5 ("written public communication") | P5, J3, glossary; A5 verbatim | Consistent refinement; raised as optional Paper clarification |
| 82(b) descriptions; IFRS 2 in 83(a)(iii) | ¶14 (82(a), 83) | P4, Table 4 | Manual-only requirement; no conflict |
| J7 Item VII eligibility | ¶9 "probably applies" | J7, P8 step 1 | Same |
| Sindh amendments (Acts XIV and XV of 2022; XXVI of 2026) | ¶17 facts, refs 21–22 as enacted | Note bullet; refs 11a–12d | Facts unchanged; scope still unverified (item 8) |
| Procedures renamed P1–P11 | n/a | Throughout | No conclusion changes |

## I. Paper Draft 6 alignment

The four optional points are now in the Paper (¶13, ¶14, ¶20, refs 20a–23). Manual J4 and the front matter are updated to match. Validator: 0 unmatched amounts / text none / structural none. The "Extension; raised with Faisal" status in section H is now **Consistent**.
