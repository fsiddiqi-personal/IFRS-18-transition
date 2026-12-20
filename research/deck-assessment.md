# Assessment – Audit committee deck (`deck/ifrs18-audit-committee.pptx`)

Assessed against `briefs/deck-brief.md`, the ICAP assignment (p. 7, deck requirements), paper Draft 6 and manual Draft 4. This is a strict, AI-assisted assessment. It does not replace Faisal's review.

**Method.**
- Content: slide text, tables, chart data and speaker notes extracted with `slide_text.py`.
- Visual: every slide rendered to an image and inspected at 80 dpi, and changed slides at 110 dpi.
- File: OOXML validation run on the deck.
- Figures: every figure on the slides checked against the paper and manual **in its context** (label, sign, basis and qualifier), not only for being present.

## Part A – Initial assessment (Draft 1)

### A1. Pass-or-fail checks

| # | Check | Result | Evidence and deficiencies |
|---|---|---|---|
| 1 | 12–18 slides; suitable for 20 minutes | **Pass** | 15 slides; 15:00 planned presenting time plus 5:00 discussion. *Minor:* the speaker notes had no timing cues. |
| 2 | Covers the assignment's deck requirements (p. 7) | **Pass** | What changes and when (slides 4–5); effect on numbers (slides 3, 6–9); committee decisions (slides 2, 12); risks (slides 10–11); next steps (slide 13). |
| 3 | Figures and conclusions agree with paper and manual | **Fail** | Slide 8 said "505 → 325: fall in EBITDA that would breach". Paper Table 5 says "more than 505 / more than 325", and ¶22 says exactly 1,640 complies, so a fall of exactly 505 does **not** breach. The number matched; its meaning did not. Slide 13 also showed systems work (P11) running from February to May 2027, but the manual gives P11 no plan date. That is an invented timing. |
| 4 | Every technical and regulatory claim has a source line | **Pass (minor)** | Every factual slide had a footer source line. *Minor:* <br>- Slide 15 gave no link for IAS 8, IAS 12 or the Sindh WWF Act. <br>- It did not list the IFRIC and IASB updates on non-IAS 12 taxes, which slide 14 relies on. <br>- Slide 4 cited "(69)" for profit or loss; IFRS 18.69(c) and 72 are more precise (verified). |
| 5 | Impacts, risks, mitigations, decisions, next steps clear | **Pass (minor)** | Slides 6–9, 11, 12 and 13 cover all five. *Minor:* the risk table had owners but no dates, so the committee could not see when each mitigation is due. |
| 6 | Assumptions, illustrations and open decisions qualified | **Fail** | <br>- Slide 11's notes said the project owner "is not yet appointed". That states implementation status, which is unverified; the paper only records D4 as an open decision. <br>- Slide 7 omitted the B119 exclusion of social media (paper ¶13) and the paper ¶19 point that inventory write-downs are not added back. <br>- Slide 6 showed WPPF and WWF as operating without a reference to A3. |
| 7 | Readable; no clipping, overlap or broken graphics | **Pass (minor)** | No clipping or overlap after the first-render fixes. *Minor:* the waterfall's category labels on slide 6 were 9.5 pt, below the 10 pt floor for captions. |
| 8 | File opens | **Pass** | Validation passed; python-pptx opens the file (15 slides, 15 sets of notes); LibreOffice renders all slides. |

**Result: 6 of 8 pass. Checks 3 and 6 fail.**

### A2. Graded areas (initial)

| Area | Grade | Reasons |
|---|---|---|
| Technical accuracy and consistency | **8.5** | The "505" breach wording was wrong in context. P11 timing was invented. The profit or loss pinpoint was imprecise. Every other figure traces to the paper and manual in context. |
| Executive communication | **9.0** | Clear sequence: asks first, then summary tiles and message titles. Slide 9's title named a topic rather than a message. Notes had no timing cues. |
| Governance relevance | **9.0** | Committee and management roles are cleanly separated (slides 2, 12). Risk mitigations had no dates. No escalation route if the lender's confirmation is late. |
| Visual effectiveness | **9.0** | Native charts and a clear waterfall, heat map and roadmap. Waterfall labels below the size floor. |
| Citation quality | **8.5** | Links missing for IAS 8, IAS 12 and the Sindh WWF Act. The sources on non-IAS 12 tax due process were not listed. The social-media exclusion was uncited on slide 7. |

