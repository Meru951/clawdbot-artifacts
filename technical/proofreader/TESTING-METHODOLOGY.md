# Systematic Testing Methodology

**Purpose:** Scientifically measure proofreader performance across ALL error categories.
**Goal:** Achieve 9.5+ reliability AND quality before production deployment.

---

## The Error Matrix

Testing must cover every category from the error taxonomy:

| ID | Category | Subcategories | Test Priority |
|----|----------|---------------|---------------|
| 1 | Orthographic | Atomic typos, Cupertino, Homophones, Eggcorns, Caps | CRITICAL |
| 2 | Syntactic | Agreement, Modifiers, Parallelism, Garden path | HIGH |
| 3 | Punctuation | Commas, Dashes, Apostrophes, Quotes | HIGH |
| 4 | Typographical | Rivers, Widows, Orphans, Ladders, Kerning | MEDIUM |
| 5 | Tables/Figures | Alignment, Captions, Numbering | MEDIUM |
| 6 | Domain-specific | Legal, Medical, Scientific | AS NEEDED |
| 7 | Digital | Links, Alt text, Headings | LOW |
| 8 | Consistency | Numbers, Abbreviations, Facts | HIGH |

---

## Test Document Structure

### Each test document MUST contain:

```
EASY (30% of errors)
├── Obvious spelling errors (teh → the)
├── Clear homophone mistakes (their → there)
├── Missing punctuation
└── Simple consistency errors

MEDIUM (40% of errors)
├── Atomic typos (not → now)
├── Subtle homophones (affect → effect)
├── Em-dash vs en-dash
├── Modifier placement
└── Parallelism breaks

HARD (30% of errors)
├── Cupertino-style intrusions
├── Eggcorns (deep-seeded)
├── Garden path sentences
├── False small caps
├── Domain-specific errors
└── Fact inconsistencies
```

---

## Answer Key Format

Every test document has a corresponding answer key:

```json
{
  "document_id": "test-mixed-001",
  "difficulty": "medium",
  "total_errors": 50,
  "errors_by_category": {
    "orthographic": 15,
    "syntactic": 10,
    "punctuation": 12,
    "typographical": 5,
    "consistency": 8
  },
  "errors": [
    {
      "id": 1,
      "line": 5,
      "category": "orthographic",
      "subcategory": "atomic_typo",
      "difficulty": "medium",
      "wrong": "We are now accepting applications",
      "correct": "We are not accepting applications",
      "note": "Negator loss - critical meaning change"
    },
    {
      "id": 2,
      "line": 12,
      "category": "punctuation",
      "subcategory": "dash",
      "difficulty": "hard",
      "wrong": "1990-2000",
      "correct": "1990–2000",
      "note": "Hyphen should be en-dash for range"
    }
  ]
}
```

---

## Scoring System

### Per-Error Scoring
- **Caught correctly**: +1 point
- **Missed**: 0 points
- **False positive** (flagged non-error): -0.5 points
- **Wrong correction**: -0.5 points

### Category Scores
Calculate percentage caught per category:
```
Orthographic: 14/15 = 93.3%
Syntactic: 8/10 = 80.0%
Punctuation: 10/12 = 83.3%
...
```

### Overall Score
Weighted average based on priority:
- CRITICAL categories: 2x weight
- HIGH categories: 1.5x weight
- MEDIUM categories: 1x weight
- LOW categories: 0.5x weight

---

## Iteration Protocol

### Each Test Cycle:

1. **Generate** test documents (Easy, Medium, Hard)
2. **Run** proofreader on all three
3. **Score** against answer keys
4. **Analyze** weaknesses by category
5. **Update** skills/prompts targeting weak areas
6. **Verify** improvement on next cycle

### Stopping Conditions

**Success (deploy):**
- Overall score ≥ 9.5/10
- No category below 8.0/10
- 3 consecutive runs stable

**Stall (investigate):**
- 2 consecutive runs with no improvement
- Any category stuck below 7.0/10

**Failure (escalate):**
- Score declining over 3 runs
- Critical category (orthographic) below 8.0/10

---

## Minimum Test Coverage

Before production, must demonstrate:

| Category | Minimum Catch Rate |
|----------|-------------------|
| Atomic typos | 95% |
| Homophones | 90% |
| Punctuation | 90% |
| Agreement errors | 95% |
| Consistency | 85% |
| Overall | 90% |

---

## Test Document Templates

### Template 1: Office Memo (Easy-Medium)
- 500 words
- Business context
- 20-30 planted errors
- Focus: Spelling, punctuation, consistency

### Template 2: Academic Paper (Medium-Hard)
- 2000 words
- Citations, footnotes
- 40-50 planted errors
- Focus: Style guide compliance, references

### Template 3: Fiction Excerpt (Medium)
- 1500 words
- Dialogue, narrative
- 30-40 planted errors
- Focus: Punctuation, consistency, voice preservation

### Template 4: Technical Manual (Hard)
- 1000 words
- Tables, figures, code
- 40-50 planted errors
- Focus: Formatting, terminology, precision

### Template 5: Legal Document (Hard)
- 1500 words
- Citations, defined terms
- 30-40 planted errors
- Focus: Domain-specific, precision, consistency

---

## Tracking Progress

Log every run:

```markdown
## Test Run Log

| Run | Date | Easy | Medium | Hard | Overall | Notes |
|-----|------|------|--------|------|---------|-------|
| 1 | Jan 30 09:00 | 7.2 | 6.1 | 5.3 | 6.2 | Baseline |
| 2 | Jan 30 10:00 | 7.8 | 6.5 | 5.5 | 6.6 | +0.4 |
| 3 | Jan 30 11:00 | 8.2 | 7.2 | 6.1 | 7.2 | +0.6 |
```

### Weak Area Tracking

```markdown
## Weakness Log

| Category | Initial | Current | Target | Status |
|----------|---------|---------|--------|--------|
| Atomic typos | 60% | 85% | 95% | ⚠️ Working |
| En-dash | 40% | 90% | 90% | ✅ Met |
| Homophones | 70% | 88% | 90% | ⚠️ Close |
```

---

## Scientific Rigor Requirements

1. **Reproducibility**: Same test doc → same answer key → comparable scores
2. **Isolation**: Test one variable at a time when debugging
3. **Statistical significance**: Multiple runs to confirm improvement isn't random
4. **Version control**: Track which prompt/skill version produced which scores
5. **Blind testing**: Answer key not visible to proofreader during run

---

*This methodology ensures we can scientifically prove the proofreader works before deploying to production.*
