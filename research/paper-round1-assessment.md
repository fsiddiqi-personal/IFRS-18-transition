# Round 1 assessment – IFRS 18 analysis paper (first draft)

Draft assessed: `paper/ifrs18-paper.md`, first draft of 20 December 2026.
Assessed against: `briefs/paper-brief.md` and the CFO decisions recorded in `research/paper-source-notes.md` (sections E and F).
Approach: each check was tested against the text of the draft, not against whether the topic is mentioned. A check that passes only with exceptions is marked as such.

## Part A – Pass-or-fail checks

| # | Check | Result |
|---|---|---|
| 1 | All paper requirements covered | **Pass** (minor gaps) |
| 2 | Every technical and regulatory claim has a pinpoint citation | **FAIL** |
| 3 | All original P&L line items accounted for | **Pass** |
| 4 | Restated PBT reconciles to Rs 1,510m | **Pass** |
| 5 | Profit for the year reconciles to Rs 1,060m | **Pass** |
| 6 | EBITDA, MPM and covenant supported by calculations and qualifications | **Pass with deficiencies** |
| 7 | SECP notification verified or unavailability disclosed | **Pass** |
| 8 | Reporting and comparative periods distinguished | **Pass** |
| 9 | References and unverified-matters lists included | **Pass** (quality issues) |
| 10 | Within the word count | **Pass, marginal** |

### Check 1 – Coverage
- **Evidence.** Every item in the assignment brief (p. 7) and in the CFO brief is covered:
  - Rationale: para 7.
  - Effective date: para 9.
  - Retrospective transition: paras 10–12.
  - Pakistan status: paras 13–16.
  - Saher's periods: section 3.3.
  - Categories: 4.1.
  - Subtotals: 4.2.
  - MPMs: 4.3.
  - Grouping and splitting: 4.4.
  - IAS 7: 4.5 and section 7.
  - Restatement: Tables 1–3.
  - EBITDA, covenant and investor briefings: section 6.
  - Recommendations: section 8.
  - Executive summary, tables, worked calculations, reconciliations, references and the could-not-verify list are all present.
- **Deficiencies.**
  - (a) The Adjusted PAT and current-EBITDA reconciliations appear only in prose, not as reconciliation tables. The brief asks for worked calculations and reconciliations.
  - (b) The recommendations have no dated action plan.
  - (c) There is no mention of what Saher should disclose about IFRS 18 in its FY2027 financial statements, the last under IAS 1, as a standard issued but not yet effective. This is a useful CFO point, but its citation is not yet verified.
- **Action.** Add an MPM reconciliation table and a dated action plan. Verify and add the issued-not-yet-effective disclosure point, or list it as unverified.

### Check 2 – Pinpoint citations: FAIL
- **Evidence of failure.** Paragraphs labelled [Requirement] that have no citation, have an unverified citation, or cite a source without a pinpoint:

| Para | Problem |
|---|---|
| 2 (exec summary) | Labelled [Requirement] with no citation. It is a consequence of C3/C5, not a requirement, so the label is wrong. |
| 3 (exec summary) | "IFRS 18 does not change profit" is absolute and uncited. Not strictly true: C7 lets eligible entities change the associate measurement election on first application. It should say that IFRS 18 deals with presentation and that, **in Saher's case**, profit is unchanged. |
| 5 (exec summary) | "needing audited disclosures" is **unsupported**. No source was cited or checked for "audited". It is an inference that notes are covered by the audit. Remove it, or support it. |
| 8 | The PwC *In brief* was **seen only as a search snippet, not opened**. There is no pinpoint, and it is a secondary source for a statement framed as a requirement. |
| 13, 7 | ICAP's recommendation and the IASB's reasons are facts, not requirements, so the label is wrong. The citations themselves are fine. |
| 16 | The Fourth Schedule claims cite a **third-party reproduction** with no page numbers. It is labelled [Requirement] but is not a primary source. |
| 25 | "in a single note" is **not verified**. I did not read the paragraph that requires a single MPM note. |
| 29 | "The previous choices are removed" has no citation. The pre-IFRS 18 IAS 7 options (IAS 7.31–34) were not checked. |
| 33 | Labelled [Requirement] but describes case facts, so the label is wrong. |
| 42 | "Presentation changes only… do not change the amount of cash" is labelled [Requirement] but uncited. It is analysis, so it should be [Judgement]. |
| 1, 14 | The S.R.O. is cited with no pinpoint, such as a paragraph or clause. |

- **Action.**
  - Add a fifth label, **[Fact]**, for background facts from sources (IASB reasons, ICAP and SECP history), and relabel paras 2, 7, 13, 33 and 42.
  - Remove "audited", or verify it.
  - Verify the "single note" paragraph and the old IAS 7 choices, or remove them.
  - Replace the PwC claim with a primary citation, or open PwC and pinpoint it.
  - Pinpoint the S.R.O. by clause, or state that it is a single-paragraph notification.
  - Restate the Fourth Schedule point as secondary-sourced.

