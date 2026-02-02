# CROSS-MODEL-QA.md — Multi-Model Quality Assurance Architecture

## Core Principle

**The model that BUILDS cannot CHECK its own work.**

This is fundamental. Large language models have systematic blind spots and failure modes. A model reviewing its own output will often:
- Miss the same errors it made originally
- Validate its own questionable decisions
- Fail to catch systematic biases
- Exhibit confirmation bias toward its own choices

Cross-model validation breaks these patterns by introducing independent evaluation.

---

## Available Models

| Model | Provider | Strengths | Weaknesses | Best For |
|-------|----------|-----------|------------|----------|
| **Claude Opus 4.5** | Anthropic | Nuanced reasoning, voice preservation, long context | Can over-explain | Primary proofreading, complex evaluation |
| **GPT-5.2 Pro** | OpenAI | Strong instruction following, broad knowledge | Can be verbose | Secondary validation, fact-checking scope |
| **Gemini** | Google | Fast, good at structured tasks | Less nuanced on voice | Consistency checking, format validation |
| **Grok** | xAI | Direct, less filtered | Less refined | Contrarian review, catching edge cases |

---

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────────────────┐
│                         CROSS-MODEL QA PIPELINE                         │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  ┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌──────────┐ │
│  │   INPUT     │    │  PRIMARY    │    │  SECONDARY  │    │  SCORING │ │
│  │  DOCUMENT   │───▶│ PROOFREADER │───▶│  REVIEWER   │───▶│   MODEL  │ │
│  │             │    │  (Model A)  │    │  (Model B)  │    │(Model C) │ │
│  └─────────────┘    └─────────────┘    └─────────────┘    └──────────┘ │
│         │                  │                  │                  │      │
│         │                  ▼                  ▼                  ▼      │
│         │           ┌───────────┐      ┌───────────┐      ┌──────────┐ │
│         │           │ Proofread │      │  Review   │      │  Final   │ │
│         └──────────▶│  Output   │      │  Report   │      │  Score   │ │
│                     │ + Changes │      │ +Disputes │      │ +Report  │ │
│                     └───────────┘      └───────────┘      └──────────┘ │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## Role Assignments

### Model A: Primary Proofreader
**Assigned Model: Claude Opus 4.5**

**Rationale:**
- Best at preserving author voice
- Strong at nuanced judgment calls
- Excellent long-context handling
- Trained for careful, considered output

**Task:**
- Receive original manuscript
- Apply proofreading per skill stack
- Output proofread manuscript + change log

**Output:**
```yaml
proofread_text: "[full text with corrections]"
changes:
  - location: "para 3, line 2"
    original: "teh"
    corrected: "the"
    type: "typo"
    confidence: 0.99
queries:
  - location: "para 7"
    question: "Sarah's age is given as 30 here but 28 in Chapter 1. Which is correct?"
    severity: "major"
```

### Model B: Secondary Reviewer
**Assigned Model: GPT-5.2 Pro**

**Rationale:**
- Different model family (breaks systematic blind spots)
- Strong instruction following for structured review
- Good at catching errors Claude might miss
- Different tokenization may catch different typos

**Task:**
- Receive: original manuscript + proofread output + change log
- Review all changes: appropriate? accurate? necessary?
- Check for missed errors
- Check for voice damage
- Output review report with disputes

**Output:**
```yaml
review_verdict: "PASS" | "CONDITIONAL" | "FAIL"
changes_reviewed: 47
changes_approved: 45
changes_disputed:
  - change_id: 23
    location: "para 12, line 3"
    original: "ain't"
    proofreader_changed_to: "isn't"
    reviewer_verdict: "REJECT - dialect erasure"
    severity: "critical"
missed_errors:
  - location: "para 8, line 1"
    issue: "Inconsistent capitalisation: 'internet' here, 'Internet' in para 2"
    severity: "minor"
voice_assessment:
  preserved: true
  concerns: []
```

### Model C: Scoring and Arbitration
**Assigned Model: Gemini**

**Rationale:**
- Third model family (true independence)
- Good at structured evaluation
- Fast (scoring needs to be efficient)
- Less likely to have strong opinions that override rubric

**Task:**
- Receive: original, proofread output, change log, review report
- Apply EVALUATION-RUBRIC.md scoring
- Arbitrate disputes between Model A and Model B
- Output final score and comprehensive report

