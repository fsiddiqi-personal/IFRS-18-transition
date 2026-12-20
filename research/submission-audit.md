# Final submission audit – Graded Assignment 1 (IFRS 18 Transition)

Audited on 20 Dec 2026 against the ICAP Brief and Rubric v1.3 (pp. 5–7, 10–17). The audit is based on the files in the connected repository folder and on the local Git log (`.git/logs/HEAD`). **Not accessed:** the GitHub website or remote repository, the chat share links, and the ChatGPT conversations. Nothing in this audit claims to have verified those.

## A. Submission completeness (rubric p. 15: the grader checks these before marking)

| Item | Status | Evidence |
|---|---|---|
| Paper .md and .docx | ✅ Present | `paper/ifrs18-paper.md` (Draft 6), `paper/ifrs18-paper.docx` (10 pages) |
| Manual .md and .docx | ✅ Present | `manual/ifrs18-manual.md` (Draft 4), `manual/ifrs18-manual.docx` (15 pages) |
| Deck .pptx | ✅ Present | `deck/ifrs18-audit-committee.pptx` (15 slides, validates) |
| Commit history of the .md files | ✅ Locally | The local Git log shows 20 commits, from "Initial commit" to "Deck v1", with descriptive messages for every paper and manual stage. Not checked on GitHub. |
| Repository public and opens | ⚠ Not verified | Remote: github.com/fsiddiqi-personal/IFRS-18-transition (from `.git/config`). Faisal to confirm it is public. |
| Chat links open ("Anyone with the link") | ⚠ Not verified | Faisal to share after the last message. |

## B. Seven grading criteria – evidence in the repository

| # | Criterion (points) | Evidence | Status |
|---|---|---|---|
| 1 | Four-part briefs (20) | `briefs/paper-brief.md`, `manual-brief.md`, `deck-brief.md`. Each has Outcome with "Done when", Context (reader and winning source), Format (citations and a could-not-verify list), Constraints, pass-or-fail checks, and graded areas defining 10. The manual and deck briefs name the earlier outputs. Each was saved before drafting: the local log shows "Add paper brief…", "Add manual brief" and "Add audit committee presentation brief" before each v1. | Complete |
| 2 | Rounds of improvement (15) | Paper: rounds 1–3, final assessment. Manual: rounds 1–3, final assessment. Deck: initial assessment, one improvement round, revised assessment. Grades rose with documented changes. Faisal pushed back on several points: grading history, covenant threshold, generous grades, Sindh applicability. | Complete; the deck has one round, by Faisal's decision |
| 3 | Independent ChatGPT review (15) | Paper and manual reviews saved verbatim, each with a finding-by-finding response (accepted, partially accepted, rejected) and a re-check. Whether ChatGPT was shown Claude's grades cannot be verified from the repository. The review files contain only ChatGPT's own grades. | Complete for paper and manual (the deck is not required by the rubric) |
| 4 | Final grades (10) | Paper: 9.5 in all five areas, 10/10 checks. Manual: 9.5 in all five, 10/10. Deck: 9.5 in all five, 8/8. Remaining gaps are written down in each assessment. | Complete |
| 5 | Directing Claude (15) | Shown in the chat itself: order paper → manual → deck; Markdown first, Word only when authorised; corrections and judgement calls by Faisal. | Evidence is in the chat, so the share link is needed |
| 6 | Citations (15) | Paper: 23+ references with pinpoints. Manual: 14 numbered references with sub-entries. Deck: source line on every content slide plus a source summary. S.R.O. 2444(I)/2025 is cited from SECP's own notification. Sources are mainly primary (IASB, SECP, ICAP, Sindh Code). | Complete; limitations in section D |
| 7 | Version history (10) | 20 local commits with stage-by-stage messages. The .docx files and the deck were committed ("Output 1 complete…", "Outputs 1 and 2 complete…", "Deck v1…"). | Locally complete. **Final commit pending:** deck draft 2, `deck-assessment.md`, README and this audit. |

## C. Consistency of the three outputs

- **Manual vs paper:** `consistency_check.py` shows 0 unmatched amounts, no text differences (A1–A6 verbatim, D1–D4) and no structural issues.
- **Deck vs paper and manual:** every amount on the slides appears in the paper or manual with the same meaning. Checked in context in `deck-assessment.md`, Part C, check 3.
- **Word count:** paper 2,608 (content rule) and 2,999 (plain), both ≤ 3,000. Manual 4,465 (content rule; the plain count is above 4,500 and is reported in the assessments).
- **Word files:** both regenerated from the final Markdown. Nothing missing, and all links hyperlinked.

## D. Remaining limitations (disclosed in the outputs)

1. The official consolidated Sindh WWF Act could not be opened from Claude's environment. Its amendments were checked from the amending Acts and the copy hosted by the Sindh Revenue Board.
2. The IFRIC November 2026 Update was read through a tool summary.
3. Some legal facts remain open: Saher's applicability under each Sindh Act, WWF's IAS 12 status, the loan agreement's terms, whether the investor briefings are public, and Item VII eligibility.
4. ICAP TR-8 is cited without a page number. The S.R.O.'s Gazette details were not found.
5. The repository folder is inside OneDrive (`C:\Users\Lenovo\OneDrive\Documents\GitHub\…`), although the brief (p. 8, Step 1.2) advises a plain folder outside OneDrive. This is not graded, but it carries a sync risk.
6. The deck had no independent review (Faisal's decision). The visual check used LibreOffice, not PowerPoint.

## E. Actions Faisal must perform personally

1. **Personal verification.** Open the key sources yourself, especially the IFRS 18 effective date (C1) and S.R.O. 2444(I)/2025. Work through `research/paper-personal-verification.md` and `research/final-verification-list.md`, including the consolidated Sindh WWF text (item A12).
2. **Inspect the files** in Word and PowerPoint: the paper .docx, the manual .docx and the deck, including speaker notes and links.
3. **Final commit and push** in GitHub Desktop: deck draft 2, `research/deck-assessment.md`, `README.md` and `research/submission-audit.md`. Then confirm on github.com that the repository is **public** and shows the full history.
4. **Share every chat** used for the assignment after its last message, set to "Anyone with the link", and copy the links (brief p. 13).
5. **Submit** your name, email, the repository link and all chat links. Keep the chats and the repository until grades are released.
