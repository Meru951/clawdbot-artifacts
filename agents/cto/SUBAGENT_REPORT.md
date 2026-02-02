# SUBAGENT REPORT: Architecture Rebuild Planning

**Date:** 27 January 2026  
**Subagent:** CTO (cto-architecture-rebuild)  
**Task:** Read Meru's architecture, design implementation plan, report back for approval  
**Status:** ✅ COMPLETE

---

## WHAT I DID

1. **Read all source materials** (as instructed):
   - ✅ `orchestrator.md` — Layered skill system, priority hierarchy
   - ✅ `skills/base-proofreading/SKILL.md` — 6-pass system, QA protocol, no-cut mandate
   - ✅ `reliability-improvements.md` — Word count check, retry, circuit breaker
   - ✅ `memory/2025-01-27.md` — Today's learnings (chunking problem, client preferences)
   - ✅ `MEMORY.md` — Lessons learned (Elon philosophy, trust the LLM)

2. **Designed the implementation** using:
   - ✅ Meru's orchestrator (skill loading + composition)
   - ✅ Meru's 6-pass approach (embedded in prompt)
   - ✅ Meru's QA protocol (no-cut precondition + 11-dimension scoring)
   - ✅ Gemini 1.5 Pro (2M token context = no chunking)
   - ✅ Today's learnings (client preference handling)

3. **Produced deliverables** for CEO review:
   - ✅ `IMPLEMENTATION_PLAN.md` — Full implementation plan (4 weeks, 5 phases)
   - ✅ `EXECUTIVE_SUMMARY.md` — High-level summary for CEO
   - ✅ `TECHNICAL_MAPPING.md` — Shows how every component maps to Meru's design
   - ✅ `IMPLEMENTATION_CHECKLIST.md` — Day-by-day checklist to prevent drift

---

## KEY DECISIONS MADE

### 1. Technology Choice: Gemini 1.5 Pro

**Why:**
- 2M token context window (~1M words)
- Process entire 62K word manuscript in one pass (no chunking)
- Solves the chunking inconsistency problem we found today
- Cheaper than Claude (~$1-5 per manuscript vs $10-20)

**Evidence:**
- Today: Chunk 1 found 50 corrections, Chunk 2 found 0 → inconsistent
- Gemini: Single pass → consistent decisions across entire manuscript

### 2. Architecture: Exact Implementation of Meru's Design

**Structure:**
```
Orchestrator (skill loader)
    ↓
Gemini 1.5 Pro (6-pass system + QA protocol)
    ↓
Output Parser (CORRECTION/QUERY/FLAG format)
    ↓
QA Validator (11-dimension scoring + remediation)
    ↓
Track Changes Generator
```

**Key principle:** We read Meru's markdown files and pass them to Gemini. We don't reimplement them in code.

### 3. Client Preference Handling (Today's Fix)

**Problem:** Client said `Diacritics: Yes` but we queried them instead of applying.

**Solution:** When client has explicit preference:
- Mark as `severity: suggestion` (gets applied)
- Set `confidence: 0.85+` (high confidence)
- Do NOT query (client already decided)

**Expected impact:** 5x increase in corrections (71 → 350+) by applying diacritics systematically.

---

## IMPLEMENTATION TIMELINE

### Week 1: Foundation + Gemini
- Days 1-2: Skill loader + orchestrator
- Days 3-4: Gemini integration
- Day 5: Test on Tides of Time

### Week 2: Reliability + Output
- Days 1-2: Output parser + validation (word count check, retry)
- Days 3-4: QA validator (11 dimensions, remediation loop)
- Day 5: Track changes generation

### Week 3: Refinement
- Days 1-2: Editor conversation workflow
- Days 3-4: Testing + bug fixes
- Day 5: Documentation

**Total: 3 weeks (realistic: 4 weeks with buffer)**

---

## QUESTIONS FOR CEO

These need your input before I start:

1. **Gemini API** — Do we have access? Need to set up billing?
2. **Cost budget** — ~$1-5 per manuscript. Acceptable?
3. **QA threshold** — Start at 9.5/10 or lower (9.0)?
4. **Test manuscript** — Use Tides of Time exclusively?
5. **Launch criteria** — What improvement % needed before production?
   - Current: 225 corrections @ 36% coverage
   - Target: 300+ corrections @ 50%+ coverage
6. **Client preference format** — Keep existing `PRH-India.md` or align with your house style format?
7. **MVP scope** — Ship Phase 1-2 only (orchestrator + Gemini) or include Phase 3 (full QA validator)?
8. **Remediation cycles** — Start with 1 and learn, or go straight to max 3?

---

## SUCCESS METRICS