### A3. Audit committee challenge (initial)

1. **Decisions:** clear. Slide 2 opens with OD1–OD3, and slide 12 repeats them with management's D1–D4, owners and dates.
2. **Financial consequences:** clear and illustrative. *Weakness:* the breach threshold was mis-stated (slide 8).
3. **Risks and ownership:** owners were shown but no deadlines. A committee would ask "by when?"
4. **Deadlines:** the plan dates on slides 2, 12 and 13 agree with manual Table 2 and paper Table 7, except the invented P11 bar.

## Part B – Improvements made (one round)

| # | Deficiency | Change | Slide |
|---|---|---|---|
| 1 | Breach threshold mis-stated | ">505 → >325: a fall of more than this would breach (23.5% → 16.5% of EBITDA)". Notes reworded to match. | 8 |
| 2 | Invented P11 timing | Bar relabelled "Systems (P11): no plan date". Footnote: no plan date, but must be ready for the June 2027 dry run. | 13 |
| 3 | Unverified status in notes | Notes now say D4 is an open decision in the approved paper, planned for January 2027. | 11 |
| 4 | MPM exclusions incomplete | Step 1 now reads "oral communications and social media are excluded (B119); confidential presentations … not public (IFRIC, Dec 2026)". Step 3 adds that inventory write-downs (IAS 2) are not added back. A note under the chart repeats the IAS 36 qualification. | 7 |
| 5 | WPPF/WWF qualification | "WPPF and WWF (A3)", plus a note that they stay operating unless WWF is an IAS 12 tax. | 6 |
| 6 | Pinpoints | Operating profit 69(a), 70; profit before financing and income taxes 69(b), 71; profit or loss 69(c), 72 (verified in the IFRS 18 text). | 4 |
| 7 | No dates on risks | Risk table column "Owner · by", with dates from manual Table 2 (Apr 2027, May 2027, Jan–Jun 2027, Mar–Apr 2027, Apr 2027 then ongoing, Mar–Jun 2027). | 11 |
| 8 | No escalation route | Slide 12 notes: if the lender's confirmation is not received by April 2027, the committee asks management to report the implications before the FY2028 results. | 12 (notes) |
| 9 | Topic title; IFRS 2 omitted | Title "Cash flows: classification changes, cash does not". Expense note now includes "+ any IFRS 2". | 9 |
| 10 | Source summary gaps | Separate links for IAS 7, 34, 8, 19 and 12. Rows added for the non-IAS 12 tax due process (IFRIC Mar 2026, IASB May 2026) and for the Sindh WWF Act and its 2022 amendment. 17 hyperlinks in total. | 15 |
| 11 | Timing cues | Every set of speaker notes starts with its time: [0:15] … [1:15 + 5:00 discussion] … [0:15]. Total 15:00 plus 5:00. | All |
| 12 | Label size | Waterfall labels raised to 10 pt; baseline moved up to keep clearance above the source line. | 6 |

**Verification after the changes:**
- Validation passed; 15 slides and 15 sets of notes.
- Context check: no amount on any slide is missing from the paper or manual (including ">505" and ">325").
- All 15 slides re-rendered and inspected. No clipping or overlap. The slide 13 label that first wrapped out of its bar was shortened.

## Part C – Revised assessment (Draft 2)

### C1. Pass-or-fail checks

