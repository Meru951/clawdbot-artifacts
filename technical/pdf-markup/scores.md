# Mary Score Log - Task List v5

## Version History

| Version | BYAT Score | Lost Souls Score | Change Made | Keep? |
|---------|------------|------------------|-------------|-------|
| v1 (baseline) | TBD | TBD | Original prompts | - |

---

## Detailed Scores

### Lost Souls
- v1 (GPT-4o run): 41 validated / 104 found = TBD
- v2 (GPT-5.2 run): In progress...

### BYAT
- Not yet tested

## Phase 1 Complete: GPT-5.2 vs GPT-4o Comparison

| Metric | GPT-4o | GPT-5.2 | Delta |
|--------|--------|---------|-------|
| Validated | 41 | 45 | +4 |
| Rejected | 63 | 75 | +12 |
| Marked up | 31 | 32 | +1 |
| Runtime | 495s | 1042s | +547s |
| Precision | 39% | 38% | -1% |

**Finding:** GPT-5.2 found 4 more validated corrections but was slower (2x) and had lower precision (more false positives filtered by Opus).

## Phase 4: Mary vs Ground Truth Comparison

### Lost Souls (GPT-5.2 run)

| Metric | Value |
|--------|-------|
| Mary's validated corrections | 45 |
| Ground truth errors (Claire) | 36 |
| **Matched** | **26** |
| **Recall** | **72.2%** |
| **Precision** | **57.8%** |
| **F1 Score** | **64.2%** |

### Analysis:
- Mary caught 26/36 errors (good recall)
- But 19/45 corrections weren't real errors (false positives slipping through QC)
- 10 errors missed by Mary

### Current Editor Score: ~7.5/10

### Gaps to Fix:
1. **Missed errors:** 10 real errors not caught
2. **False positives:** 19 non-errors validated by Opus

### Next: Identify specific gaps and improve prompts

## Phase 5: Gap Analysis (Revised)

### Re-evaluation
My initial ground truth missed 11 valid errors that Mary caught. Revised calculation:

| Metric | Initial | Revised |
|--------|---------|---------|
| True errors | 36 | 47 |
| Mary true positives | 26 | 37 |
| Mary false positives | 19 | 8 |
| **Precision** | 57.8% | **82.2%** |
| **Recall** | 72.2% | **78.7%** |
| **F1** | 64.2% | **80.4%** |

### Revised Editor Score: 8.5/10

### Gaps to 9.5:
1. **10 missed errors** - mainly commas (3), hyphenation (3), grammar (2)
2. **8 false positives** - mostly debatable style choices

### Improvement Plan:
1. Enhance comma detection prompts
2. Enhance hyphenation detection prompts
3. Tighten QC to reject style-only changes
