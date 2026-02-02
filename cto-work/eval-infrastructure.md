# Evaluation Infrastructure
## Editrix — Measuring What Matters

*"If you can't measure it, you can't improve it." — This doc defines how we measure agent quality.*

---

## CORE PRINCIPLE

**Evaluation is not optional. Every deploy runs against the eval harness. No exceptions.**

---

## THE GOLD DATASET

### Requirements

| Attribute | Spec |
|-----------|------|
| Size | 50+ manuscripts (minimum) |
| Source | Real publisher jobs (with permission) |
| Diversity | Fiction, non-fiction, multiple genres, varying quality |
| Ground truth | Human-edited "correct" versions |
| Annotations | Error locations, edit types, difficulty ratings |

### Dataset Structure

```
/eval-dataset/
  /manuscripts/
    /001-romance-novel/
      raw.docx           # Original manuscript
      edited.docx        # Human-edited version
      style-guide.md     # Style rules applied
      annotations.json   # Error locations, categories
      metadata.json      # Genre, length, difficulty
    /002-business-book/
      ...
  /style-guides/
    chicago.md
    ap.md
    house-style-penguin.md
    ...
  /evaluation-results/
    2026-01-26-baseline.json
    2026-02-01-v1.1.json
    ...
```

### Curation Criteria

1. **Permission secured** — Publisher/author consent for eval use
2. **Pre/post pairs** — Raw + human-edited versions
3. **Style documented** — Which style guide was applied
4. **Errors annotated** — What was wrong, what was fixed
5. **Representative** — Covers common failure modes

---

## METRICS DEFINITIONS

### Primary Metrics (Report Every Run)

| Metric | Definition | Calculation | Target |
|--------|------------|-------------|--------|
| **Acceptance Rate** | % of agent edits accepted without human change | `accepted_edits / total_edits × 100` | >85% |
| **Edits-to-Accept** | Human changes required after agent pass | Count of human overrides/additions | <50 per MS |
| **Critical Error Rate** | Meaning changes, hallucinations, deletions | Count per manuscript | 0 |
| **Major Error Rate** | Consistency failures, style violations | Count per manuscript | <5 |
| **Minor Error Rate** | Suboptimal but acceptable changes | Count per manuscript | <20 |

### Secondary Metrics (Track Weekly)

| Metric | Definition | Calculation |
|--------|------------|-------------|
| **Time per Manuscript** | Wall clock time from upload to output | End - Start |
| **Cost per Manuscript** | API costs + compute | Sum of provider costs |
| **Confidence Calibration** | When we say 90% confident, are we right 90%? | Accuracy at each confidence bucket |
| **Miss Rate** | Errors in original that agent didn't catch | `missed / total_original_errors × 100` |
| **False Positive Rate** | "Corrections" that weren't errors | `false_edits / total_edits × 100` |

### Derived Metrics (Monthly)

| Metric | Definition |
|--------|------------|
| **Net Quality Score** | `Acceptance Rate - (Critical×10 + Major×3 + Minor×1)` |
| **Efficiency Ratio** | `Human time saved / Agent time spent` |
| **ROI per Manuscript** | `(Human cost - Agent cost) / Agent cost` |

---

## EVAL HARNESS ARCHITECTURE

```
┌─────────────────────────────────────────────────────────────┐
│                     EVAL HARNESS                             │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌──────────┐    ┌──────────┐    ┌──────────┐              │
│  │  Gold    │───▶│  Agent   │───▶│  Diff    │              │
│  │ Dataset  │    │  Under   │    │  Engine  │              │
│  │          │    │  Test    │    │          │              │
│  └──────────┘    └──────────┘    └──────────┘              │
│                                        │                     │
│                                        ▼                     │
│                              ┌──────────────┐               │
│                              │   Scorer     │               │
│                              │              │               │
│                              │ - Acceptance │               │
│                              │ - Errors     │               │
│                              │ - Confidence │               │
│                              └──────────────┘               │
│                                        │                     │
│                                        ▼                     │
│                              ┌──────────────┐               │
│                              │   Report     │               │
│                              │   Generator  │               │
│                              └──────────────┘               │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

### Components

1. **Gold Dataset Loader** — Reads manuscripts, ground truth, annotations
2. **Agent Runner** — Executes current agent version against inputs
3. **Diff Engine** — Compares agent output to ground truth
4. **Scorer** — Calculates all metrics
5. **Report Generator** — Outputs JSON + human-readable summary
6. **Regression Detector** — Flags if metrics worse than baseline

---

## CI/CD INTEGRATION

### On Every PR

```yaml
eval:
  - run: python eval_harness.py --dataset=gold --quick
  - assert: critical_errors == 0
  - assert: acceptance_rate >= baseline - 2%
  - report: post to PR as comment
```

### On Every Deploy

```yaml
eval:
  - run: python eval_harness.py --dataset=gold --full
  - store: results to /evaluation-results/
  - alert: if regression detected
  - dashboard: update metrics dashboard
```

### Weekly

```yaml
eval:
  - run: python eval_harness.py --dataset=gold --full --with-calibration
  - report: generate weekly quality report
  - review: schedule QA meeting if issues
```

---

## CONFIDENCE CALIBRATION

### The Problem

Agent says "90% confident" — but is it actually right 90% of the time?

### The Solution

1. **Bucket all predictions by confidence level** (0-50%, 50-70%, 70-90%, 90-100%)
2. **Measure actual accuracy in each bucket**
3. **Adjust confidence thresholds** until calibrated

### Calibration Table

| Confidence Bucket | Predicted Accuracy | Actual Accuracy | Calibrated? |
|-------------------|-------------------|-----------------|-------------|
| 90-100% | 95% | TBD | |
| 70-90% | 80% | TBD | |
| 50-70% | 60% | TBD | |
| 0-50% | 25% | TBD | |

### Action

- If 90%+ confidence bucket has <85% accuracy → **recalibrate or tighten threshold**
- If 50-70% bucket has >80% accuracy → **can auto-accept more**

---

## HUMAN EVALUATION PROTOCOL

*For subjective quality (voice, tone, readability):*

### Blind Review

1. Present editor with original + two edits (agent vs human, unlabeled)
2. Editor picks which is better (or tie)
3. Track: Win rate, preference strength

### Rubric Scoring

| Dimension | 1 (Poor) | 3 (Acceptable) | 5 (Excellent) |
|-----------|----------|----------------|---------------|
| Consistency | Multiple inconsistencies remain | Minor issues | Perfectly consistent |
| Voice preservation | Voice noticeably changed | Mostly preserved | Indistinguishable from author |
| Edit quality | Many unnecessary/wrong edits | Some suboptimal | Every edit justified |
| Completeness | Major issues missed | Minor gaps | Comprehensive |

---

## REPORTING

### Daily (Automated)

- Pass/fail status
- Critical error count
- Acceptance rate trend (7-day)

### Weekly (Review Meeting)

- Full metrics report
- Regression analysis
- Failure mode breakdown
- Calibration check

### Monthly (Board/Stakeholder)

- Quality trend charts
- Cost efficiency
- Comparison to human baseline
- Roadmap progress

---

## BOOTSTRAP TASKS

- [ ] Select 50 manuscripts for gold dataset
- [ ] Secure permissions
- [ ] Create annotation format
- [ ] Annotate first 10 manuscripts
- [ ] Build diff engine
- [ ] Build scorer (acceptance rate, error count)
- [ ] Build report generator
- [ ] Integrate with CI/CD
- [ ] Establish baseline

---

*Owner: CTO*
*Created: 26 January 2026*
