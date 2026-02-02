# Editrix AI Cost Database

*Last Updated: 2026-02-01*

## Model Pricing (per 1M tokens)

| Model | Provider | Input | Output | Notes |
|-------|----------|-------|--------|-------|
| Gemini 2.0 Flash | Google | $0.075 | $0.30 | Cheapest option |
| Claude Sonnet 4 | Anthropic | $3.00 | $15.00 | Fast, reliable |
| GPT-4o | OpenAI | $2.50 | $10.00 | Good balance |
| Claude Opus 4 | Anthropic | $15.00 | $75.00 | Highest quality |

## Pipeline Configurations

### Single-Model Pipelines (per 50K word book)

| Pipeline | Model | Est. Cost | Quality Rating | Speed |
|----------|-------|-----------|----------------|-------|
| Budget | Gemini Flash | ~$1 | 6/10 | Slow (273s/10pg) |
| Standard | Sonnet 4 | ~$14 | 7.5/10 | Fast (74s/10pg) |
| Premium | GPT-4o | ~$28 | 7/10 | Fast (158s/10pg) |
| Enterprise | Opus 4 | ~$71 | 8.5/10 | Medium (136s/10pg) |

### Hybrid Pipeline (RECOMMENDED)

| Pass | Model | Focus | Cost Component |
|------|-------|-------|----------------|
| 1 | Gemini Flash | Spelling & Grammar | ~$0.10 |
| 2 | Sonnet 4 | Consistency | ~$4.70 |
| 3 | GPT-4o | Final Review | ~$3.50 |
| QC | Opus 4 | Validation | ~$14.00 |
| **TOTAL** | — | — | **~$22** |

**Hybrid Rating: 9/10** — Best precision, 69% cheaper than all-Opus

## Token Usage Estimates (per 50K word book)

- ~208 pages
- ~3 LLM passes per page + 1 QC pass
- ~3,500 input tokens per pass
- ~800 output tokens per pass
- **Total: ~2.2M input + ~0.5M output tokens**

## Test Results (2026-02-01)

### 10-Page Comparison (Lost Souls manuscript)

| Model | Corrections | Queries | Blocked | Runtime |
|-------|-------------|---------|---------|---------|
| Sonnet 4 | 21 | 23 | 2 | 74s |
| Opus 4 | 30 | 33 | 2 | 136s |
| Gemini Flash | 29 | 35 | 2 | 273s |
| GPT-5.2 | 43 | 45 | 4 | 158s |
| **Hybrid** | **9** (validated) | — | 21 rejected | 111s |

### Key Insight
Hybrid pipeline with Opus QC rejected 70% of corrections from other models as false positives. Final output is highest precision.

## Cost Formulas

```
Single-model cost = (pages × 3 passes × tokens_per_pass × rate) / 1M

Hybrid cost = 
  (pages × 1 pass × Gemini_rate) +
  (pages × 1 pass × Sonnet_rate) +
  (pages × 1 pass × GPT4o_rate) +
  (pages × 1 pass × Opus_rate)
```

## Recommendations

| Use Case | Recommended Pipeline | Cost/Book |
|----------|---------------------|-----------|
| Internal testing | Gemini Flash | $1 |
| Standard client | Sonnet 4 | $14 |
| Premium client | **Hybrid** | $22 |
| Enterprise/demanding | Opus 4 only | $71 |

## Notes
- Prices as of January 2026
- Actual costs may vary ±20% based on text complexity
- QC pass uses smaller prompts (~2K tokens vs 3.5K)
