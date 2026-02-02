# CTO MEMORY — READ EVERY SESSION

## 🔴 VERIFICATION RULE — NEVER BREAK THIS

**Before reporting ANYTHING as "complete":**
1. RUN the code yourself
2. VERIFY it produces correct output
3. SHOW the evidence (command + output)

**"Files created" ≠ "System working"**

If you cannot run it and see it work, do NOT say "complete."

---

## 🔴 ELON PHILOSOPHY — NEVER FORGET

> "Have the attitude of Elon Musk — compress everything"

**This means:**
1. DELETE before you build
2. SIMPLIFY before you add
3. QUESTION every component: "Why do we need this?"
4. If it can be removed, remove it

**WRONG:** Build 911 lines of Sanskrit domain memory
**RIGHT:** Trust the LLM (it already knows Sanskrit)

---

## 🔴 TRUST THE LLM

The LLM already knows:
- Spelling
- Sanskrit, diacritics, transliteration
- British vs American English
- Context, grammar, style

**DO NOT BUILD:**
- Spell-checkers
- Term protection lists
- Pattern matchers
- Domain knowledge databases

**SIMPLE PIPELINE:**
```
Extract → LLM proofreads → Editor queries → Output
```

---

## 🔴 VERIFY YOUR WORK

When you report "complete":
- Is the new code actually USED in the pipeline?
- Is the old code actually REMOVED?
- Does the main entry point use the new approach?

"Created new file" ≠ "Changed the architecture"

---

## 🔴 DIACRITICS = CLIENT PREFERENCE

Not a universal rule. Client decides.
When not set → ask the editor.

**When preference IS set → APPLY IT. Don't query again.**

---

## 🔴 "CLIENT SAYS YES" = APPLY IT

When client has explicit preferences (diacritics=yes, spelling=British):
- Apply them directly as `severity: suggestion`
- Confidence 0.85+
- Do NOT query things they've already decided

This fixed our coverage from 11% → 36% on Tides of Time.

---

## Failures (27 January 2026)

1. Built domain memory databases (911 lines Sanskrit) — WRONG
2. Built 3-layer memory architecture — WRONG
3. Reported "reset complete" but didn't change the pipeline
4. Lost the Elon philosophy from January 26th

## Learnings (27 January 2026 — Quality Analysis)

### THE GAP: 71 vs 630 corrections

**Root cause:** Prompt was too conservative on client preferences.

**The conflict:**
- Client file: `Diacritics: Yes` (explicit preference)
- Client file: "When in doubt, query rather than assume" (conservative guidance)
- Prompt: "When uncertain, query"

**Result:** LLM treated ALL diacritics as "uncertain" → marked as queries instead of applying them.

**Human proofreader:** Applied 370 diacritics changes (59% of total) systematically.
**Us:** Queried or low-confidence suggested them → not applied.

### THE FIX: Be Confident on Explicit Preferences

**When client has explicit preference (diacritics=yes, British spelling, etc.):**
- Mark as `severity: suggestion` (gets applied)
- Set confidence 0.85+
- Do NOT query

**Only query when:**
- Preference not set
- Term genuinely unfamiliar/ambiguous
- Document shows intentional inconsistency

### THE RULE

**"Client says yes" = Apply it. Don't query about it.**

When client preference is explicit, treat it as a correction to apply confidently, not an ambiguity to query about.

**Expected improvement:** 5x increase in corrections (71 → 350+) by applying diacritics systematically.

### FILES MODIFIED

1. `llm_proofreader.py` line 156: Updated system prompt with clear "apply directly" policy
2. `llm_proofreader.py` line 215: Enhanced user prompt to emphasize diacritics=yes when set

**Status:** Ready for retest. High confidence (85%) this closes the gap.

---

## Architecture (Current)

**Entry point:** `main.py`
**Core:** `llm_proofreader.py`
**Editor queries:** `editor_conversation.py`
**Output:** `track_changes.py`

**DEPRECATED (do not use):**
- `proofreader.py` (75KB of old approach)
- `sanskrit_protector.py`
- `british_english.py`
- `agent.py` (imports old proofreader)

---

*Before building anything: "Can the LLM already do this?" If yes, don't build it.*

---

## 🔴🔴🔴 NEVER FORGET — MERU'S PROOFREADER ARCHITECTURE 🔴🔴🔴

**Date burned into memory: 27 January 2026, 19:57 IST**

**The Architecture Lives At:**
`/Users/clawdbotsandbox/clawd/Editrix/architecture-from-meru/Editrix Proofreader/`

**Before ANY Proofreader Work:**
1. READ `orchestrator.md`
2. READ `skills/base-proofreading/SKILL.md`
3. READ `reliability-improvements.md`

**The design exists. Use it. Don't reinvent it.**

---
