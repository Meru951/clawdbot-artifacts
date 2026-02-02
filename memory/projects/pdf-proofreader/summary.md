# PDF Markup Proofreader

**Status:** Active — Production-ready  
**Owner:** Mary (CTO-PDF)  
**Started:** January 2026

## What It Does
AI-powered proofreading of typeset PDF page proofs:
- TEXT checks (spelling, grammar, consistency)
- VISUAL checks (orphans, widows, rivers, alignment)
- Outputs highlighted PDF + editorial report

## Current State (1 Feb 2026)
✅ Full pipeline working
✅ Hybrid pipeline implemented (Meru's idea!)
✅ User Journey complete (Welcome → Scoping → Progress → Complete)
✅ American English + Chicago Manual support
✅ Genre auto-detection (fiction mode)
✅ Dashboard with margin insights
✅ Full book test complete (374 pages, 1,561 corrections)

## Hybrid Pipeline (NEW)
- Pass 1: Gemini Flash (spelling/grammar) — $1/50K tokens
- Pass 2: Sonnet 4 (consistency) — $14/50K tokens  
- Pass 3: GPT-4o (final review) — $28/50K tokens
- QC: Opus 4 (validation) — highest precision
- **Result:** 9/10 quality at ~$22/book (69% cheaper than all-Opus)

## Key Features
- Style detection (US vs UK)
- Literary fiction mode (less prescriptive)
- Editorial insights in margin
- Highlights-only PDF output
- Page-by-page editorial report

## Tech Stack
- Python backend
- Browser-based dashboard
- GPT-5.2 for proofreading
- PDF manipulation via PyMuPDF

---
*Last synthesized: 2026-02-01 | Tier: 🔥 Hot*
