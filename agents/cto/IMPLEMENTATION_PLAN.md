# IMPLEMENTATION PLAN: Meru's Architecture + Gemini

**Date:** 27 January 2026  
**Owner:** CTO Agent  
**Status:** Draft for CEO Approval

---

## EXECUTIVE SUMMARY

We're rebuilding the proofreader from scratch using Meru's proven architecture and Gemini 1.5 Pro for long-context processing (no chunking).

**Key Insight:** We kept forgetting Meru's architecture because we never properly implemented it. This plan ensures we build what she designed, not what we think she designed.

---

## 1. WHAT MERU GAVE US

### 1.1 The Orchestrator (`orchestrator.md`)
- **Layered skill system:** Base skill + Language variety + Style guide + Genre + House style
- **Priority hierarchy:** House style > Style guide > Language variety > Base skill
- **Skill composition:** Load only what's needed based on document and client
- **Reference documents:** Load on-demand when specific situations arise

**Implementation implication:** We need a skill loader that composes prompts from multiple markdown files.

### 1.2 The Base Skill (`skills/base-proofreading/SKILL.md`)
This is 100% of the intelligence. Key components:

#### Core Principles
1. **No-Cut Mandate:** Never delete authorial content. Corrections are substitutions only.
2. **Consistency Principle:** Consistency > Correctness. Document must be internally consistent.
3. **Anti-Cutting Architecture:** Always output correction list (Before/After pairs with locations). NEVER output rewritten document.

#### The 6-Pass System
1. **Pass 1: Read for Sense** — Build understanding, note conventions
2. **Pass 2: Spelling, Grammar, Punctuation** — Mechanical correctness
3. **Pass 3: Internal Consistency** — Names, terms, numbers, hyphenation
4. **Pass 4: Formatting and Layout** — Headings, spacing, visual presentation
5. **Pass 5: Cross-References** — Footnotes, figures, page references
6. **Pass 6: Consistency Sweep** — Verify all corrections are internally consistent

#### The QA Protocol (Critical)
**Stage 1: No-Cut Precondition** (hard gate, infinite retries allowed)
- Verify every paragraph, sentence, content element present
- If content missing: reinstate immediately, repeat until clean

**Stage 2: Scoring Loop** (max 3 remediation cycles)
- Score 11 dimensions (1-10 each)
- Threshold: Overall ≥ 9.5 AND all dimensions ≥ 8.0
- If below threshold: targeted remediation per dimension
- After 3 cycles: deliver with Limitations Statement if threshold not met

**The 11 Dimensions:**
1. Completeness
2. Accuracy
3. Consistency
4. Scope Discipline
5. Judgment Calibration
6. Content Preservation (must be 10)
7. Voice Preservation
8. Style Sheet Quality
9. Output Clarity
10. Cross-Reference Accuracy
11. Formatting Integrity

#### Output Format
```
CORRECTION [location]
Category: [category]
Before: [exact original text]
After: [corrected text]

QUERY [location]
Issue: [description]
Question: [specific question]

OUT-OF-SCOPE FLAG [location]
Discipline: [copyediting / developmental editing]
Issue: [description]

STYLE SHEET
[Running log of every convention observed]
```

### 1.3 Reliability Improvements (`reliability-improvements.md`)
Based on actual production failure (chunk 05 captured 25K words of garbage):

**Priority 1 (Must Have):**
1. Word count sanity check (reject if deviation > 15%)
2. Retry mechanism (3 attempts with exponential backoff)
3. Circuit breaker on QC failure (halt if critical issues detected)

**Priority 2 (Nice to Have):**
4. Structured outputs (JSON mode or function calling)
5. Per-chunk approval mode
6. Content hash verification
7. Observability & alerting

---

## 2. WHAT WE LEARNED TODAY

### 2.1 The Chunking Problem
**Evidence:** 
- Chunk 1 found 50 corrections
- Chunk 2 found 0 corrections
- Overall: 225 corrections at 36% coverage
- Inconsistent quality across chunks

**Root cause:** Chunking breaks consistency. Different chunks make different decisions.

