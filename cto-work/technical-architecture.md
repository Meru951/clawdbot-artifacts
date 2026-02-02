# Technical Architecture
## Editrix Agent Pipeline

*How the system actually works — current state and target state.*

---

## THE ONE TASK (Reminder)

**Manuscript-to-Publisher-Ready Package**

```
INPUT                           OUTPUT
─────                           ──────
Raw manuscript (DOCX)    ──▶    Clean manuscript (tracked changes)
Style guide (optional)          Editorial report
Imprint rules (optional)        Confidence map
                                Style artifact (for future jobs)
```

---

## CURRENT ARCHITECTURE (As-Is)

```
┌────────────────────────────────────────────────────────────────┐
│                      CURRENT PIPELINE                          │
├────────────────────────────────────────────────────────────────┤
│                                                                 │
│   ┌──────────┐    ┌──────────────────┐    ┌──────────┐        │
│   │  Upload  │───▶│   Single LLM     │───▶│  Output  │        │
│   │  DOCX    │    │   Call (Opus)    │    │  DOCX    │        │
│   └──────────┘    │                  │    └──────────┘        │
│                   │  - Full manuscript│                        │
│                   │  - One prompt     │                        │
│                   │  - Hope for best  │                        │
│                   └──────────────────┘                        │
│                                                                 │
└────────────────────────────────────────────────────────────────┘

PROBLEMS:
- No verification pass
- No confidence scoring
- Context window limits on long manuscripts
- No structured logging
- Hard to debug failures
- Style drift across chunks
```

---

## TARGET ARCHITECTURE (To-Be)

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                           TARGET PIPELINE                                    │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  ┌────────┐   ┌────────┐   ┌────────┐   ┌────────┐   ┌────────┐           │
│  │ INGEST │──▶│  PLAN  │──▶│EXECUTE │──▶│ VERIFY │──▶│ POLISH │──▶ OUTPUT │
│  └────────┘   └────────┘   └────────┘   └────────┘   └────────┘           │
│       │            │            │            │            │                 │
│       ▼            ▼            ▼            ▼            ▼                 │
│  ┌─────────────────────────────────────────────────────────────┐           │
│  │                    TRACE DATABASE                            │           │
│  │  Every decision logged: input, output, confidence, latency   │           │
│  └─────────────────────────────────────────────────────────────┘           │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## PIPELINE STAGES

### Stage 1: INGEST

**Purpose:** Parse manuscript, extract structure, normalize format

**Inputs:**
- Raw DOCX file
- Style guide (optional)
- Imprint rules (optional)
- Author preferences (optional)

**Outputs:**
- Structured manuscript (chapters, paragraphs, sentences)
- Metadata (word count, chapter count, character names detected)
- Style rules (merged from style guide + imprint + defaults)

**Tech:**
- python-docx for DOCX parsing
- Custom NLP for structure detection
- Entity extraction for character/place names

**Logging:**
- Document structure
- Detected entities
- Applied style rules

---

### Stage 2: PLAN

**Purpose:** Analyze manuscript, identify what needs attention

**Inputs:**
- Structured manuscript
- Style rules
- Entity list

**Outputs:**
- Edit plan (what to check, in what order)
- Risk areas (flagged sections needing extra attention)
- Style anchors (example passages that define author voice)

**Tech:**
- LLM call (planning prompt)
- Rule-based analysis (known patterns)
- Voice embedding (capture author style)

**Logging:**
- Edit plan JSON
- Risk flags
- Voice anchor selections

---

### Stage 3: EXECUTE

**Purpose:** Apply edits with tracked changes

**Inputs:**
- Structured manuscript
- Edit plan
- Style rules
- Style anchors

**Outputs:**
- Edited manuscript (with tracked changes)
- Edit log (every change, with rationale and confidence)

**Tech:**
- LLM call per chunk (bounded scope)
- Diff engine to track changes
- Confidence scoring on each edit

**Key constraints:**
- **NO meaning changes** — Grammar, consistency, style only
- **NO additions** — Don't add content not in original
- **CONFIDENCE required** — Every edit has a confidence score
- **RATIONALE required** — Every edit has a one-line reason

**Logging:**
- Every edit with: original, replacement, confidence, rationale
- Chunk boundaries
- Model version, prompt version

---

### Stage 4: VERIFY

**Purpose:** Self-check edits against rules and original intent

**Inputs:**
- Original manuscript
- Edited manuscript
- Edit log
- Style rules

