# CTO 90-Day Action Plan
## Editrix — Q1 2026

*From strategy to shipping. This plan operationalizes the strategic synthesis.*

---

## THE ONE TASK

**"Manuscript-to-Publisher-Ready Package"**

Input: Raw manuscript (DOCX) + style guide (optional) + imprint rules (optional)
Output: Clean, consistent manuscript with tracked changes + editorial report

**Why this task:**
1. ✅ Can hit 99.5% reliability (deterministic checks + bounded LLM scope)
2. ✅ Creates proprietary data (edit pairs, decision patterns, style artifacts)
3. ✅ Measurable (acceptance rate, edits-to-accept, error rate)
4. ✅ Wedge for both indie AND enterprise (same workflow, different guardrails)
5. ✅ Defensible (workflow lock-in, not just capability)

**What it includes:**
- Consistency checks (spelling, hyphenation, capitalization across 80K words)
- Style enforcement (house style, series style, author voice)
- Pattern detection (repeated phrases, tics, timeline errors)
- AI-tell removal (identifies and flags LLM artifacts in author drafts)
- Publisher-ready output (tracked changes, editorial summary, confidence flags)

**What it does NOT include (yet):**
- ❌ Developmental editing (requires human judgment)
- ❌ Fact-checking (Phase 2)
- ❌ Formatting/typesetting (Phase 2)
- ❌ Metadata generation (Phase 2)

---

## 90-DAY MILESTONES

### Days 1-30: FOUNDATION

**Week 1-2: Failure Taxonomy**
- [ ] Audit last 6 months of editorial output
- [ ] Categorize every failure mode
- [ ] Identify the 3-4 root causes behind 80% of failures
- [ ] Document in `/Editrix/failure-taxonomy.md`

**Deliverable:** Failure taxonomy with frequency data

**Week 3-4: Evaluation Infrastructure**
- [ ] Build gold dataset from real publisher jobs (50+ manuscripts)
- [ ] Define metrics:
  - Acceptance rate (% of edits accepted without override)
  - Edits-to-accept (human changes before publishable)
  - Error rate by category (Critical / Major / Minor)
  - Time per manuscript vs human baseline
  - Cost per manuscript vs human baseline
- [ ] Build automated eval harness that runs on every deploy
- [ ] Establish baseline metrics from current system

**Deliverable:** Eval harness + baseline scorecard

---

### Days 31-60: RELIABILITY

**Week 5-6: Confidence Scoring**
- [ ] Implement confidence scores on every edit
- [ ] Calibrate: are we right when we're confident?
- [ ] Build "uncertain" pathway: flag instead of edit
- [ ] Train system to ask, not guess, when below threshold

**Deliverable:** Confidence-scored output + calibration report

**Week 7-8: Structured Pipeline**
- [ ] Refactor from "one big prompt" to staged pipeline:
  1. **Plan** — Analyze manuscript, identify patterns
  2. **Execute** — Apply edits with tracked changes
  3. **Verify** — Self-check against style guide + rules
  4. **Polish** — Final consistency pass
  5. **Report** — Generate editorial summary + confidence map
- [ ] Each stage logs to trace DB for debugging
- [ ] Each stage can be re-run independently

**Deliverable:** Staged pipeline with logging

---

### Days 61-90: UX & DOGFOODING

**Week 9-10: Editor-Facing Workflow**
- [ ] Zero technical skill required to use
- [ ] Upload manuscript → select style template → review tracked changes
- [ ] "Accept all confident / Review uncertain" mode
- [ ] Export: Word with tracked changes, PDF summary, style artifact

**Deliverable:** Editor-ready UI (internal)

**Week 11-12: Dogfooding + Iteration**
- [ ] Run 10 real manuscripts through new pipeline
- [ ] Measure: acceptance rate, time saved, error rate
- [ ] Compare to baseline from Day 30
- [ ] Document wins and remaining gaps

**Deliverable:** Before/after metrics report + gap analysis

---

## METRICS DASHBOARD (Track Weekly)

| Metric | Baseline (Day 30) | Target (Day 90) |
|--------|-------------------|-----------------|
| Acceptance rate | TBD | >85% |
| Edits-to-accept | TBD | <50 per manuscript |
| Critical errors | TBD | 0 |
| Major errors | TBD | <5 per manuscript |
| Time per manuscript | TBD | <2 hours |
| Cost per manuscript | TBD | <$50 |
| Confidence calibration | TBD | ±10% accuracy |

---

## RISK REGISTER (CTO-Owned)

| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|------------|
| Trust catastrophe (plagiarism/defamation) | Medium | Catastrophic | Compliance gates, audit logs, human review tier |
| Model API instability | Medium | High | Multi-provider fallback, version pinning |
| Evaluation gap ("good" is subjective) | High | High | Gold dataset from paid editors, outcome tracking |
| Error propagation (early mistake cascades) | High | Medium | Staged pipeline with verification |
| Style drift at scale (80K words) | High | Medium | Chunk-level consistency checks, style anchors |

---

## ARCHITECTURE PRINCIPLES

1. **Reliability > Features** — Ship less, but ship correctly
2. **Evaluation before iteration** — Measure, then improve
3. **Human-in-loop that feels autonomous** — Confidence scoring, not blind automation
4. **Graceful degradation** — When uncertain, flag don't guess
5. **Observable systems** — Every decision logged, traceable, debuggable
6. **Version everything** — Model versions, prompt versions, style templates

---

## DECISION LOG

| Date | Decision | Rationale | Owner |
|------|----------|-----------|-------|
| 2026-01-26 | Single task focus: manuscript cleanup | Grok/GPT/Opus all agreed: one task to 99.5% | CTO |
| 2026-01-26 | Indie → Enterprise path | Lower CAC, faster iteration, same workflow | CEO/CTO |
| 2026-01-26 | Compliance as offense | Regulatory capture coming 18-36 months | CTO |

---

## NEXT ACTIONS (This Week)

1. [ ] **Failure taxonomy audit** — Pull last 6 months of editorial jobs, categorize failures
2. [ ] **Gold dataset curation** — Select 50 manuscripts for eval harness
3. [ ] **Baseline metrics** — Run current system, measure acceptance rate + error rate
4. [ ] **Architecture doc** — Document current pipeline, identify refactor points

---

*Owner: CTO*
*Created: 26 January 2026*
*Review: Weekly*