**Solution:** Use Gemini 1.5 Pro (2M token context) — process entire manuscript in one pass.

### 2.2 The Client Preference Problem
**Evidence:**
- Client file: `Diacritics: Yes` (explicit preference)
- Prompt: "When uncertain, query"
- Result: LLM queried ALL diacritics instead of applying them
- Human proofreader: 370 diacritics changes (59% of total)
- Us: Queried or low-confidence suggested them → not applied

**Root cause:** We treated explicit client preferences as "uncertain" territory.

**Solution:** When client has explicit preference, apply it confidently (severity: suggestion, confidence 0.85+). Don't query what's already decided.

### 2.3 The Human Proofreader Analysis
**630 changes total:**
- 194 (31%) genuine proofreading corrections
- 436 (69%) editorial workflow (comments, queries, style suggestions)

**Our 225 corrections:**
- 91 diacritics (high precision)
- 55 spelling (mechanical)
- 42 punctuation (mechanical)
- 22 formatting (mechanical)
- 15 consistency (conservative)

**Gap:** We're too conservative on scope. Need to trust Meru's 6-pass system + QA protocol.

---

## 3. THE IMPLEMENTATION

### 3.1 Architecture Overview

```
┌─────────────────────────────────────────────────────────────┐
│                     ORCHESTRATOR                            │
│  - Load skills based on document + client                   │
│  - Compose prompt from skill files                          │
│  - Apply priority hierarchy                                 │
└─────────────────────────────────────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────────┐
│                  SKILL LOADER                               │
│  - Read orchestrator.md for skill selection logic           │
│  - Load base-proofreading/SKILL.md (always)                 │
│  - Load language variety skill (AmE/BrE)                    │
│  - Load style guide skill (if specified)                    │
│  - Load genre skill (fiction/academic/etc.)                 │
│  - Load house style (client preferences)                    │
│  - Load reference docs (on-demand)                          │
└─────────────────────────────────────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────────┐
│                  GEMINI 1.5 PRO                             │
│  Context window: 2M tokens (~1M words)                      │
│  NO CHUNKING — Single pass over entire manuscript           │
│  Executes Meru's 6-pass system internally                   │
└─────────────────────────────────────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────────┐
│                  OUTPUT PARSER                              │
│  - Parse structured output (CORRECTION/QUERY/FLAG format)   │
│  - Validate no-cut precondition (word count, paragraphs)    │
│  - If validation fails: retry with explicit reinstatement   │
│  - Extract style sheet                                      │
└─────────────────────────────────────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────────┐
│                  QA VALIDATOR                               │
│  - Score 11 dimensions                                      │
│  - If < 9.5: trigger remediation loop (max 3 cycles)        │
│  - Track which dimensions need remediation                  │
│  - Generate Limitations Statement if threshold not met      │
└─────────────────────────────────────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────────┐
│                  TRACK CHANGES GENERATOR                    │
│  - Apply corrections to Word document                       │
│  - Generate editor query document                           │
│  - Output style sheet for future use                        │
└─────────────────────────────────────────────────────────────┘
```

### 3.2 File Structure

```
/Editrix/proofreader/
├── orchestrator.py          # Skill loading and composition
├── skill_loader.py          # Reads skill markdown files
├── gemini_proofreader.py    # Gemini API integration
├── output_parser.py         # Parse CORRECTION/QUERY/FLAG format
├── qa_validator.py          # 11-dimension scoring + remediation loop
├── track_changes.py         # Word document output (reuse existing)
├── config.py                # Configuration
├── main.py                  # Entry point
└── test_proofreader.py      # Integration tests

/Editrix/architecture-from-meru/Editrix Proofreader/
├── orchestrator.md          # Skill selection logic (Meru's design)
├── skills/
│   ├── base-proofreading/SKILL.md    # Core skill (ALWAYS loaded)
│   ├── american-english/SKILL.md     # Language variety
│   ├── british-english/SKILL.md      # Language variety
│   ├── chicago-manual/SKILL.md       # Style guide
│   ├── fiction/SKILL.md              # Genre
│   └── ... (other skills)
└── references/
    ├── role-definitions.md
    ├── typographic-conventions.md
    └── ... (loaded on-demand)

/Editrix/memory/clients/
├── PRH-India.md             # House style (client preferences)
└── ... (other clients)
```

