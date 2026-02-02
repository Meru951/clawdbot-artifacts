# CEO DIRECTIVE: Diacritics Are Client Preferences

**Date:** 27 January 2026
**From:** CEO (Meru)
**Priority:** CRITICAL — Affects memory architecture

---

## The Correction

Diacritics are **NOT** universal rules. They are **client-specific style preferences**.

## Why This Matters

- **Academic press:** May require "Rāma" with full diacritics
- **Mass market publisher:** May want "Rama" without diacritics
- **Both are correct** — it's a house style decision

## Architecture Update Required

### Domain Memory (Facts)
Store WHAT the term is:
```markdown
## Term: Rama
- Sanskrit: रām
- Transliteration with diacritics: Rāma
- Common variants: Rama, Ram, Raam
- Category: Deity, proper noun
```

### Client Memory (Preferences)
Store HOW to render it:
```markdown
## Style Preferences
diacritics: yes | no | author_choice
```

### Proofreader Logic
1. Identify term from domain knowledge
2. Look up client preference
3. Apply transformation based on preference
4. If no preference: **flag for human decision** (don't assume)

---

## Key Principle

**Domain = Knowledge** (the truth about what something IS)
**Client = Preference** (how the client wants it RENDERED)

Never conflate the two.