### Check 3 – All line items accounted for
- **Evidence.** Table 1 lists every line and every component the case gives:
  - Other income: 140 + 40 + 30 + 100 = 310.
  - Other expenses: 70 + 25 = 95.
  - Finance costs: 350 + 60 = 410.
  - Revenue, cost of sales, distribution, administrative, associate and tax are mapped one-to-one.
  - These totals were checked in code.
- **Deficiency.** None.

### Check 4 – PBT 1,510: Pass
- **Evidence.** Table 2: 18,000 − 14,400 − 1,350 − 620 + 130 − 95 = 1,665. Then 1,665 + 255 = 1,920, and 1,920 − 410 = 1,510. Table 3 also bridges 1,845 → 1,665 → 1,920 → 1,510. Checked in code.

### Check 5 – Profit 1,060: Pass
- **Evidence.** 1,510 − 450 = 1,060 (Tables 2 and 3).

### Check 6 – EBITDA, MPM and covenant: Pass with deficiencies
- **Evidence.**
  - EBITDA: 2,145 vs 1,965 (para 35).
  - Conditional 118(b) analysis, with IAS 36 impairments not assumed to be zero (para 36).
  - Covenant cases in Table 5: 5.23x / 4.79x, headroom 505 / 325, 23.5% / 16.5%, all checked in code. They are qualified as illustrative, and IFRS 18 is not said to change the contract (paras 37–38).
  - Tax-effect method without a rate (para 40).
- **Deficiencies.**
  - (a) The "most directly comparable subtotal" for the 2,145 MPM is taken to be operating profit without reasoning. 2,145 could also be bridged from profit before financing and income taxes (1,920 + 300 − 75). This needs a stated judgement under IFRS 18.123(c).
  - (b) There is no reconciliation table with a tax-effect column, showing the method and leaving the amounts blank.
  - (c) Case A has a practical consequence the draft does not mention. IAS 1 operating profit will no longer be published, so Saher would need a separate non-IFRS bridge for the lender.
- **Action.** Add an MPM reconciliation table for both measures, state the comparable-subtotal judgement, and add the Case A bridge point.

### Check 7 – SECP notification: Pass
- **Evidence.** Para 14 cites S.R.O. 2444(I)/2025 dated 12 December 2025, opened on SECP's site, with KPMG p. 12 as corroboration. The missing Gazette details are disclosed in the could-not-verify list, item 2.
- **Deficiency.** No clause pinpoint (see Check 2).

### Check 8 – Periods: Pass
- **Evidence.** The section 3.3 table separates FY2026 (illustration only), FY2027 (statutory comparative), FY2028 (first IFRS 18 year) and Q1 FY2028 (first interim). Para 17 and Table 1's lead-in say the FY2026 restatement is illustrative. Paras 12 and 32 cover the interim comparative quarter and year-to-date.
- **Deficiency.** None material.

### Check 9 – Lists: Pass (quality issues)
- **Evidence.** There are 13 references with title, body, date and URL, and seven unverified matters.
- **Deficiencies.**
  - Reference 11 (PwC) was not opened.
  - Reference 12 (PwC) has no date.
  - Reference 10 is a third-party reproduction.
  - The unverified list leaves out "single note" and "audited" (see Check 2).
- **Action.** Fix them together with Check 2.

### Check 10 – Word count: Pass, marginal
- **Evidence.** About 2,965 words outside tables, references and the could-not-verify list, including headings and front matter.
- **Deficiency.** Only about 35 words of headroom. The additions proposed here will push it over unless matching cuts are made.
- **Action.** Cut repetition between the executive summary and the body, and shorten the label legend.

## Part B – Graded areas

| Area | Score |
|---|---|
| 1. Technical accuracy | **8.0** |
| 2. Completeness | **8.5** |
| 3. Financial analysis | **8.5** |
| 4. Citation quality | **7.5** |
| 5. CFO usefulness | **8.0** |

### 1. Technical accuracy: 8.0 / 10
- **Evidence.** The core conclusions match the standard:
  - categories (47, 52–54, 59–61, 67), with the line mapping in Table 1;
  - subtotals (69–72) and 75(a)(iii);
  - MPM definition and exclusions (117, 118(a)–(b));
  - B141 methods;
  - the 83(a)–(b) items, including IAS 36 and right-of-use depreciation;
  - C1–C6 and IAS 34.16A(m);
  - IAS 7.18(b), 33A and 34A.

  The early-adoption and covenant wording follows decisions E1 and E5.
- **Weaknesses.**
  - An unsupported claim ("audited"), an unverified claim ("single note"), an uncited claim ("previous choices removed") and an overstated claim ("does not change profit").
  - Labels misused: requirement versus fact versus judgement, in paras 2, 7, 13, 33 and 42.
  - The comparable-subtotal choice for the 2,145 MPM is not reasoned.
  - The "other operating income/expenses" lines in Table 2 combine dissimilar items: the vehicle gain with scrap sales, and the levies with the FX loss. I have not checked whether IFRS 18 has specific guidance on labels such as "other". This should be verified against paras 41–43 and the related application guidance.
  - The WWF treatment carries a real risk. If it is computed by reference to taxable income, it could meet IAS 12.2. The draft flags this but does not explain why it matters.
