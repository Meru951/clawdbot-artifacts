# IMPLEMENTATION CHECKLIST

Use this checklist during implementation to ensure we stay aligned with Meru's architecture.

---

## BEFORE STARTING

- [ ] Read `orchestrator.md` (Meru's design)
- [ ] Read `skills/base-proofreading/SKILL.md` (complete skill)
- [ ] Read `reliability-improvements.md` (from production failure)
- [ ] Read `memory/2025-01-27.md` (today's learnings)
- [ ] Read `MEMORY.md` (lessons learned)

**If you skip these, you WILL reinvent solutions.**

---

## PHASE 1: SKILL LOADER + ORCHESTRATOR

### Skill Loader (`skill_loader.py`)

- [ ] Read markdown files from `architecture-from-meru/Editrix Proofreader/skills/`
- [ ] Parse frontmatter (skill metadata)
- [ ] Return skill content as string
- [ ] Handle missing files gracefully (log warning, continue)
- [ ] Test: Load `base-proofreading/SKILL.md` successfully
- [ ] Test: Load `british-english/SKILL.md` successfully
- [ ] Test: All skills in directory can be loaded

### Orchestrator (`orchestrator.py`)

- [ ] Determine which skills to load based on:
  - [ ] Document metadata (language, genre)
  - [ ] Client preferences (style guide, house style)
- [ ] Load base skill (ALWAYS)
- [ ] Load language variety skill (required)
- [ ] Load style guide skill (if specified)
- [ ] Load genre skill (if applicable)
- [ ] Format house style from client preferences
- [ ] Combine skills in priority order:
  - [ ] Base skill (lowest priority)
  - [ ] Language variety
  - [ ] Style guide
  - [ ] House style (highest priority)
- [ ] Test: Compose prompt with base + British English
- [ ] Test: Compose prompt with base + British English + Chicago
- [ ] Test: Compose prompt with base + British English + Chicago + Fiction
- [ ] Test: House style overrides conflicting rules
- [ ] Test: Priority hierarchy enforced

### Client Preference Formatting (the "client says yes" fix)

- [ ] When `diacritics=yes`: Explicit instruction to apply confidently
- [ ] When `diacritics=yes`: Severity = suggestion, confidence = 0.85+
- [ ] When `diacritics=yes`: Do NOT query (client already decided)
- [ ] When `diacritics=no`: Explicit instruction to NOT add diacritics
- [ ] When `diacritics=None`: Query to set preference
- [ ] Apply same logic to all explicit preferences (spelling, serial comma, etc.)
- [ ] Test: Diacritics=yes → LLM applies them (not queries)
- [ ] Test: Spelling=British → LLM applies British spelling confidently

---

## PHASE 2: GEMINI INTEGRATION

### Gemini Setup (`gemini_proofreader.py`)

- [ ] Install `google-generativeai` SDK
- [ ] Configure API key from environment
- [ ] Use model: `gemini-1.5-pro`
- [ ] Enable streaming for long outputs
- [ ] Set temperature: 0.2 (low for consistency)
- [ ] Set max_output_tokens: 8192 (large for comprehensive output)
- [ ] Test: Can connect to Gemini API
- [ ] Test: Can generate simple completion

### Prompt Construction

- [ ] Include composed skills from orchestrator
- [ ] Explicit instruction: Follow 6-pass system
- [ ] Explicit instruction: Output CORRECTION/QUERY/FLAG format
- [ ] Explicit instruction: Never delete authorial content
- [ ] Explicit instruction: Consistency > Correctness
- [ ] Explicit instruction: Perform QA protocol (11 dimensions)
- [ ] Include manuscript text
- [ ] Test: Prompt includes all base skill content
- [ ] Test: Prompt includes client preferences
- [ ] Test: Prompt format is clear and unambiguous

### Single-Pass Processing (No Chunking)

- [ ] Load entire manuscript into single prompt
- [ ] NO chunking logic
- [ ] NO chunk merging logic
- [ ] NO chunk boundary handling
- [ ] Gemini processes entire manuscript in one call
- [ ] Test: 62K word manuscript fits in context window
- [ ] Test: Token count within limits (< 2M tokens)
- [ ] Monitor: Cost per manuscript run

---

## PHASE 3: OUTPUT PARSING + VALIDATION

### Output Parser (`output_parser.py`)

- [ ] Parse CORRECTION blocks (location, category, before, after)
- [ ] Parse QUERY blocks (location, issue, question)
- [ ] Parse OUT-OF-SCOPE FLAG blocks (location, discipline, issue)
- [ ] Parse STYLE SHEET section
- [ ] Parse QUALITY ASSESSMENT scores (11 dimensions)
- [ ] Test: Parse well-formed output correctly
- [ ] Test: Handle missing sections gracefully
- [ ] Test: Extract all corrections
- [ ] Test: Extract all queries
- [ ] Test: Extract style sheet

### Word Count Sanity Check (Meru's Priority 1)

- [ ] Compare input word count vs output word count
- [ ] Reject if deviation > 15%
- [ ] Log warning with exact deviation %
- [ ] Test: 10% deviation → passes
- [ ] Test: 20% deviation → fails
- [ ] Test: Edge case: empty input

### Orchestration Marker Detection (from chunk 05 failure)

- [ ] Detect "DELEGATE TO:"
- [ ] Detect "[AWAITING WORKER OUTPUT]"
- [ ] Detect "[PASTE ORIGINAL MANUSCRIPT...]"
- [ ] Detect "I can do this, but I can't actually"
- [ ] If 2+ markers found: reject output
- [ ] Test: Clean output → passes
- [ ] Test: Output with orchestration markers → fails

### Retry Mechanism (Meru's Priority 1)

- [ ] On validation failure: retry up to 3 times
- [ ] Exponential backoff: 2s, 4s, 8s
- [ ] Log each retry attempt
- [ ] On final failure: raise error (don't silently fail)
- [ ] Test: 1st attempt fails, 2nd succeeds → returns result
- [ ] Test: All 3 attempts fail → raises error
- [ ] Test: Backoff timing is correct

---

## PHASE 4: QA VALIDATOR

### Stage 1: No-Cut Precondition (`qa_validator.py`)

- [ ] Verify paragraph count (original vs reconstructed)
- [ ] Verify word count (original vs reconstructed)
- [ ] Verify no content deleted
- [ ] If content missing: trigger reinstatement
- [ ] Infinite retry allowed for reinstatement
- [ ] MUST pass before proceeding to Stage 2
- [ ] Test: All content present → passes
- [ ] Test: Content missing → triggers reinstatement

### Stage 2: 11-Dimension Scoring

- [ ] Parse scores from LLM output
- [ ] Validate all 11 dimensions present:
  - [ ] Completeness
  - [ ] Accuracy
  - [ ] Consistency
  - [ ] Scope Discipline
  - [ ] Judgment Calibration
  - [ ] Content Preservation (must be 10.0)
  - [ ] Voice Preservation
  - [ ] Style Sheet Quality
  - [ ] Output Clarity
  - [ ] Cross-Reference Accuracy
  - [ ] Formatting Integrity
- [ ] Calculate overall score (arithmetic mean)
- [ ] Test: Extract scores correctly
- [ ] Test: Calculate overall correctly

### Remediation Loop

- [ ] If overall < 9.5 OR any dimension < 8.0 → remediate
- [ ] Identify weak dimensions
- [ ] Log which dimensions need remediation
- [ ] Re-score after remediation
- [ ] Max 3 remediation cycles
- [ ] If still below threshold after 3 cycles → deliver with Limitations Statement
- [ ] Test: Score 9.6 → passes immediately
- [ ] Test: Score 9.2 → triggers remediation
- [ ] Test: Still 9.2 after 3 cycles → Limitations Statement generated

### Limitations Statement

- [ ] List weak dimensions and their scores
- [ ] Explain what each weak dimension means
- [ ] Recommend actions (manual review, copyediting, etc.)
- [ ] Include in final output
- [ ] Test: Generated when threshold not met
- [ ] Test: Contains actionable recommendations

---

## PHASE 5: TRACK CHANGES OUTPUT

### Word Document Generation (`track_changes.py`)

- [ ] Reuse existing implementation
- [ ] Adapt to CORRECTION/QUERY/FLAG format
- [ ] Apply corrections as track changes
- [ ] Mark deletions (should be rare/none due to no-cut mandate)
- [ ] Mark insertions
- [ ] Mark substitutions
- [ ] Test: Corrections applied correctly
- [ ] Test: Track changes visible in Word
- [ ] Test: No content loss

### Query Document

- [ ] Generate separate document for queries
- [ ] Include location, issue, question
- [ ] Format for editor review
- [ ] Test: All queries included
- [ ] Test: Clear and actionable

### Style Sheet Output

- [ ] Extract from LLM output
- [ ] Format as standalone document
- [ ] Save to client directory for future use
- [ ] Test: Style sheet saved correctly
- [ ] Test: Can be loaded for next run

---

## VERIFICATION (EVERY PHASE)

### Code Quality

- [ ] All functions have docstrings
- [ ] All classes have clear purpose
- [ ] No hardcoded paths (use config)
- [ ] No magic numbers (use named constants)
- [ ] Logging at appropriate levels (debug, info, warning, error)
- [ ] Error messages are actionable

### Testing

- [ ] Unit tests for each component
- [ ] Integration test for end-to-end flow
- [ ] Regression test: Tides of Time manuscript
- [ ] Edge case tests: empty input, malformed input, very long input
- [ ] Performance test: time and cost per manuscript

### Documentation

- [ ] README updated with new architecture
- [ ] Code comments explain WHY not WHAT
- [ ] Examples of usage
- [ ] Troubleshooting guide for common errors

### Alignment with Meru's Design

- [ ] Every component maps to something in her architecture
- [ ] No components added that aren't in her design
- [ ] No components removed that are in her design
- [ ] Priority hierarchy enforced correctly
- [ ] Output format matches exactly

---

## RED FLAGS (STOP IF YOU SEE THESE)

### 🚨 You're Reinventing, Not Implementing

- [ ] Building domain knowledge databases
- [ ] Building spell-checkers or pattern matchers
- [ ] Building multi-agent orchestration
- [ ] Implementing chunking logic
- [ ] Creating new prompt structures not in Meru's files

**If you're building these: STOP. You've drifted.**

### 🚨 You're Over-Engineering

- [ ] Complex memory systems
- [ ] Real-time collaboration
- [ ] Web UI (we're command-line first)
- [ ] Auto-applying corrections (human review required)
- [ ] Features not in Meru's design

**If you're building these: STOP. Follow Elon philosophy: DELETE.**

### 🚨 You're Under-Engineering

- [ ] Skipping QA protocol
- [ ] Skipping validation
- [ ] No retry logic
- [ ] No word count check
- [ ] No logging

**If you're skipping these: STOP. They're in Meru's design.**

---

## FINAL GATE (BEFORE DELIVERY)

### Functional Tests

- [ ] Run on Tides of Time (62K words)
- [ ] Processing completes successfully
- [ ] Output contains corrections in CORRECTION format
- [ ] Output contains queries in QUERY format
- [ ] Output contains style sheet
- [ ] Output contains QA scores
- [ ] Word document generated with track changes
- [ ] Query document generated
- [ ] Style sheet saved to client directory

### Quality Tests (vs Baseline)

- [ ] Corrections ≥ 225 (our baseline)
- [ ] Target: 300+ corrections (with diacritics fix)
- [ ] No content loss (word count within 2%)
- [ ] No contradictory corrections
- [ ] Scope discipline: no copyediting/rewriting
- [ ] QA score ≥ 9.5 (or Limitations Statement if not)

### Performance Tests

- [ ] Processing time < 5 minutes
- [ ] Cost < $5 per manuscript
- [ ] Token usage logged and reasonable
- [ ] No errors or warnings in logs

### Architecture Alignment

- [ ] Every component traceable to Meru's design
- [ ] `TECHNICAL_MAPPING.md` updated if any changes
- [ ] No drift from original plan
- [ ] CEO can understand the architecture

---

## COMPLETION CRITERIA

**This implementation is complete when:**

1. ✅ All phases delivered and tested
2. ✅ Tides of Time processes successfully
3. ✅ Output quality ≥ baseline (225 corrections, 36% coverage)
4. ✅ QA score ≥ 9.5 (or Limitations Statement generated)
5. ✅ All components map to Meru's architecture
6. ✅ Documentation complete and clear
7. ✅ CEO approves for production use

**NOT complete if:**

- ❌ "Files created but not tested"
- ❌ "Theoretically works but haven't run it"
- ❌ "Most of it works except..."
- ❌ "Just need to fix one more thing..."

**Remember the Verification Rule from MEMORY.md:**

> Before reporting ANYTHING as "complete":
> 1. RUN the code yourself
> 2. VERIFY it produces correct output
> 3. SHOW the evidence (command + output)

---

**Use this checklist every day. Check off items as you complete them. Don't skip.**

**If you find yourself going off-checklist: STOP. Refer back to Meru's architecture files.**