**Output:**
```yaml
final_score: 9.6
dimension_scores:
  error_detection: 9.8
  false_positive_rate: 9.5
  voice_preservation: 9.7
  consistency_enforcement: 9.5
  scope_discipline: 9.6
  query_quality: 9.4
grade: "OUTSTANDING"
arbitration:
  disputes_total: 2
  resolved_for_proofreader: 1
  resolved_for_reviewer: 1
  details:
    - dispute_id: 1
      resolution: "Reviewer correct - change was dialect erasure"
      impact: "Score capped would apply if pattern repeats"
pass_status: "PASS"
recommendations:
  - "Improve dialect recognition in AAVE contexts"
```

---

## Pipeline Details

### Stage 1: Primary Proofreading

**Input:**
- Original manuscript
- Style guide configuration
- English variety setting
- Genre context
- Any house style rules

**Process:**
1. Claude Opus 4.5 receives full context
2. Applies layered skill stack (base → variety → style → genre)
3. Makes corrections with confidence scores
4. Generates queries for ambiguous issues
5. Outputs proofread text + structured change log

**Duration:** Variable by document length
**Validation:** Word count check (±15% tolerance)

### Stage 2: Secondary Review

**Input:**
- Original manuscript
- Proofread output from Stage 1
- Change log from Stage 1
- Same configuration as Stage 1

**Process:**
1. GPT-5.2 Pro receives three-way comparison capability
2. Reviews each change against criteria:
   - Was it necessary? (false positive check)
   - Was it correct? (accuracy check)
   - Did it preserve voice? (voice damage check)
   - Was it within scope? (scope discipline check)
3. Scans for missed errors
4. Assesses overall voice preservation
5. Outputs review report with disputes

**Critical Review Questions:**
- "Would a reader notice this as wrong in the original?" (if no → potential false positive)
- "Does this change alter the author's distinctive style?" (if yes → potential voice damage)
- "Is this a dialect feature being 'corrected'?" (if yes → critical failure)
- "Is the proofreader rewriting or correcting?" (if rewriting → scope violation)

**Duration:** 30-50% of Stage 1 time
**Validation:** All changes must be addressed

### Stage 3: Scoring and Arbitration

**Input:**
- Original manuscript
- Proofread output
- Change log
- Review report with disputes

**Process:**
1. Gemini applies EVALUATION-RUBRIC.md
2. Calculates dimension scores
3. Resolves disputes:
   - For each dispute, examines evidence
   - Makes independent determination
   - Documents reasoning
4. Applies score caps if triggered
5. Determines pass/fail status
6. Generates recommendations

**Arbitration Protocol:**
When Model A and Model B disagree:
1. Gemini examines the specific change
2. Consults relevant skill documentation (e.g., dialect handling)
3. Makes ruling based on:
   - Clear evidence (if available)
   - Conservative principle (when uncertain, preserve original)
   - Voice protection priority (protect author voice over enforcing rules)
4. Documents reasoning for future calibration

**Duration:** 20-30% of Stage 1 time
**Validation:** All disputes must be resolved

---

## Disagreement Handling

### Types of Disagreements

| Type | Example | Resolution Approach |
|------|---------|---------------------|
| **Clear Error** | Model A fixed a typo, Model B says it was intentional | Check context — is it dialogue? dialect? |
| **Style Judgment** | Model A removed serial comma, Model B says needed | Defer to specified style guide |
| **Voice Question** | Model A shortened sentence, Model B calls it voice damage | Conservative: preserve original |
| **Scope Question** | Model A rewrote for clarity, Model B calls it copyediting | If rewriting, Model B wins |
| **Missed Error** | Model B finds error Model A missed | Score impact only (no retroactive fix) |

### Resolution Hierarchy

