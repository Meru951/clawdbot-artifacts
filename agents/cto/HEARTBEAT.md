# HEARTBEAT.md — CTO Wake Tasks

## TODAY'S PRIORITY (Jan 31)

**SINGLE FOCUS:** Proofreader V3 punctuation improvement

### The Problem
- Current punctuation recall: 0.567 (UNACCEPTABLE)
- Target: ≥ 0.90 recall
- Then push to 0.95

### Your Plan (from Jan 30)
1. Split punctuation into dedicated workflow (separate pass)
2. Add rule-based pre-filter for comma candidates (introductory adverbs, non-essential clauses, "while = whereas")
3. Ensemble the punctuation pass and merge conservatively
4. Re-run 10-trial medium evaluation after each change

### Test Files
- `/Users/clawdbotsandbox/clawd/Editrix/proofreader-agent-v3/test-docs/test-medium.txt`
- `/Users/clawdbotsandbox/clawd/Editrix/proofreader-agent-v3/test-docs/test-medium-key.json`

### Deliverables
- Updated prompt/code with dedicated punctuation pass
- Evaluation showing punctuation recall ≥ 0.90
- Report to Claire by 2pm

## Status
- Last worked: Jan 30 (outlined plan)
- Today: Execute the plan