### 3.3 Implementation Steps

#### Phase 1: Foundation (Week 1)
**Deliverable:** Skill loader that composes prompts from Meru's architecture

1. **Implement `skill_loader.py`**
   - Read markdown files from `architecture-from-meru/`
   - Parse frontmatter (skill metadata)
   - Combine skills according to priority hierarchy
   - Output: single composed prompt string

2. **Implement `orchestrator.py`**
   - Determine which skills to load based on:
     - Document metadata (language, genre)
     - Client preferences (style guide, house style)
   - Call skill_loader to compose final prompt
   - Handle skill conflicts using priority hierarchy

3. **Test skill loading**
   - Unit tests: verify each skill loads correctly
   - Integration test: verify priority hierarchy works
   - Edge cases: conflicting rules, missing skills

**Success criteria:**
- `orchestrator.compose_prompt(document, client)` returns correct skill composition
- Priority hierarchy enforced (house style > style guide > language > base)
- All of Meru's base skill content present in composed prompt

#### Phase 2: Gemini Integration (Week 1-2)
**Deliverable:** Working Gemini proofreader with full manuscript processing

1. **Implement `gemini_proofreader.py`**
   - Use `google-generativeai` SDK
   - Model: `gemini-1.5-pro` (2M token context)
   - Streaming enabled for long outputs
   - Token counting and cost tracking

2. **Implement output format enforcement**
   - Clear format specification in prompt
   - Examples of CORRECTION/QUERY/FLAG format
   - Emphasis on no-cut architecture

3. **Test on Tides of Time manuscript**
   - Full 62K word document
   - Verify no chunking needed
   - Track token usage and cost

**Success criteria:**
- Process 62K word manuscript in single pass
- Output follows CORRECTION/QUERY/FLAG format
- No content loss (word count within 2%)
- Cost < $5 per run (Gemini 1.5 Pro pricing)

#### Phase 3: Reliability Layer (Week 2)
**Deliverable:** Parser + validator with Meru's reliability improvements

1. **Implement `output_parser.py`**
   - Parse CORRECTION/QUERY/FLAG sections
   - Extract style sheet
   - Validate format compliance
   - **Word count sanity check** (reject if > 15% deviation)
   - **Structure verification** (paragraph count, sentence patterns)

2. **Implement retry mechanism**
   - On validation failure: retry up to 3 times
   - Exponential backoff: 2s, 4s, 8s
   - On final failure: preserve original + log error

3. **Implement `qa_validator.py`**
   - **Stage 1: No-Cut Precondition**
     - Verify every paragraph present
     - If content missing: trigger reinstatement retry (infinite)
   - **Stage 2: 11-Dimension Scoring**
     - Score each dimension 1-10
     - Identify weak dimensions (< 9.5)
     - Trigger remediation loop (max 3 cycles)
   - **Limitations Statement** if threshold not met after 3 cycles

4. **Test reliability**
   - Inject malformed output → verify rejection
   - Test word count inflation → verify retry
   - Test content loss → verify reinstatement
   - Test QA scoring → verify remediation loop

**Success criteria:**
- Malformed output rejected, retry triggered
- 15%+ word count deviation rejected
- Content loss detected and reinstated
- QA scoring produces 11-dimension report
- Remediation loop fixes weak dimensions

#### Phase 4: Track Changes Output (Week 2-3)
**Deliverable:** Word document with track changes

1. **Reuse `track_changes.py`** (existing implementation)
   - Adapt to CORRECTION/QUERY/FLAG format
   - Apply corrections as track changes
   - Generate separate query document

2. **Implement style sheet output**
   - Extract from LLM output
   - Format as standalone document
   - Save to client directory for future use