**Outputs:**
- Verification report
- Flagged edits (low confidence, potential issues)
- Rollback suggestions

**Tech:**
- Deterministic checks (consistency, style rules)
- LLM verification pass (meaning preservation)
- Diff analysis (too many changes = flag)

**Checks:**
- [ ] Meaning preserved? (LLM check)
- [ ] Consistency maintained? (entity check)
- [ ] Style rules followed? (rule engine)
- [ ] Edit density reasonable? (threshold check)
- [ ] Confidence calibrated? (historical accuracy)

**Logging:**
- Verification results per edit
- Flags raised
- Rollback decisions

---

### Stage 5: POLISH

**Purpose:** Final consistency pass, generate outputs

**Inputs:**
- Verified manuscript
- Edit log
- Style rules

**Outputs:**
- Final manuscript (DOCX with tracked changes)
- Editorial report (summary of changes)
- Confidence map (visual of confident vs flagged edits)
- Style artifact (captured voice for future jobs)

**Tech:**
- Final consistency sweep
- Report generation
- DOCX output with tracked changes

**Logging:**
- Final metrics
- Report contents
- Artifact saved

---

## DATA FLOWS

### Style Artifact (Learning Loop)

```
Job 1: Capture author voice ──▶ Store style artifact
                                      │
Job 2: Load style artifact ◀──────────┘
        Apply to new manuscript
        Refine artifact with new learnings ──▶ Update artifact
```

### Confidence Calibration (Feedback Loop)

```
Agent makes edit with 90% confidence
                │
Human accepts or rejects
                │
Calibration updated: Was 90% confidence accurate?
                │
Next job: Adjusted confidence thresholds
```

---

## MODEL STRATEGY

### Primary Model (Start Here)

| Task | Model | Rationale |
|------|-------|-----------|
| Planning | Claude Opus | Best at nuanced analysis |
| Execution | Claude Sonnet | Good balance of quality/cost |
| Verification | Claude Haiku | Fast, cheap for checking |

### Future State (If Needed)

| Task | Model | When |
|------|-------|------|
| Entity extraction | Fine-tuned open-source | High-volume, specialized |
| Style matching | Embedding model | If voice capture becomes bottleneck |
| AI-tell detection | Specialized classifier | If detection model matures |

**Principle:** Start with one provider, optimize relentlessly. Add complexity only when hitting specific walls.

---

## INFRASTRUCTURE

### Storage

| Data | Store | Retention |
|------|-------|-----------|
| Manuscripts | S3 (encrypted) | Per customer agreement |
| Edit logs | PostgreSQL | 1 year |
| Trace data | ClickHouse | 90 days |
| Style artifacts | S3 + metadata in PG | Indefinite |
| Eval results | S3 | Indefinite |

### Compute

| Component | Platform | Scaling |
|-----------|----------|---------|
| API | Railway / Fly.io | Auto-scale |
| Pipeline workers | Modal / Replicate | Per-job |
| Eval harness | GitHub Actions | On-demand |

### Observability

| Layer | Tool |
|-------|------|
| Logs | Structured JSON → Axiom |
| Traces | OpenTelemetry → Jaeger |
| Metrics | Prometheus → Grafana |
| Alerts | PagerDuty |

---

## SECURITY & COMPLIANCE

### Data Handling

- [ ] Manuscripts encrypted at rest (AES-256)
- [ ] Manuscripts encrypted in transit (TLS 1.3)
- [ ] No manuscript data in logs (redaction)
- [ ] Customer data isolation (tenant boundaries)
- [ ] Right to deletion (GDPR compliance)

### Audit Trail

- [ ] Every edit traceable to model version + prompt version
- [ ] Human review decisions logged
- [ ] Export capability for compliance audits

### Access Control

- [ ] Role-based access (admin, editor, viewer)
- [ ] API keys per customer
- [ ] Rate limiting per tier

---

## MIGRATION PATH

### Phase 1 (Days 1-30): Foundation

- Set up trace database
- Add logging to current pipeline
- Build ingest stage properly
- Measure baseline

### Phase 2 (Days 31-60): Refactor

- Split pipeline into stages
- Add verification pass
- Implement confidence scoring
- Build eval harness integration

### Phase 3 (Days 61-90): Polish

- Build editor UI
- Add style artifact capture
- Calibrate confidence
- Dogfood with real jobs

---

*Owner: CTO*
*Created: 26 January 2026*
