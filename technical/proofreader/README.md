# Editrix Proofreader Agent

**THIS IS THE ONLY PROOFREADER. DO NOT USE ANY OTHER FOLDER.**

---

## Quick Start

```bash
cd /Users/clawdbotsandbox/clawd/Editrix/proofreader-agent
export GOOGLE_API_KEY="your-key"
python3 src/main.py manuscript.docx
```

**Model:** `gemini-3-flash-preview` (hardcoded everywhere)

### Demo notes / fail-soft behavior

- **If `GOOGLE_API_KEY` is missing:** the UI `/upload` step will still accept and save the file, but **Pass-0 scoping is skipped** and you can proceed with **defaults** (a warning is shown and persisted in `scope.json`/`status.json`). Proofreading runs still require a valid API key.
- **Large PDFs:** PDF→text conversion is guarded (page cap + timeout). If it hits the guardrail, the run proceeds with **partial (or empty) extracted text** and a warning is recorded.

---

## What This Does

```
MANUSCRIPT IN
    ↓
PASS 0: Scoping
    - Asks editor questions (language, style guide, etc.)
    - Detects needed skills
    - Generates missing skills via LLM
    - Captures style fingerprint
    ↓
MANAGER
    - Chunks document (respects paragraphs)
    - Allocates tasks across 3 passes
    ↓
WORKERS (3 passes)
    - Process chunks with skills + SME context
    - Preserve author voice ("Instagram filter")
    ↓
QC AGENT
    - 11-dimension validation
    - 9.5/10 threshold
    - Circuit breaker for critical failures
    ↓
OUTPUT
    - Corrections (Before/After)
    - Queries (for editor)
    - SME Flags (for author)
    - Style Sheet
```

---

## Core Principles (NON-NEGOTIABLE)

1. **NO-CUT MANDATE** — Never delete content. Substitutions only.
2. **CONSISTENCY > CORRECTNESS** — Internal consistency overrides individual "correctness"
3. **STYLE FINGERPRINT** — Preserve author voice. "Same person, subtly better."
4. **SCOPE DISCIPLINE** — Proofreader ≠ Copyeditor. Correct errors, don't improve style.
5. **TRUST THE LLM** — Don't build spell-checkers. The LLM already knows.

---

## Skills (22 Total)

**Always loaded:** base-proofreading

**Language:** american-english, british-english

**Style Guides:** chicago-manual, new-harts-rules, ap-stylebook, apa-style, mla-handbook, guardian-style, economist-style, bluebook, mhra-style, ama-style, butchers-copyediting

**Genre:** fiction, academic, general-nonfiction, digital-content, multilingual-content

**Specialized:** comparative-proofreading, house-style, diacritics

**Self-learning:** If a skill is missing, the agent generates it.

---

## Files

```
src/
├── main.py                  ← Entry point
├── pass_zero_interactive.py ← Scoping + skill detection
├── manager.py               ← Chunking + task allocation
├── worker.py                ← Chunk processing with skills
├── qc_agent.py              ← 11-dimension validation
├── skill_loader.py          ← Loads skills by priority
├── skill_generator.py       ← Generates missing skills
├── orchestrator.py          ← Workflow coordinator
├── validation.py            ← All validation functions
├── retry.py                 ← Exponential backoff
└── [support files]

skills/                       ← 22 skills
tests/do-no-harm/            ← 14 test cases
```

---

## On Critical Failure

If something goes critically wrong:
1. Processing HALTS immediately
2. All work done so far is PRESERVED
3. Output shows exactly what completed
4. User gets: "Work completed before failure is shown below"

No work is ever lost.

---

## Testing Protocol

1. **Agent runs isolated** — Python code does the work, not Claude
2. **CTO monitors logs** — Verifies code execution
3. **Dual evaluation after:**
   - CTO: Technical (did code work correctly?)
   - CoS: Quality (1-10 vs human proofreader)

---

## DO NOT

- ❌ Use `/Editrix/proofreader-v2/` (old, abandoned)
- ❌ Build spell-checkers (LLM already knows)
- ❌ Change the model (it's gemini-3-flash-preview)
- ❌ Add skills without all 3 steps (architecture + file + implementation)
- ❌ Have Claude do the proofreading (agent must run independently)

---

*This agent was built 28 January 2026. Architecture from Meru.*