| # | Check | Result | Evidence |
|---|---|---|---|
| 1 | 12–18 slides; 20 minutes | **Pass** | 15 slides; timing cues in the notes total 15:00 plus 5:00 discussion. *Realism:* slides 10–11 carry a lot at 1:00–1:15. They work as reference slides if the presenter keeps to the notes. |
| 2 | Assignment deck requirements | **Pass** | As in A1. |
| 3 | Figures and conclusions agree | **Pass** | Each figure checked in context. Examples: <br>- 1,845 → 1,665: Saher's IAS 1 label vs the IFRS 18 defined subtotal (paper ¶2, ¶16). <br>- 2,145 vs 1,965 with the 180 shown separately (paper ¶19). <br>- 5.23x / 4.79x on finance costs of 410 as presented (paper Table 5, A4). <br>- More than 505 / more than 325; exactly 1,640 complies (paper Table 5, ¶22). <br>- Cash flows +220 / +175 / (395); dividends paid 300 unchanged (paper Table 6). <br>- Adjusted profit after tax 1,030 + tax effect, incomplete (paper Table 4). <br>Plan dates match manual Table 2. P11 is shown without a date. |
| 4 | Source lines | **Pass** | Footer source line on every content slide; slide 15 links every main source. |
| 5 | Impacts, risks, mitigations, decisions, next steps | **Pass** | Risk table now gives owner and date for each risk; decision table gives preparer, date and committee role; roadmap shows the next 90 days. |
| 6 | Qualifications | **Pass** | <br>- MPM: written only; oral and social media excluded; confidential presentations not public; presumption rebuttable (slide 7). <br>- IAS 36: amounts not given, not assumed nil (slides 7, 14). <br>- Statutory scope: territorial reach vs Saher's applicability (slides 10, 14). <br>- Covenant: "illustrative ratios, not contractual compliance" (slides 3, 8). <br>- WPPF "appears to be" IAS 19; WWF unsettled, ceiling of 70 (slides 6, 10, 14). <br>- No implementation progress implied (slides 12, 13; notes). |
| 7 | Readability | **Pass** | No clipping or overlap. Body text 12–17 pt; tables 11–13 pt; captions 10–12 pt. *Preview only:* in the LibreOffice render, the first link in each multi-link source cell shows dark. The underlying file sets the link colour (1F5FAD), so this is not a defect in the file. |
| 8 | File opens | **Pass** | Validation passed; python-pptx and LibreOffice both open it. |

**Result: 8 of 8 pass.**

### C2. Graded areas (revised)

| Area | Initial | Revised | Evidence; what still stops a 10 |
|---|---|---|---|
| Technical accuracy and consistency | 8.5 | **9.5** | Context errors fixed; pinpoints verified; P11 timing no longer invented. *Remaining:* the dashed 4.0x line on slide 8 runs only between the two bar centres, which is a charting simplification. |
| Executive communication | 9.0 | **9.5** | Asks first, message titles, KPI tiles, timed notes. *Remaining:* slides 10, 11 and 15 are dense for a live audience. They are acceptable as reference slides, and the notes guide the speaker. |
| Governance relevance | 9.0 | **9.5** | Management and committee decisions separated; every risk has an owner, a date and a procedure; escalation route in the notes; implications of an unverified covenant made explicit. *Remaining:* risk ratings are judgemental, and are labelled as such. |
| Visual effectiveness | 9.0 | **9.5** | Native charts; shape-based waterfall, heat map and roadmap; consistent palette and motif. *Remaining:* the risk table text is small (12 pt), and see the chart note above. |
| Citation quality | 8.5 | **9.5** | Every factual slide has a pinpoint source line; 17 working links on slide 15; due-process sources added. *Remaining:* the official consolidated Sindh WWF Act could not be opened (disclosed on slides 14 and 15); the IFRIC November 2026 Update was read through a tool summary. |

The targets are met. These grades do not depend on any further change; the remaining points are disclosed rather than hidden.

## Part D – Limitations

1. The visual check used LibreOffice; PowerPoint may differ slightly. Fonts used (Cambria, Calibri) are metric-compatible.
2. Risk ratings are illustrative judgements, approved by Faisal as such, and are labelled for challenge.
3. Source-access limits carried from the paper: the consolidated Sindh WWF text was not opened, and the IFRIC November 2026 Update was read through a tool summary.
4. The deck has not had an independent (ChatGPT) review.
