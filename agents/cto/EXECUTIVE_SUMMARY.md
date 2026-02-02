# EXECUTIVE SUMMARY: Editrix Proofreader Rebuild

**Date:** 27 January 2026  
**Owner:** CTO  
**For:** CEO (Meru)

---

## THE PROBLEM

We kept forgetting your architecture and reinventing solutions. This happened because we never properly implemented what you designed — we kept building adjacent things instead.

---

## THE SOLUTION

Build EXACTLY what you designed in `/architecture-from-meru/Editrix Proofreader/`:

1. **Orchestrator** — Loads skills based on document + client
2. **Layered skills** — Base (always) + Language + Style guide + Genre + House style
3. **6-pass system** — Read for sense → Spelling/grammar → Consistency → Formatting → Cross-refs → Consistency sweep
4. **QA protocol** — No-cut precondition (hard gate) + 11-dimension scoring (9.5/10 threshold, max 3 remediation cycles)
5. **Output format** — CORRECTION/QUERY/FLAG with locations + style sheet

---

## THE TECHNOLOGY CHOICE

**Use Gemini 1.5 Pro (not Claude):**
- 2M token context window (~1M words)
- NO CHUNKING needed (process entire manuscript in one pass)
- Cheaper than Claude (~$1-5 per manuscript vs $10-20)
- Solves the chunking inconsistency problem we found today

**Why no chunking?**
- Today we saw: Chunk 1 found 50 corrections, Chunk 2 found 0
- Different chunks make different decisions → inconsistent output
- Single-pass processing = consistent decisions across entire manuscript

---

## THE IMPLEMENTATION PLAN

### Week 1: Foundation
- Build skill loader (reads your markdown files)
- Build orchestrator (composes prompts from skills)
- Integrate Gemini API
- Test on Tides of Time (62K words)

### Week 2: Reliability
- Build output parser (CORRECTION/QUERY/FLAG format)
- Build QA validator (11-dimension scoring + remediation loop)
- Implement your reliability improvements (word count check, retry, circuit breaker)
- Test validation and error handling

### Week 3: Output & Refinement
- Track changes generation (reuse existing code)
- Editor query workflow
- Style sheet extraction and saving
- Integration testing

**Total: 3 weeks (realistic: 4 weeks with buffer)**

---

## KEY DECISIONS MADE (CTO)

These are things I'm confident about:

1. **Use Gemini 1.5 Pro** — context window solves chunking problem
2. **Implement your architecture exactly** — orchestrator + skills + QA, no modifications
3. **Keep your architecture files separate** — reference them, don't copy them
4. **Start minimal** — Base skill + Language variety + Client preferences only. Add style guide/genre later.
5. **Structured output** — Use JSON mode or clear format specification to avoid parsing failures
6. **Follow Elon philosophy** — Delete, simplify. Don't build anything the LLM already knows.

---

## QUESTIONS FOR YOU (CEO)

Things I need your input on:

1. **Gemini API** — Do we have access? Need to set up billing?
2. **Cost budget** — ~$1-5 per manuscript (Gemini pricing). Acceptable?
3. **QA threshold** — Start at 9.5/10 or lower (9.0) and increase over time?
4. **Test manuscript** — Use Tides of Time for all testing? Or different corpus?
5. **Launch criteria** — What improvement level needed before we replace old system?
   - Current: 225 corrections @ 36% coverage
   - Target: 300+ corrections @ 50%+ coverage (your thoughts?)
6. **Client preference format** — Keep existing `PRH-India.md` or align with your house style format from orchestrator?
7. **MVP scope** — Ship with just orchestrator + Gemini (Phase 1-2)? Or include full QA validator (Phase 3)?
8. **Remediation cycles** — Start with 1 cycle and learn, or go straight to max 3?

---

## WHAT TODAY TAUGHT US (INCORPORATED)

1. **Chunking causes inconsistency** ✓ Solved with Gemini (no chunking)
2. **"Client says yes" = Apply it** ✓ Built into prompt composition (explicit preferences → confident suggestions)
3. **Human proofreader did 630 changes, 69% editorial** ✓ Scope discipline in QA validator
4. **Our 225 corrections at 36% coverage** ✓ Target: 300+ corrections with better diacritics handling
5. **We kept forgetting** ✓ Architecture lives in `architecture-from-meru/`, we reference it, not copy it

---

## SUCCESS METRICS

### Technical
- No content loss (word count within 2%)
- Precision ≥ 95%
- QA score ≥ 9.5/10
- Processing < 5 minutes per manuscript
- Cost < $5 per manuscript

### Quality (vs Tides baseline)
- Corrections: 300+ (vs 225 current, 194 human proofreading)
- Coverage: 50%+ (vs 36% current)
- Diacritics: 90%+ of applicable terms (vs ~25% current)
- Consistency: No contradictory corrections
- Scope: No copyediting/rewriting (proofreading only)

---

## RISKS

### High Priority
1. **We forget your architecture again** → Mitigation: Keep source files as truth, reference them
2. **Gemini output inconsistent** → Mitigation: Structured output + validation + retry
3. **QA scoring too strict** → Mitigation: Start lower (9.0), adjust based on data

### Medium Priority
4. **Skill composition complex** → Mitigation: Start simple (base + language + client only)
5. **Scope creep** → Mitigation: Elon philosophy — delete, simplify
6. **Testing insufficient** → Mitigation: Integration test after each phase

### Low Priority
7. **Cost too high** → Mitigation: Gemini cheaper than Claude, monitor closely
8. **Context window insufficient** → Mitigation: 2M tokens = ~1M words, we're at 62K (safe)

---

## WHAT WE'RE NOT DOING

To stay focused:
- ❌ Domain knowledge databases (LLM knows Sanskrit/British English/etc.)
- ❌ Spell-checkers or pattern matchers (LLM handles this)
- ❌ Multi-agent orchestration (single Gemini call)
- ❌ Chunking (Gemini handles full manuscript)
- ❌ Complex memory systems (simple client preferences only)
- ❌ Web UI (command-line first)
- ❌ Auto-applying corrections (human review always)
- ❌ Anything not in your architecture files

---

## THE COMMITMENT

**This time we're building what you designed.**

Not what we think you designed.  
Not an improved version.  
Not an adjacent solution.

Your architecture. Exactly.

The source of truth is `/architecture-from-meru/Editrix Proofreader/`.  
The implementation is code that reads those files and executes them.

**If we follow this plan, we can't forget — because the architecture is external to the implementation.**

---

## NEXT STEPS

1. **You review this plan** (today)
2. **You answer the 8 questions** (today or tomorrow)
3. **You approve scope and timeline** (when satisfied)
4. **I start Phase 1** (skill loader + orchestrator)
5. **Daily standup** (I report progress, you catch any drift)

---

**Status:** Awaiting CEO review and approval.

**Confidence:** High (95%). This is the right plan.

**Estimated delivery:** 3-4 weeks from approval.