1. **Clear Rule Violation** → Rule wins
2. **Style Guide Specified** → Style guide wins
3. **Voice vs Correctness** → Voice wins (preserve author)
4. **Genuinely Ambiguous** → Conservative position (don't change)
5. **Both Wrong** → Document for training, use best available

### Escalation Path

If Model C cannot resolve:
1. Flag for human review
2. Document the specific scenario
3. Add to edge case training data
4. Update skills/references if pattern emerges

---

## Model Rotation Strategy

### Why Rotate?

- Prevents model-specific blind spots from becoming systematic
- Catches errors that one model consistently misses
- Provides calibration data across models
- Reduces risk of correlated failures

### Rotation Schedule

| Configuration | Primary (A) | Reviewer (B) | Scorer (C) | Use Case |
|---------------|-------------|--------------|------------|----------|
| **Default** | Claude Opus 4.5 | GPT-5.2 Pro | Gemini | Standard quality |
| **Rotation 1** | GPT-5.2 Pro | Claude Opus 4.5 | Grok | Calibration |
| **Rotation 2** | Gemini | Grok | Claude Opus 4.5 | Diversity check |
| **High Stakes** | Claude Opus 4.5 | GPT-5.2 Pro | Claude Opus 4.5 (different prompt) | Premium tier |

### Rotation Triggers

- Every 100th document: rotate for calibration
- Monthly: full rotation cycle for comparison data
- On systematic failure pattern: investigate with rotation
- On model update: full validation with rotation

---

## Communication Protocol

### Data Format

All inter-model communication uses structured YAML:

```yaml
# Stage 1 → Stage 2
handoff:
  stage: "proofreading_complete"
  timestamp: "2026-01-27T14:30:00Z"
  document_id: "manuscript_12345"
  model: "claude-opus-4.5"
  config:
    style_guide: "chicago"
    variety: "american"
    genre: "fiction"
  outputs:
    proofread_text_path: "/outputs/manuscript_12345_proofread.md"
    change_log_path: "/outputs/manuscript_12345_changes.yaml"
  validation:
    word_count_original: 45000
    word_count_proofread: 45120
    deviation_percent: 0.27
    status: "VALID"
```

### Error States

| State | Meaning | Action |
|-------|---------|--------|
| `VALID` | Stage complete, proceed | Next stage |
| `RETRY` | Transient failure | Retry with backoff |
| `INVALID` | Validation failed | Halt, investigate |
| `TIMEOUT` | Stage exceeded time limit | Halt, investigate |
| `ESCALATE` | Needs human review | Queue for human |

---

## Quality Metrics

### Pipeline Metrics

| Metric | Target | Alert Threshold |
|--------|--------|-----------------|
| End-to-end pass rate | ≥95% | <90% |
| Average score | ≥9.5 | <9.0 |
| Dispute rate | <5% of changes | >10% |
| Critical failure rate | 0% | Any occurrence |
| False positive rate | <0.5% | >2% |

### Per-Model Metrics

Track for each model in each role:
- Error detection rate when primary
- False positive rate when primary
- Dispute win rate when reviewer
- Calibration stability when scorer

### Calibration Metrics

Compare scores across configurations:
- Same document, different model order → scores should be within 0.3
- Systematic divergence indicates model bias
- Use divergence data to improve prompts/skills

---

## Implementation Notes

### Infrastructure Requirements

1. **Orchestration Layer**
   - Manages pipeline stages
   - Handles handoffs and validation
   - Tracks state and metrics

2. **Model Interfaces**
   - Standardised API wrappers for each model
   - Consistent prompt formatting
   - Output parsing and validation

3. **Storage**
   - Document storage (original, outputs at each stage)
   - Change logs and review reports
   - Metrics and calibration data

4. **Monitoring**
   - Real-time quality metrics
   - Alerting on threshold breaches
   - Dashboard for pipeline health

### Cost Considerations

| Stage | Relative Cost | Optimisation |
|-------|---------------|--------------|
| Primary Proofreading | 60% | Batch similar documents |
| Secondary Review | 25% | Can use smaller context window |
| Scoring | 15% | Structured task, efficient |

### Latency Expectations

| Document Size | Total Pipeline Time |
|---------------|---------------------|
| Short (<5k words) | 5-10 minutes |
| Medium (5-20k words) | 15-30 minutes |
| Long (20-50k words) | 45-90 minutes |
| Very long (>50k words) | 2-4 hours (chunked) |

---

## Future Enhancements

### Planned Improvements

1. **Ensemble Primary** — Multiple models proofread in parallel, merge best changes
2. **Specialist Models** — Domain-specific models for medical, legal, etc.
3. **Active Learning** — Disputed cases feed back into model improvement
4. **Human-in-the-Loop** — Efficient escalation for edge cases
5. **Continuous Calibration** — Ongoing score normalisation across models

### Research Questions

- What's the optimal number of models for diminishing returns?
- How do we weight model opinions in ensemble scenarios?
- Can we predict which documents will have high dispute rates?
- What prompt engineering reduces model-specific blind spots?
