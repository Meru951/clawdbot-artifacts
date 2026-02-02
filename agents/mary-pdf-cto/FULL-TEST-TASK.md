# Full Manuscript Test — Between Yesterday and Tomorrow

**Objective:** Run the complete PDF Markup Proofreader pipeline on the full BYAT manuscript and generate quality metrics.

**Start Time:** 2026-01-31 16:40 IST
**Owner:** Mary (PDF-CTO)
**Supervisor:** Claire (reports to Meru at end)

---

## TASK SPECIFICATION

### Step 1: Identify the Full Manuscript
Find the complete, un-proofed PDF of "Between Yesterday and Tomorrow".
- Check `/out/slices/BYAT_main_text.pdf` (or similar)
- Or the original full PDF before any annotation
- Report: filename, page count

### Step 2: Run Full Pipeline
Execute the end-to-end pipeline:
```bash
python3 src/run_pipeline.py --pdf [INPUT_PDF] --outdir output/full_test_$(date +%Y%m%d_%H%M)
```

- NO page cap (run all pages)
- Log start time
- This will take several hours (~6 hours for 374 pages estimated)

### Step 3: While Running — Monitor Progress
Every 30 minutes, report:
- Pages processed so far
- Any errors or failures
- Estimated time remaining

Send status to Claire (she'll aggregate for Meru).

### Step 4: Upon Completion — Generate Report
Create `/output/full_test_YYYYMMDD_HHMM/REPORT.md` containing:

1. **Run Statistics**
   - Total pages processed
   - Total run time
   - Any pages that failed

2. **Corrections Summary**
   - Total corrections
   - Breakdown by category (spelling, punctuation, grammar, consistency)
   - Average corrections per page

3. **Queries Summary**
   - Total queries
   - Types of queries (style, fact-check, ambiguous)

4. **Visual Issues**
   - Orphans/widows detected
   - Folio anomalies
   - Running head issues

5. **Sample for Evaluation**
   - Randomly select 15 pages spread across the book
   - List page numbers for Claire's manual review

### Step 5: Notify Claire
When complete, message Claire with:
- Link to annotated PDF
- Link to REPORT.md
- The 15 sampled page numbers

---

## CHECKPOINTS

| Time | What to Report |
|------|----------------|
| Start | "Starting full test. Input: [file], [N] pages" |
| +30 min | Progress update |
| +60 min | Progress update |
| +90 min | Progress update |
| (continue every 30 min) | ... |
| Complete | Full report + deliverables |

---

## QUALITY GATES (Claire's job, not Mary's)

After Mary delivers, Claire will:
1. Open 5 random pages from the 15-page sample
2. For each correction: Is it valid? False positive?
3. Read 2-3 pages independently: Any obvious errors AI missed?
4. Calculate precision estimate
5. Report to Meru with quality assessment

---

## CONSTRAINTS

- DO NOT modify the pipeline during the test
- If the pipeline crashes, restart from last checkpoint (caching should help)
- Log everything — we need audit trail
- Do not ask Claire for help unless truly blocked

---

*Mary: Execute this task. Report progress. Claire is supervising but not doing the work.*
