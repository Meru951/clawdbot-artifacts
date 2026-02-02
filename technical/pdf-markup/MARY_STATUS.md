# MARY_STATUS — LostSouls American English Validation (2026-02-01)

Run command:
```bash
python3 src/run_pipeline.py \
  --pdf /Users/clawdbotsandbox/clawd-cto-pdf/manuscripts/LostSouls_test_50pages.pdf \
  --outdir output/lostsouls_american_20260201_1423 \
  --style american
```

Output dir:
- `output/lostsouls_american_20260201_1423/`

Key artefacts:
- `Between_Yesterday_and_Tomorrow_PROOFED.pdf` (highlights-only)
- `editorial_report.md`
- `proofread_results.json`
- `style_queries.json`

## Checklist (requested fixes)

### 1) Drop cap false positives ("Possible dropped letter") on chapter openings
**NOT FIXED** — still present.
- Example: extracted chapter opener shows `Itook a break…` (missing space after drop cap), and the report includes many "Possible dropped letter/stray character" queries (45 occurrences).

### 2) Duplicate entries in page tables
**Unclear / needs targeted check** — editorial_report is page-by-page and appears structurally fine. No obvious duplicated page headings spotted in spot review.

### 3) Wrong corrections should be blocked
**NOT FIXED** — two known bad patterns still appear as corrections and were treated as **no-brainers**:
- p19: `in to` → `into` (should be a query at most)
  - Before: `...put a plate in to patch...`
  - After: `...put a plate into patch...`
- p41: `A single engine.` → `A single-engine.` (incorrect hyphenation)
  - Marked as no-brainer.

### 4) Pattern memory (recurring elements queried only once)
**Looks FIXED** — summary reports: `Recurring pattern queries deduplicated: 4`.

### 5) Quote consistency (flag minority style)
**No explicit quote-consistency flags observed** in this run’s editorial_report search ("quote/quotes/quotation" = 0). Needs a deliberate quote-style test case to confirm.

## Summary stats
- Total items in `proofread_results.json`: 234
  - Corrections: 118
  - Queries: 116
- Style queries: 18
- Ruler (micro) queries added: 65
- Stylistic rewrites downgraded: 1

## Next actions
1) Tighten no-brainer classifier to block:
   - `in to` → `into` unless unambiguous
   - adjective–noun hyphenation when it is not a compound modifier (e.g., "single engine")
2) Revisit drop-cap cleanup: treat chapter openers as extraction/typographic artefact, not proofreading error.