- **To reach 9.5.** Correct the five claims. Relabel. Verify the guidance on "other" labels and disaggregate or justify. Reason the comparable subtotal. Sharpen the WWF and WPPF judgement.

### 2. Completeness: 8.5 / 10
- **Evidence.** See Check 1. All required topics are covered.
- **Weaknesses.**
  - No MPM reconciliation tables.
  - No dated action plan.
  - No point on FY2027 disclosure of a standard issued but not yet effective.
  - Thin on what investor briefings should actually say during the transition. For example, it doesn't say whether to give investors a restated FY2027 bridge before FY2028.
- **To reach 9.5.**
  - Add the MPM tables and a dated action plan.
  - Add the FY2027 disclosure point (verified) and a short investor-communication plan.

### 3. Financial analysis: 8.5 / 10
- **Evidence.**
  - Every number reconciles. The subtotal bridge is in Table 3, the covenant cases in Table 5 and the cash reclassification in Table 6 (net zero).
  - EBITDA figures are reconciled in prose.
  - Gaps are identified rather than filled with invented data (Table 4).
- **Weaknesses.**
  - The MPM reconciliations are not tabulated, and there is no tax-effect column.
  - Case A's practical consequence is missing.
  - There is no sensitivity beyond headroom, such as the EBITDA reduction that would trigger a breach in Rs terms. It is implied (1,640) but not explained.
  - The 2,145 bridge choice needs reasoning.
- **To reach 9.5.**
  - Tabulate both MPM reconciliations, with a method-only tax column.
  - State the breach threshold in Rs (EBITDA ≤ 1,640) and the percentage fall under each case.
  - Add the Case A bridge point.

### 4. Citation quality: 7.5 / 10
- **Evidence.**
  - Most claims cite primary sources with paragraph pinpoints: IFRS 18, IAS 7, IAS 34 and IAS 12 from the IFRS Foundation 2026 edition.
  - The S.R.O. comes from SECP's own site, and ICAP is cited at pp. 162–163.
  - Secondary sources (KPMG p. 12, PwC, KPMG UK) are used as support only.
- **Weaknesses.**
  - The failures listed under Check 2.
  - One reference (PwC *In brief*) was not opened.
  - The Fourth Schedule source is third-party, with no page.
  - The S.R.O. has no clause pinpoint.
  - "single note" is unverified.
- **To reach 9.5.** Every [Requirement] needs a verified primary pinpoint. Secondary sources should support, never stand alone. No reference should be cited that was not opened.

### 5. CFO usefulness: 8.0 / 10
- **Evidence.**
  - The four labels let the CFO separate obligations from judgement.
  - The executive summary leads with numbers.
  - Tables 2, 5 and 6 can be reused.
  - The recommendations are specific: covenant review, EBITDA definition, interim template, data gaps.
- **Weaknesses.**
  - The recommendations have no owners, dates or order of priority.
  - There is no "decisions required from the CFO" list. The executive summary is dense.
  - The paper sits at the word limit, so it reads long.
  - The urgency point (the comparative year is already under way) deserves more weight, with a concrete next-30-days list.
- **To reach 9.5.**
  - Replace section 8 with an action table (action, owner, deadline, priority).
  - Add a three-to-five-item "decisions for the CFO" box.
  - Tighten the executive summary to about 150 words.

## Part C – Proposed improvements for round 2 (for approval)

1. Add a **[Fact]** label and relabel paras 2, 7, 13, 33 and 42.
2. Correct the claims: remove "audited" from para 5; qualify "does not change profit" in para 3; verify or remove "single note" (para 25) and "previous choices removed" (para 29).
3. Replace or verify the PwC citation in para 8. Pinpoint the S.R.O. Mark the Fourth Schedule point as secondary-sourced.
4. Verify IFRS 18's guidance on "other" labels and how far to disaggregate. Then split Table 2's other income and expenses, or justify combining them.
5. Add **Table 7: MPM reconciliations** for current EBITDA (2,145) and Adjusted PAT, with a method-only tax-effect column. State the comparable-subtotal judgement under 123(c).
6. Add the breach threshold in Rs to Table 5 and a Case A "non-IFRS bridge" point.
7. Strengthen the WWF and WPPF judgement, explaining why IAS 12.2 matters.
8. Verify and add the FY2027 disclosure of a standard issued but not yet effective, or list it as unverified.
9. Replace section 8 with an **action table** (action, owner, deadline, priority) and add a **"Decisions for the CFO"** box.
10. Cut about 300 words of repetition to stay under 3,000 after these additions.
11. Update the could-not-verify list and the references to match.

Expected outcome if all of this is done: every check passes, and each area reaches 9.5 or close to it. That would be confirmed by re-grading, not assumed.
