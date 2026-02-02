# Chunking Solution: One-Page Summary

## Problem
Chunks produce inconsistent results. Same rules, different decisions across chunks. Unprofessional.

## Root Cause
Chunking destroys context. LLM can't see "Rama appears 47 times" when processing 20 separate chunks.

---

## THE RECOMMENDATION

### Use Gemini 1.5 Pro Single-Pass (No Chunking)

**What:** Entire manuscript in ONE API call (1M token context)  
**Result:** One decision boundary = consistent rules throughout  
**Handles:** Up to 300K words (~100K+ word manuscripts no problem)  
**Cost:** $0.07 (33K words), $0.41 (100K words)  
**vs Current:** $0.17 (33K words) — cheaper AND better  
**Timeline:** 1-2 days (test tomorrow, deploy if quality ≥8/10)  
**Risk:** Low (test before deploy, Claude fallback ready)

---

## Why This Solves It

**Current (chunked):**
```
Chunk 1: "Rama" → "Rāma" ✓
Chunk 15: "Rama" → "Rama" ✗
Result: Inconsistent
```

**Single-pass:**
```
Full doc: Sees "Rama × 47"
Applies consistently: ALL → "Rāma" ✓
Result: Professional
```

---

## Fallback Plan

| If Gemini Quality | Use | Handles |
|------------------|-----|---------|
| ≥8/10 | Gemini single-pass | Up to 300K words |
| <8/10 + doc <60K | Claude 200K single-pass | Up to 60K words |
| <8/10 + doc 60K+ | Two-phase extract-map-apply | Unlimited |

**We have options. Not betting everything on Gemini.**

---

## Other Options Evaluated (Rejected)

**Option 2: Claude 200K single-pass**
- ✅ Works for <60K words
- ❌ Fails on 100K+ word manuscripts
- Verdict: Good fallback, not primary

**Option 3: Two-phase extract-map-apply**
- ✅ Unlimited scale
- ❌ Complex (3 phases), expensive ($0.36-$1.08)
- Verdict: Good fallback, not primary

**Option 4: Sliding window with overlap**
- ❌ Complex, doesn't solve root cause, slow
- Verdict: DON'T BUILD

---

## 100K+ Word Manuscripts?

**Gemini:** Handles up to ~300K words comfortably ($0.41)  
**Claude 200K:** Barely fits, risky ($0.50)  
**Two-phase:** Works but expensive ($1.08)

**Only Gemini solves this cleanly.**

---

## Implementation

**Day 1 Morning:** Install SDK, build integration (2-4 hours)  
**Day 1 Afternoon:** Test on "Tides of Time" benchmark (3-4 hours)  
**Day 2:** Deploy if quality ≥8/10 (or use fallback)

**Total new code:** ~100 lines  
**Total development time:** 1-2 days

---

## Decision Required

[ ] APPROVED: Test Gemini tomorrow, deploy if quality passes  
[ ] APPROVED: Use Claude 200K only (simpler, but limited to 60K words)  
[ ] HOLD: Need more info (tell me what)

---

## Confidence

**90%** — Main risk is Gemini quality (we test before deploying)

---

**Bottom line:** Ship Gemini single-pass. Test tomorrow. Deploy if it works. Fallback if it doesn't.

---

*Full analysis in `/Users/clawdbotsandbox/clawd-cto/FINAL-RECOMMENDATION.md`*
