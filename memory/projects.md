# Active Projects

*Format: Status with date. Superseded status struck through.*

---

## Editrix Proofreader Agent

### Status: V3 Prototype Ready (2026-01-29)
- **Branch:** `prototype-v3-qc-report-only`
- **Key change:** QC removed from hot path, runs at end only
- **Location:** `/Users/clawdbotsandbox/clawd/Editrix/proofreader-agent-v3/`
- ~~Old location: `/Editrix/proofreader-agent/`~~ [superseded 2026-01-30]

### V3 Rules (Non-negotiable)
1. QC has **ZERO POWER** — cannot stop, retry, or modify output
2. Run must **ALWAYS COMPLETE** and **ALWAYS WRITE OUTPUT**
3. QC is **END-OF-RUN REPORT ONLY** (one combined list: CAUGHT / MISSED / BAD_EDIT)
4. **Incremental writing** — partial results survive SIGKILL

### Current Status (2026-01-31)
- **Punctuation recall:** 1.000 (was 0.567) ✅
- **Overall recall:** 0.924
- **Precision:** 0.908
- CTO fixed scoring harness + added deterministic dash correction
- ~~Old: CTO monitoring local test runs~~ [superseded 2026-01-31]

### Next Steps
- Harden guard for punctuation control patterns
- Test on test-hard.txt
- Document changes in changelog

---

## Editrix Indexing Agent

### Status: ON HOLD (2026-01-30)
- **Location:** `/Users/clawdbotsandbox/clawd/Editrix/indexing-agent/`
- **Output:** `index.md` + `index_queries.md` from PDF
- **Paused reason:** Focus on proofreaders first. Simple mode plateaued at 3.0 quality — needs concept/professional mode with API to improve.
- **Resume:** Week of 3 Feb 2026 (reminder set)
- ~~Status: Prototype V1 Working~~ [paused 2026-01-30]

### What It Does
1. Extracts text page-by-page from PDF
2. Assigns locators (printed folio or inferred)
3. Generates draft combined index (names + subjects)
4. Flags uncertain candidates as queries

### Next Steps (when resumed)
1. Enable concept/professional mode with API key
2. Add biography preset mapping
3. Reduce noise (stop indexing generic words)
4. Add subentry logic (when term has many locators)
5. Output .docx (keep MD too)

---

## PDF Markup Proofreader

### Status: Phase 6 — Validation (2026-01-31)
- **Location:** `/Users/clawdbotsandbox/clawd-cto-pdf/pdf-markup-proofreader/`
- **Owner:** Mary (PDF-CTO)
- ~~Status: Not Started~~ [superseded 2026-01-31]

### What It Does
- **Input:** PDF (page proofs)
- **Output:** Same PDF with visual annotations (corrections, queries as sticky notes)
- **Use case:** Marking up designed page proofs

### Completed Phases ✅
1. **Phase 1:** PDF slicing + book map
2. **Phase 2:** Text extraction + coordinate mapping
3. **Phase 3:** Proofreader integration + annotation writing
4. **Phase 4:** Visual checks (orphans/widows, folios)
5. **Phase 5:** End-to-end pipeline + metrics
6. **Phase 6.1:** Multi-run validation + caching (COMPLETE)

### Current Status (2026-02-01)
- Full pipeline working: `src/run_pipeline.py`
- **Hybrid pipeline implemented:** `src/run_hybrid_pipeline.py` (Meru's idea!)
- Caching implemented: deterministic results across runs
- Full book test COMPLETE: 374 pages, 1,561 corrections, 5.6 hours

### Hybrid Pipeline (NEW — 1 Feb)
| Pass | Model | Purpose | Cost/50K |
|------|-------|---------|----------|
| 1 | Gemini Flash | Spelling/grammar | $1 |
| 2 | Sonnet 4 | Consistency | $14 |
| 3 | GPT-4o | Final review | $28 |
| QC | Opus 4 | Validation | $71 |

**Result:** 9/10 quality at ~$22/book (69% cheaper than all-Opus)

### Next: Phase 6.2
- Second manuscript test (waiting on Meru to provide)
- Document any failures and adjustments

---

## Diana Training Course (NEW)

### Status: MVP Ready (2026-01-31)
- **Location:** `/Users/clawdbotsandbox/clawd-diana/`
- **Owner:** Diana (Editor Training)

### What It Does
- 10-day proofreading course (5 stages)
- Email drip + web portal for exercises
- Mastery gates with testing

### Completed ✅
- 10 lessons across 5 stages
- ~200 exercise items
- 5 gate tests (125 seeded errors total)
- Portal MVP: landing page, dashboard, exercise engine
- Technical spec: `/curriculum/REVIEW-AND-SPEC.md`

### Pending Decisions (for Meru)
1. Hosting (subdomain of editrix.ai?)
2. Authentication (magic links or accounts?)
3. Paid or free?
4. Branding (Editrix or separate?)
5. Developer (internal or external build?)

---

## 90-Day Outreach (Editrix Business)

### Phase 1: Warm List Conversion
- **Key targets:** PRH (Nihar), Sourcebooks, Authors Equity/MAYA
- **Strategy:** Free trial → prove quality → convert to paying

---
*Update this file when project status changes significantly.*