### Technical
- ✅ No content loss (word count within 2%)
- ✅ Precision ≥ 95%
- ✅ QA score ≥ 9.5/10
- ✅ Processing < 5 minutes per manuscript
- ✅ Cost < $5 per manuscript

### Quality (vs Tides baseline)
- ✅ Corrections: 300+ (vs 225 current)
- ✅ Coverage: 50%+ (vs 36% current)
- ✅ Diacritics: 90%+ of applicable terms (vs ~25% current)
- ✅ Consistency: No contradictory corrections
- ✅ Scope discipline: No copyediting/rewriting

---

## RISK ASSESSMENT

### High Priority Risks

| Risk | Mitigation |
|------|------------|
| **We forget your architecture again** | Keep `architecture-from-meru/` as source of truth. Reference it, don't copy it. |
| **Gemini output inconsistent** | Structured output + validation + retry (3 attempts). |
| **QA scoring too strict** | Start lower (9.0), adjust based on data. |

### Medium Priority Risks

| Risk | Mitigation |
|------|------------|
| **Skill composition complex** | Start simple (base + language + client only). Add style guide/genre later. |
| **Scope creep** | Follow Elon philosophy: DELETE, SIMPLIFY. Build only what's in your design. |
| **Testing insufficient** | Integration test after each phase. Use Tides as regression test. |

---

## WHAT WE'RE NOT DOING

To stay focused (and follow Elon philosophy):

- ❌ Domain knowledge databases (LLM knows Sanskrit/British English/etc.)
- ❌ Spell-checkers or pattern matchers (LLM handles)
- ❌ Multi-agent orchestration (single Gemini call)
- ❌ Chunking (Gemini handles full manuscript)
- ❌ Complex memory systems
- ❌ Web UI (command-line first)
- ❌ Auto-applying corrections (human review required)
- ❌ Anything not in your architecture files

---

## TODAY'S LEARNINGS INCORPORATED

1. ✅ **Chunking causes inconsistency** → Solved with Gemini (no chunking)
2. ✅ **"Client says yes" = Apply it** → Built into client preference formatting
3. ✅ **Human proofreader: 630 changes, 69% editorial** → Scope discipline in QA validator
4. ✅ **Our 225 corrections at 36% coverage** → Target: 300+ with diacritics fix
5. ✅ **We kept forgetting** → Architecture external to implementation (can't forget what's in source files)

---

## THE COMMITMENT

**This is an implementation of YOUR design, not a new design.**

Every component maps to something in your architecture files:
- Orchestrator → `orchestrator.md`
- Base skill → `skills/base-proofreading/SKILL.md`
- 6-pass system → Executed by Gemini
- QA protocol → `qa_validator.py`
- Reliability improvements → `reliability-improvements.md`

**Source of truth:** `/architecture-from-meru/Editrix Proofreader/`  
**Implementation:** Code that reads those files and executes them  

**If we follow this plan, we can't forget — because the architecture is external to the implementation.**

---

## DELIVERABLES FOR YOUR REVIEW

1. **`IMPLEMENTATION_PLAN.md`** — Full technical plan (20KB, very detailed)
2. **`EXECUTIVE_SUMMARY.md`** — High-level summary (6KB, quick read)
3. **`TECHNICAL_MAPPING.md`** — Component-by-component mapping to your design (30KB, reference)
4. **`IMPLEMENTATION_CHECKLIST.md`** — Daily checklist to prevent drift (12KB, working document)

**Recommended reading order:**
1. Start with `EXECUTIVE_SUMMARY.md` (5 min read)
2. Skim `IMPLEMENTATION_PLAN.md` sections 1-3 (understand approach)
3. Review Questions for CEO (section 8)
4. If satisfied: approve to proceed
5. If concerns: read `TECHNICAL_MAPPING.md` for details

---

## NEXT STEPS

**Waiting for:**
1. ✅ Your review of this report
2. ✅ Your answers to the 8 questions
3. ✅ Your approval to proceed

**Then:**
1. I start Phase 1 (Skill Loader + Orchestrator)
2. Daily standup: I report progress, you catch any drift
3. Integration test after each phase
4. Final delivery in 3-4 weeks

---

## CONFIDENCE LEVEL

**95% confidence this is the right plan.**

**Why:**
- Every component traceable to your design
- Solves today's problems (chunking, client preferences)
- Follows lessons learned (Elon philosophy, trust LLM)
- Realistic timeline (4 weeks with buffer)
- Clear success metrics
- Risk mitigation in place

**The 5% uncertainty:** Gemini API access and cost. Need to verify we have it.

---

**Status:** ✅ Planning complete. Ready for CEO approval.

**Awaiting:** Your review and decision.

**Estimated start:** Immediately after approval.

**Estimated delivery:** 3-4 weeks from start.
