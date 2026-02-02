# Editrix Architecture

**Last Updated:** 2025-01-27  
**Status:** LLM-First Architecture (v2.0)

---

## Core Principle

**The LLM does the heavy lifting.**

The LLM already knows:
- Sanskrit, diacritics, transliteration
- British vs American spelling
- Historical terms, proper nouns
- Classical texts, deity names
- Everything

**We do NOT maintain domain knowledge databases.**  
**We do NOT maintain term lists.**

The LLM IS the domain knowledge.

---

## What We Actually Have

### 1. Client Style Preferences (ONLY Persistent Memory)

Location: `/Editrix/memory/clients/[ClientName].md`

Simple style guide per client:
- Spelling variant (British/American/Oxford)
- Diacritics preference (yes/no/author choice)
- Serial comma, em-dash style
- Special instructions

**That's it.** No term lists. No domain knowledge files.

### 2. LLM Does Context-Aware Work

The proofreader prompt:
```
You are proofreading for [Client].

Their style preferences:
- Spelling: British
- Diacritics: yes
- Serial comma: no
...

Proofread this manuscript. Apply their preferences contextually.
Use your knowledge to make intelligent decisions.
When you're unsure about a preference, flag it as a query for the editor.
```

### 3. Editor Conversation

When the LLM encounters ambiguity:
- **Query:** "I found 'Rama' 47 times without diacritics. Client diacritics preference not set. Should I: (a) keep as-is, (b) add diacritics → 'Rāma', (c) flag for author decision?"
- Editor decides
- Decision gets saved to client preferences for next time

---

## How It Works

### Proofreading Flow

1. **Load client preferences** (if specified)
2. **Build LLM prompt** with preferences
3. **LLM proofreads** using its built-in knowledge + client preferences
4. **LLM generates:**
   - Clear errors → auto-correct
   - Suggestions → flag for review
   - Queries → ask editor for decision
5. **Parse LLM response** into corrections
6. **Apply to document** with Track Changes

### Example Workflow

```python
from llm_proofreader import create_llm_proofreader

# Create proofreader with client preferences
proofreader = create_llm_proofreader('PRH-India')

# Get prompts for a text chunk
system_prompt, user_prompt = proofreader.get_prompts_for_text(
    text="The yogi practiced Hatha-yoga...",
    location="page 1, paragraph 1"
)

# Send to LLM (Claude, GPT, etc.)
response = llm_call(system_prompt, user_prompt)

# Parse corrections
corrections = proofreader.parse_response(response, "page 1, paragraph 1")

# Apply corrections to document
for correction in corrections:
    if correction.severity == Severity.ERROR:
        apply_correction(correction)
    elif correction.severity == Severity.QUERY:
        ask_editor(correction)
```

---

## File Structure

```
Editrix/
├── ARCHITECTURE.md (this file)
├── memory/
│   └── clients/
│       ├── CLIENT-TEMPLATE.md (template)
│       └── [ClientName].md (client preferences)
└── agents/
    └── Master Proofreader/
        ├── llm_proofreader.py (core engine)
        ├── track_changes.py (Word output)
        └── document_modifier.py (apply corrections)
```

**Deleted** (as of 2025-01-27):
- `memory/domains/` — domain knowledge databases (obsolete)
- `memory_loader.py` — complex memory system (obsolete)
- Term lists, protected term databases

---

## Design Decisions

### Why No Domain Knowledge Files?

**Problem:** We were maintaining databases of:
- Sanskrit terms
- British English rules
- Indian historical proper nouns

**Issue:** The LLM already knows all of this. We were duplicating knowledge and adding complexity.

**Solution:** Delete the databases. Trust the LLM. It's smarter than our lists.

### Why Simple Client Preferences?

**Problem:** Previous client templates had:
- Protected term lists
- Custom transliteration rules
- Domain-specific knowledge sections
- Complex preference hierarchies

**Issue:** Overengineered. Most of this was redundant with LLM knowledge.

**Solution:** Strip to essentials:
- Spelling preference
- Punctuation style
- Special instructions

The LLM applies these contextually.

### Why Query Instead of Auto-Correct?

**Problem:** When uncertain, previous system would either:
- Make wrong correction (bad)
- Skip correction (missed opportunity)

**Solution:** LLM generates **queries** for ambiguous cases:
- "Should 'Rama' have diacritics here?"
- "Inconsistent: 'Hatha yoga' vs 'Hatha-yoga' — standardize?"

Editor makes decision. Decision informs future preferences.

---

## Success Metrics

### The System Is Working When:

1. **LLM sees "Rama"** → knows it's a deity → checks client diacritics preference → applies or queries
2. **LLM sees "praan"** → recognizes as Hindi transliteration → doesn't flag as "prawn" typo
3. **LLM sees "Mohenjo-daro"** → recognizes as historical site → preserves exactly
4. **LLM encounters ambiguity** → generates query instead of guessing

### The System Is Failing When:

1. We're maintaining term lists
2. We're adding domain knowledge files
3. We're hardcoding transliteration rules
4. LLM is making corrections it shouldn't

**Remember:** Precision over recall. Better to miss an error than make a wrong correction.

---

## Future Evolution

### Phase 1 (Current): LLM + Simple Preferences
- Client preferences only
- LLM does all domain knowledge
- Queries for ambiguity

### Phase 2 (Planned): Learned Preferences
- Track editor decisions on queries
- Build client preference history
- LLM learns from past decisions

### Phase 3 (Future): Multi-Model Validation
- Claude for initial proofread
- GPT-4 for cross-validation
- Gemini for tie-breaking
- Consensus-based corrections

---

## Key Files

### `llm_proofreader.py`
The core engine. Simple architecture:
- Load client preferences (if any)
- Build LLM prompt with preferences
- Parse LLM response
- Return corrections + queries

No complex memory system. No domain knowledge loading. Just preferences + LLM judgment.

### `memory/clients/CLIENT-TEMPLATE.md`
Template for new clients. Copy and fill in:
- Spelling variant
- Punctuation preferences
- Special instructions

That's it.

---

## Migration Notes

**From v1.0 (Domain Knowledge) to v2.0 (LLM-First):**

**Deleted:**
- `memory/domains/sanskrit-hindi/`
- `memory/domains/british-english/`
- `memory/domains/indian-history/`
- `memory_loader.py`
- Complex client template with term lists

**Added:**
- Simple client template (preferences only)
- Query mechanism in LLM prompt
- Clear distinction: errors vs suggestions vs queries

**Changed:**
- `llm_proofreader.py` — simplified, removed domain knowledge loading
- Client files — stripped to preferences only

---

**The Principle:** Trust the LLM. It knows more than our databases ever will.

---

**Maintained by:** CTO Agent  
**Questions:** See `AGENTS.md` for contact