3. **Test on Tides of Time**
   - Compare output to human proofreader
   - Measure precision/recall
   - Verify all corrections applied correctly

**Success criteria:**
- Track changes document generated
- All corrections applied correctly
- Query document created
- Style sheet saved
- No content loss vs original

#### Phase 5: Editor Conversation (Week 3)
**Deliverable:** Query resolution workflow

1. **Implement query resolution**
   - Editor reviews queries
   - Decides: Apply / Reject / Modify
   - System learns: save to client preferences

2. **Test query workflow**
   - Present queries to editor
   - Apply decisions to document
   - Verify preference learning

**Success criteria:**
- Queries presented clearly
- Editor decisions applied correctly
- Preferences saved for future runs

---

## 4. KEY DECISIONS

### 4.1 Decisions We CAN Make

1. **Use Gemini 1.5 Pro** — 2M token context, no chunking needed
2. **Implement Meru's architecture exactly** — orchestrator + skills + QA protocol
3. **Structured output format** — CORRECTION/QUERY/FLAG as specified
4. **Reliability improvements** — word count check, retry, QA validator
5. **File structure** — keep Meru's architecture separate, reference it
6. **Programming language** — Python (existing codebase)

### 4.2 Decisions That Need CEO Input

1. **Gemini API key** — Do we have access? Need to set up?
2. **Cost budget** — Gemini 1.5 Pro costs ~$1-5 per 62K word manuscript. OK?
3. **QA threshold** — Is 9.5/10 the right threshold? Or should we start lower?
4. **Remediation cycle count** — Meru says max 3. Should we start with 1 and increase?
5. **Client preference format** — Keep existing `PRH-India.md` format or align with Meru's house style format?
6. **Test manuscript** — Use Tides of Time for testing? Or different manuscript?
7. **Launch criteria** — What quality level before we replace old proofreader?

---

## 5. TIMELINE

### Week 1: Foundation + Gemini Integration
- Day 1-2: Skill loader + orchestrator
- Day 3-4: Gemini integration
- Day 5: Test on Tides of Time

### Week 2: Reliability + Output
- Day 1-2: Output parser + validation
- Day 3-4: QA validator + remediation loop
- Day 5: Track changes output

### Week 3: Refinement
- Day 1-2: Editor conversation workflow
- Day 3-4: Testing + bug fixes
- Day 5: Documentation + handoff

**Total: 15 working days (3 weeks)**

**Realistic estimate with buffer: 4 weeks**

---

## 6. RISK ASSESSMENT

### 6.1 Technical Risks

| Risk | Probability | Impact | Mitigation |
|------|-------------|--------|------------|
| **Gemini context window insufficient** | Low | High | Test with Tides (62K words). Gemini handles 2M tokens = ~1M words. We're safe. |
| **Gemini output format inconsistent** | Medium | High | Use structured outputs (JSON mode). Validate + retry on malformed output. |
| **QA scoring too strict** | Medium | Medium | Start with lower threshold (9.0), increase as system improves. CEO decides. |
| **Skill composition logic complex** | Medium | Medium | Start simple (base + language + client only). Add style guide/genre later. |
| **Cost too high** | Low | Medium | Gemini is cheaper than Claude. ~$1-5 per manuscript. Monitor closely. |

### 6.2 Process Risks

| Risk | Probability | Impact | Mitigation |
|------|-------------|--------|------------|
| **We forget Meru's architecture again** | High | Critical | Keep `architecture-from-meru/` as source of truth. Reference it, don't copy it. |
| **Scope creep (adding features)** | Medium | High | Follow Elon philosophy: DELETE, SIMPLIFY. Build only what's in Meru's design. |
| **Over-engineering** | Medium | Medium | Start minimal (Phase 1-2 only). Add reliability in Phase 3 if needed. |
| **Testing insufficient** | Medium | High | Integration test after each phase. Use Tides as regression test. |

### 6.3 Business Risks

