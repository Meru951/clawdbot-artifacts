# Failure Taxonomy
## Editrix Agent Failure Modes

*To fix failures systematically, we must first categorize them. This document tracks every failure mode, its frequency, root cause, and mitigation.*

---

## SEVERITY LEVELS

| Level | Definition | Example |
|-------|------------|---------|
| **CRITICAL** | Legally/reputationally dangerous, requires immediate human review | Introduced plagiarism, changed meaning to defamatory, deleted content |
| **MAJOR** | Noticeably wrong, requires editor correction | Wrong character name, timeline inconsistency introduced, style violation |
| **MINOR** | Suboptimal but acceptable, may be accepted as-is | Unnecessary comma change, slightly awkward phrasing, missed opportunity |

---

## FAILURE CATEGORIES

### 1. MEANING CHANGES (Critical/Major)

| Failure Mode | Description | Frequency | Root Cause | Mitigation |
|--------------|-------------|-----------|------------|------------|
| Semantic drift | Edit subtly changes author's meaning | | LLM "improving" prose | Constrain edits to grammar/consistency only |
| Tone shift | Edit changes emotional register | | Style transfer unintended | Voice anchoring, confidence threshold |
| Fact introduction | Agent adds "facts" not in original | | Hallucination | Strict no-addition policy, verification pass |
| Fact deletion | Agent removes important details | | Summarization instinct | Diff review, deletion flagging |

### 2. CONSISTENCY FAILURES (Major)

| Failure Mode | Description | Frequency | Root Cause | Mitigation |
|--------------|-------------|-----------|------------|------------|
| Name inconsistency | Same character/place spelled differently | | Context window limits | Entity extraction + enforcement pass |
| Timeline errors | Events out of sequence | | No temporal tracking | Timeline extraction + verification |
| Style drift | Different style in different chapters | | No style anchoring | Style embeddings, periodic re-anchoring |
| Cross-reference errors | Chapter/page references wrong | | No structural awareness | Structure parsing, reference validation |

### 3. OVERCORRECTION (Major/Minor)

| Failure Mode | Description | Frequency | Root Cause | Mitigation |
|--------------|-------------|-----------|------------|------------|
| Voice flattening | Removes author's distinctive style | | Averaging toward "correct" | Voice capture, conservative mode |
| Dialect erasure | "Corrects" intentional dialect/slang | | No dialect awareness | Dialect tagging, author intent capture |
| Over-editing | Changes things that don't need changing | | Completion bias | Confidence thresholds, "leave alone" training |
| Repetition introduction | Creates new repetitive patterns | | Pattern matching errors | Post-edit repetition scan |

### 4. MISSED CATCHES (Minor)

| Failure Mode | Description | Frequency | Root Cause | Mitigation |
|--------------|-------------|-----------|------------|------------|
| Consistency miss | Failed to catch inconsistency | | Context window, attention | Multi-pass, focused consistency agent |
| Typo miss | Obvious typo not caught | | Tokenization artifacts | Spell-check layer, character-level verification |
| Style violation miss | House style not enforced | | Vague style rules | Explicit style rules, examples |
| AI-tell miss | AI-generated text not flagged | | Evolving AI signatures | AI-tell detection model, regular updates |

### 5. SYSTEM FAILURES (Varies)

| Failure Mode | Description | Frequency | Root Cause | Mitigation |
|--------------|-------------|-----------|------------|------------|
| Truncation | Output cut off mid-edit | | Token limits | Chunking strategy, continuation logic |
| Encoding issues | Special characters corrupted | | Unicode handling | Input/output encoding validation |
| Format loss | Bold/italic/headers lost | | Markdown/DOCX translation | Format preservation layer |
| Partial processing | Some chapters skipped | | Timeout, rate limits | Progress tracking, retry logic |

---

## FREQUENCY TRACKING

*Update weekly from QA reviews*

| Week | Critical | Major | Minor | Total Manuscripts | Notes |
|------|----------|-------|-------|-------------------|-------|
| W1 2026 | | | | | |
| W2 2026 | | | | | |
| W3 2026 | | | | | |
| W4 2026 | | | | | |

---

## ROOT CAUSE ANALYSIS

### The 80/20 Hypothesis

*Track which root causes drive most failures:*

| Root Cause | % of Failures | Status |
|------------|---------------|--------|
| Context window limits | | |
| LLM "helpfulness" (over-editing) | | |
| Style rule ambiguity | | |
| No verification pass | | |
| Hallucination | | |
| Other | | |

---

## MITIGATION PRIORITY

*Based on frequency × severity:*

| Priority | Failure Mode | Mitigation | Owner | Status |
|----------|--------------|------------|-------|--------|
| P0 | | | | |
| P0 | | | | |
| P1 | | | | |
| P1 | | | | |
| P2 | | | | |

---

## AUDIT LOG

| Date | Manuscript | Failures Found | Category | Action Taken |
|------|------------|----------------|----------|--------------|
| | | | | |

---

*Owner: CTO*
*Created: 26 January 2026*
*Review: Weekly QA meeting*
