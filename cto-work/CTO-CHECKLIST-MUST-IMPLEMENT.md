# CTO Implementation Checklist — MUST READ

**Date:** 27 January 2026
**From:** CoS (verified against CEO's messages)

---

## CEO Directives (Direct Quotes)

### 1. On Domain Memory
> "We don't want domain memory"

**Action:** Delete all domain memory files. LLM already has the knowledge.

### 2. On the LLM
> "I very clearly have told you that the LLM will be doing the heavy lifting"

> "You have to figure out how to do this with the LLM doing the context-aware work; otherwise it will never make any sense"

**Action:** Trust the model. No spell-checkers, no pattern matchers, no term lists.

### 3. On Diacritics
> "Remember that is also a preference. Rama needs diacritics because that particular client won't deal with diacritics. It's quite possible that the next one won't. It's a style guide issue."

**Action:** Diacritics = client preference in style guide, NOT a universal rule.

### 4. On Editor Conversation
> "There is a question that should come up in the conversation with the editor ultimately this is a tool for editors"

**Action:** When preference not set or ambiguous → ASK THE EDITOR. Don't assume.

---

## Architecture (CEO Approved)

### DELETE
- Spell-checker ❌
- SanskritProtector ❌
- BritishEnglishHandler ❌
- Pattern matching rules ❌
- Domain memory databases ❌

### KEEP
- PDF text extraction ✅
- Word Track Changes ✅
- Format preservation ✅

### SIMPLE PIPELINE
```
Extract text → LLM proofreads (with client preferences) → Apply changes → Output
```

---

## Client Style Preferences (Template)

Keep it simple. Just preferences:
```markdown
# Client: [Name]

## Style Preferences
- Diacritics: yes / no / author_choice / ASK
- Spelling: British / American / Oxford
- Oxford comma: yes / no
- Em-dash: spaced / unspaced
- Numbers: spell out under 10 / always digits / mixed
```

NO term lists. NO domain knowledge. Just preferences.

---

## Editor Queries (Critical Feature)

When LLM encounters something without a preference set:

```
QUERY FOR EDITOR:

I found "Rama" used 47 times without diacritics.
No preference is set for this client.

Options:
[ ] Keep as "Rama" throughout
[ ] Change to "Rāma" (add diacritics)
[ ] Flag for author decision
[ ] Set as client preference for future

Your choice: ___
```

The editor decides. The tool asks.

---

## Verification Checklist

Before declaring "done", verify:

- [ ] Domain memory files deleted
- [ ] SanskritProtector not used in pipeline
- [ ] BritishEnglishHandler not used in pipeline  
- [ ] No spell-checker in pipeline
- [ ] Client preferences loaded and passed to LLM
- [ ] LLM prompt includes client preferences
- [ ] Editor queries generated for ambiguous cases
- [ ] Pipeline is: Extract → LLM → Output (nothing else)

---

## Test Criteria

Run on "Tides of Time" again. This time:
- Should NOT mangle Sanskrit (LLM knows Sanskrit)
- Should NOT add serial commas unless client preference says to
- Should query editor for diacritics preference if not set
- Should achieve much better than 1/10

---

## Additional Context (From Earlier Today)

### PDF Workflow
PDFs cannot be directly edited with format preservation. Solution:
- Annotated PDF with sticky notes
- Style sheet / correction report
- User applies corrections to source

**Format in = Format out:**
- Word → Word (with Track Changes)
- PDF → Annotated PDF (with sticky notes)

### Long Manuscripts
- Need chunking for 85K+ word manuscripts
- Validation and reassembly
- This is SEPARATE from intelligence — just text handling

### What 9.5/10 Means
Score on EACH dimension, not weighted average:
- Accuracy
- Precision (no false positives)
- Style consistency
- Format preservation
- etc.

A proofreader that catches 100 errors with 70 false positives is WORSE than one catching 30 with zero false positives.

**Precision > Detection**

---

*This checklist extracted directly from CEO messages in chat. Do not deviate.*