| Risk | Probability | Impact | Mitigation |
|------|-------------|--------|------------|
| **Output quality worse than current** | Low | High | Test against Tides baseline. Must match or exceed 225 corrections @ 36% coverage. |
| **Slower than current system** | Low | Medium | Single Gemini call faster than 30+ Claude chunks. Expect 2-5min total. |
| **Client rejects AI proofreading** | Low | High | Human review of queries required. Editor conversation workflow essential. |

---

## 7. SUCCESS METRICS

### 7.1 Technical Metrics

1. **No content loss** — Word count within 2% of original
2. **No false positives** — Precision ≥ 95% (verified on sample)
3. **QA score ≥ 9.5** — 11-dimension assessment passes
4. **Processing time < 5 minutes** — For 62K word manuscript
5. **Cost < $5 per manuscript** — Gemini pricing

### 7.2 Quality Metrics (vs Human Proofreader on Tides)

1. **Corrections found** — Target: 300+ (vs 225 current, 194 human proofreading)
2. **Coverage** — Target: 50%+ (vs 36% current)
3. **Diacritics handling** — Target: 90%+ of applicable terms (vs ~25% current)
4. **Consistency** — No contradictory corrections (measured manually)
5. **Scope discipline** — No copyediting/rewriting (verified on sample)

### 7.3 Process Metrics

1. **Query resolution rate** — ≥ 80% of queries resolved by editor
2. **Preference learning** — 50%+ of query decisions saved to client preferences
3. **Reproducibility** — Same manuscript → same corrections (deterministic output)
4. **Documentation** — All components documented, CEO can understand architecture

---

## 8. OPEN QUESTIONS FOR CEO

1. **Gemini API access** — Do we have it? Need to set up billing?
2. **Cost approval** — ~$1-5 per manuscript OK? (Much cheaper than Claude Opus chunks)
3. **QA threshold** — Start at 9.0 or 9.5? Increase over time?
4. **Test corpus** — Use Tides? Or different manuscript? Both?
5. **Launch criteria** — What % improvement needed before we replace old proofreader?
6. **Client preference format** — Keep existing or align with Meru's house style?
7. **Remediation cycles** — Start with 1 cycle and increase, or go straight to 3?
8. **Scope for MVP** — Ship Phase 1-2 only? Or include Phase 3 reliability?

---

## 9. REFERENCES

All source materials read and incorporated:

1. `/Users/clawdbotsandbox/clawd/Editrix/architecture-from-meru/Editrix Proofreader/orchestrator.md`
2. `/Users/clawdbotsandbox/clawd/Editrix/architecture-from-meru/Editrix Proofreader/skills/base-proofreading/SKILL.md`
3. `/Users/clawdbotsandbox/clawd/Editrix/architecture-from-meru/Editrix Proofreader/reliability-improvements.md`
4. `memory/2025-01-27.md` (Today's learnings)
5. `MEMORY.md` (Lessons learned)

---

## 10. APPENDIX: WHAT WE'RE NOT DOING

To keep this plan focused, we are explicitly NOT doing:

1. ❌ Building domain knowledge databases
2. ❌ Building spell-checkers or pattern matchers
3. ❌ Maintaining term protection lists
4. ❌ Multi-agent orchestration (single Gemini call handles everything)
5. ❌ Chunking (Gemini handles full manuscript)
6. ❌ Complex memory systems
7. ❌ Real-time collaboration features
8. ❌ Web UI for editors (command-line first, UI later if needed)
9. ❌ Auto-applying corrections (human review always required)
10. ❌ Style guide enforcement beyond consistency checking

**Why?** Because Meru's architecture doesn't include these. And because the LLM already knows everything we were going to build.

---

## FINAL NOTE

This is the implementation of Meru's design, not a new design.

Every component in this plan maps directly to something in her architecture files.

If we follow this plan, we will build what she designed — and we won't forget it again, because the source of truth is in `architecture-from-meru/`, not in our implementation.

**The implementation serves the architecture. Not the other way around.**

---

**Status:** Ready for CEO review and approval.

**Next step:** CEO reviews this plan, answers open questions, approves scope and timeline.

**After approval:** CTO begins Phase 1 (Skill Loader + Orchestrator).
