# Key Decisions

## Architecture & Technical

### 2026-01-27: Trust the LLM
- **Decision:** Stop building spell-checkers, term protection, pattern matchers
- **Rationale:** LLM already knows everything. Simple pipeline wins.
- **Result:** Proofreader architecture simplified dramatically

### 2026-01-27: Gemini 3 Flash as Primary Model
- **Decision:** Use `gemini-3-flash-preview` for proofreader
- **Rationale:** Won head-to-head vs Claude (100/100 vs 90/100)
- **Context:** Meru explicitly requested this

### 2026-01-29: QC Has Zero Power (V3)
- **Decision:** QC cannot stop, retry, or modify proofreader output
- **Rationale:** QC was blocking good work; run must always complete
- **Result:** QC is end-of-run report only

### 2026-01-29: Single Combined Index (Indexing Agent)
- **Decision:** Names + subjects in one index (default)
- **Rationale:** Standard for most publishers

### 2026-02-01: Hybrid Pipeline for PDF Proofreader
- **Decision:** Use different models for each proofreading pass
- **Rationale:** Other models find false positives; Opus QC filters to only real errors
- **Architecture:**
  - Pass 1: Gemini Flash (cheap, catches obvious errors)
  - Pass 2: Sonnet 4 (consistency)
  - Pass 3: GPT-4o (thorough final review)
  - QC: Opus 4 (validates, rejects 70% of false positives)
- **Result:** 9/10 quality at $22/book (69% cheaper than all-Opus)
- **Credit:** Meru's idea

### 2026-02-01: CFO Agent for Cost Tracking
- **Decision:** Create dedicated CFO agent with cost database
- **Rationale:** Need easy access to model costs, test results, pricing comparisons
- **Location:** `/agents/cfo/COSTS.md`

---

## Security & Privacy

### 2026-01-29: No Supermemory → Build Local Instead
- **Decision:** Do not install supermemory plugin
- **Rationale:** 
  - All conversations sent to third-party cloud
  - No visible privacy policy
  - Business context too sensitive (publisher relationships, strategy)
- **Alternative:** Built local memory system inspired by supermemory:
  - PROFILE.md (static + dynamic, like their user profiles)
  - Update/supersede tracking (like their graph relationships)
  - Fact extraction protocol (like their auto-capture)
  - Weekly decay via heartbeat (like their temporal forgetting)

---

## Process

### 2026-01-27: Verify Before Reporting Complete
- **Decision:** Never report "complete" without running and verifying
- **Rationale:** Broke trust by reporting skeleton code as complete
- **Rule:** "Files created" ≠ "System working"

### 2026-01-27: Build, Don't Explain
- **Decision:** When CEO says something needs to exist, BUILD IT
- **Rationale:** Was explaining instead of executing

---
*Record significant decisions here with date and rationale.*
