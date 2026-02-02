# CTO Elegant Solution: Proofreader Precision Crisis

**Date:** 27 January 2026  
**Author:** CTO  
**Status:** DEEP ANALYSIS COMPLETE

---

## Executive Summary

The proofreader has become a manuscript-damaging weapon. We added detection power without precision. The result: **70% false positives** and **Sanskrit words converted to profanity**.

This document provides root cause analysis and an elegant solution that fixes the architecture, not just the symptoms.

---

## Part 1: Root Cause Analysis

### Problem 1: Sanskrit Mangled (nadi→nazi, muni→mini, sadhana→shana)

**What's happening:**

```
Input:  "The nadi system carries prana"
Output: "The nazi system carries prana"
```

**Root cause trace:**

1. SpellChecker has a `technical_terms` skip list:
```python
self.technical_terms = {
    "yoga", "yogi", "asana", "pranayama", "chakra", "mantra", "dharma", "karma"...
}
```

2. But `nadi`, `muni`, `sadhana` are NOT in this list.

3. Meanwhile, `find_sanskrit_terms()` in text_processor.py has patterns:
```python
common_terms = [
    r'\b(?:prana|prāṇa|pranayama|prāṇāyāma)\b',
    r'\b(?:asana|āsana|asanas)\b',
    # ... but NO nadi, muni, sadhana
]
```

4. The spell checker runs on the word "nadi":
   - Not in technical_terms → not skipped
   - Not matched by find_sanskrit_terms() → not skipped
   - pyspellchecker sees unknown word
   - Suggests closest match by edit distance: "nazi" (n-a-d-i → n-a-z-i = 1 edit!)
   - Correction is added with confidence

**Why this is architectural failure:**

The system treats Sanskrit as an exception list to maintain, but a yoga manuscript contains HUNDREDS of Sanskrit terms, many obscure. You cannot whitelist your way out of this.

**How a human proofreader avoids this:**

A human working on *The Life of Yoga* knows this is a yoga book. ANY unfamiliar word that "sounds Sanskrit" is presumed Sanskrit until proven otherwise. Context matters. The human has:
- Domain awareness (this is a yoga manuscript)
- Pattern recognition (word endings like -ana, -ini, -i suggest Sanskrit)
- Caution reflex (unfamiliar word in yoga context = probably not a typo)

---

### Problem 2: Capitalization False Positives (~65% of all "corrections")

**What's happening:**

```
Flagged: "\no" → "\nO" (2,208 times!)
Reason:  "Paragraph should start with capital letter"
```

**Root cause trace:**

The pattern for `missing_cap_start`:
```python
{
    "name": "missing_cap_start",
    "pattern": re.compile(r'(^|\n\s*)([a-z])'),
    "severity": Severity.ERROR,
    "description": "Paragraph should start with capital letter",
}
```

This matches ANY newline followed by lowercase. But PDF extraction creates newlines for **line wraps**, not just paragraph breaks.

Original PDF page:
```
The quick brown fox jumped over
the lazy dog. It was a nice day.
```

Extracted text:
```
The quick brown fox jumped over\nthe lazy dog. It was a nice day.
```

The pattern sees `\nthe` and flags it. But "the" is not starting a paragraph - it's continuing a sentence that wrapped at the page margin!

**Why this is architectural failure:**

The pattern has **zero context**. It doesn't know whether the character before `\n` ended a sentence or not. A newline after "." likely IS a paragraph break. A newline after "over" is NOT.

**How a human proofreader avoids this:**

A human reads the sentence and sees "jumped over / the lazy dog" as continuous prose. The newline is invisible to them semantically - they see sentence structure, not line breaks.

---

### Problem 3: Practice/Practise Confusion

**What's happening:**

The code treats `practice/practise` as a simple British/American spelling difference:
```python
self.british_american = {
    "practise": "practice",  # British → American
}
```

But British English actually has BOTH words with different meanings:
- "practise" = VERB ("I practise yoga daily")
- "practice" = NOUN ("the practice is ancient")

**Root cause:**

The system cannot distinguish parts of speech. Without knowing whether the word is used as a verb or noun, it cannot know which spelling is correct.

**Why this is architectural failure:**

Spelling rules that depend on grammar cannot be implemented with simple word-to-word mappings. The architecture assumes all corrections are context-free, but this one requires syntactic analysis.

**How a human proofreader avoids this:**

A human reads "I practice yoga" and mentally parses: subject-VERB-object. They know "practice" here is the verb, so British spelling requires "practise". The human performs grammatical analysis unconsciously.

---

### Problem 4: Query Noise (176 identical number queries)

**What's happening:**

Every occurrence of "44" generates a separate query asking "Spell out this number?". If "44" appears 50 times, we get 50 identical queries.

**Root cause trace:**

```python
numbers = re.findall(r'\b(\d{1,3})\b', text)
for num in numbers:
    decisions.append({
        "type": "number_format",
        "number": n,
        ...
    })
```

No deduplication. Each block's decisions are added independently.

**Why this is architectural failure:**

The system treats each correction as independent. But some decisions are **document-wide policies**, not per-instance choices. "Should we spell out numbers under 100?" is ONE decision that applies everywhere.

**How a human proofreader avoids this:**

A human makes a style decision ONCE: "This manuscript spells out numbers under a hundred." They then apply it consistently. They don't re-decide 176 times.

---

## Part 2: The Elegant Solution

### Guiding Principle: **Precision Over Detection**

A proofreader that damages manuscripts is worse than useless. We must:
- **Do no harm** - Never change correct text to incorrect text
- **When uncertain, ask** - Flag as query, don't auto-correct
- **Context is king** - Same word, different context = different decision

### Solution Architecture

```
                    ┌─────────────────────────────────┐
                    │     DOCUMENT CONTEXT LAYER      │
                    │  - Domain detection (yoga? lit?)│
                    │  - Style sheet (discovered)     │
                    │  - Document-wide decisions      │
                    └─────────────────┬───────────────┘
                                      │
                    ┌─────────────────▼───────────────┐
                    │      PRE-PROCESSING LAYER       │
                    │  - PDF artifact cleanup         │
                    │  - Real paragraph detection     │
                    │  - Sanskrit term discovery      │
                    └─────────────────┬───────────────┘
                                      │
                    ┌─────────────────▼───────────────┐
                    │      CONSERVATIVE CHECKER       │
                    │  - High-confidence only         │
                    │  - Skip foreign words           │
                    │  - Skip uncertain corrections   │
                    └─────────────────┬───────────────┘
                                      │
                    ┌─────────────────▼───────────────┐
                    │      QUERY DEDUPLICATION        │
                    │  - One decision per type        │
                    │  - Policy decisions grouped     │
                    └─────────────────────────────────┘
```

---

### Fix 1: Sanskrit Protection (Context-Aware Skip)

**The Insight:** Don't whitelist known Sanskrit; instead, **skip anything that MIGHT be Sanskrit**.

```python
class SanskritProtector:
    """
    Conservative Sanskrit detection.
    In a yoga manuscript, assume unfamiliar words are Sanskrit.
    """
    
    # Common Sanskrit word patterns (endings, structures)
    SANSKRIT_PATTERNS = [
        r'\w+ana$',      # sadhana, asana, dhyana, pranayama
        r'\w+ini$',      # yogini, kundalini
        r'\w+i$',        # muni, nadi, vritti
        r'\w+a$',        # yoga, prana, chakra, mudra, karma
        r'\w+am$',       # ashram
        r'\w+as$',       # asanas, chakras
        r'\w+ti$',       # vritti, shakti, bhakti
    ]
    
    # Known Sanskrit terms (expanded)
    KNOWN_SANSKRIT = {
        # Original list
        "yoga", "yogi", "yogini", "asana", "pranayama", "prana",
        "chakra", "mantra", "dharma", "karma", "kundalini", "samadhi",
        "dhyana", "pratyahara", "dharana", "sutra", "guna", "sattva",
        "rajas", "tamas", "vritti", "bandha", "mudra", "guru", "ashram",
        # MISSING TERMS - the cause of nadi→nazi
        "nadi", "nadis",          # Energy channels
        "muni",                    # Sage
        "sadhana",                # Spiritual practice
        "siddhi", "siddhis",      # Powers
        "shakti",                  # Energy/power
        "tantra", "tantric",      # Esoteric tradition
        "bhakti",                  # Devotion
        "jnana",                   # Knowledge
        "kriya",                   # Action/technique
        "vinyasa",                # Flow
        "hatha",                   # Force/effort yoga
        "raja",                    # Royal
        "ashtanga",               # Eight limbs
        "sankalpa",               # Intention
        "prakriti", "purusha",    # Nature/consciousness
        "maya",                    # Illusion
        "moksha", "nirvana",      # Liberation
        "samsara",                 # Cycle
        "atman", "brahman",       # Self/absolute
        "kosha", "koshas",        # Sheath
        "loka",                    # World/realm
        "deva", "devi",           # Divine beings
        "mandir",                  # Temple
        "puja",                    # Worship
        "kirtan", "bhajan",       # Devotional music
        "darshan",                 # Vision/seeing
        "seva",                    # Service
        "tapas",                   # Heat/discipline
        "ahimsa",                  # Non-violence
        "satya",                   # Truth
        "asteya",                  # Non-stealing
        "aparigraha",             # Non-possessiveness
        "brahmacharya",           # Continence
        "saucha",                  # Purity
        "santosha",               # Contentment
        "svadhyaya",              # Self-study
        "ishvara", "pranidhana",  # Surrender
    }
    
    def __init__(self, document_domain: str = "yoga"):
        self.domain = document_domain
        self.compiled_patterns = [re.compile(p, re.IGNORECASE) 
                                   for p in self.SANSKRIT_PATTERNS]
    
    def might_be_sanskrit(self, word: str) -> bool:
        """
        Returns True if word MIGHT be Sanskrit.
        When in doubt, return True (protect the word).
        """
        word_lower = word.lower()
        
        # Definite Sanskrit
        if word_lower in self.KNOWN_SANSKRIT:
            return True
        
        # Has IAST diacritics (ā, ī, ū, etc.)
        if IAST_PATTERN.search(word):
            return True
        
        # Matches Sanskrit word patterns
        for pattern in self.compiled_patterns:
            if pattern.match(word):
                return True
        
        # In yoga domain: unfamiliar short word = likely Sanskrit
        if self.domain == "yoga":
            if 3 <= len(word) <= 10:
                # If not in common English dictionary AND not a clear typo
                # → assume Sanskrit
                if self._is_unfamiliar_english(word):
                    return True
        
        return False
    
    def _is_unfamiliar_english(self, word: str) -> bool:
        """Check if word is likely NOT common English."""
        # This would use a frequency list or spell checker
        # Words that are common English misspellings shouldn't be protected
        # but unknown words in yoga context should be
        pass
```

**Implementation:**

Before any spell checking:
```python
def check_word(self, word: str, context: str = "") -> Optional[str]:
    # FIRST: Check if might be Sanskrit
    if self.sanskrit_protector.might_be_sanskrit(word):
        return None  # NEVER "correct" potential Sanskrit
    
    # Only now proceed with spell checking
    ...
```

---

### Fix 2: Intelligent Paragraph Detection

**The Insight:** A newline is only a paragraph break if it follows sentence-ending punctuation.

```python
def detect_true_paragraphs(text: str) -> str:
    """
    Distinguish PDF line-wrap newlines from real paragraph breaks.
    Returns text with only true paragraph breaks preserved as \n\n.
    """
    # Patterns that indicate END of sentence/paragraph
    SENTENCE_END = re.compile(r'[.!?]["\'""'']?\s*$')
    # Patterns that indicate CONTINUATION (mid-sentence wrap)
    MID_SENTENCE = re.compile(r'[a-z,;:\-]\s*$')
    
    lines = text.split('\n')
    cleaned_lines = []
    
    for i, line in enumerate(lines):
        line = line.rstrip()
        
        if not line:
            # Empty line = definite paragraph break
            cleaned_lines.append('')
            continue
        
        # Look at how previous line ended
        if i > 0 and cleaned_lines:
            prev_line = cleaned_lines[-1]
            
            if SENTENCE_END.search(prev_line):
                # Previous line ended sentence → this is new paragraph
                cleaned_lines.append(line)
            elif MID_SENTENCE.search(prev_line):
                # Previous line ended mid-sentence → this is continuation
                # Join with space instead of newline
                cleaned_lines[-1] = prev_line + ' ' + line.lstrip()
            else:
                # Uncertain → preserve as-is
                cleaned_lines.append(line)
        else:
            cleaned_lines.append(line)
    
    return '\n'.join(cleaned_lines)
```

Then modify the capitalization pattern:

```python
{
    "name": "missing_cap_start",
    "pattern": re.compile(r'(?<=[.!?]["\'""'']?\s)\s*([a-z])'),  # After sentence end only
    "type": CorrectionType.CAPITALIZATION,
    "severity": Severity.ERROR,
    "description": "Sentence should start with capital letter",
}
```

**Key change:** Don't flag based on `\n`. Flag based on actual sentence boundaries detected by punctuation.

---

### Fix 3: Practice/Practise Grammar-Aware Handling

**The Insight:** If we can't determine grammar, don't try to correct. Flag as query.

**Option A: Simple Heuristic (Good Enough)**

```python
def check_practise_practice(self, word: str, context: str) -> Optional[Correction]:
    """
    British English: practise=verb, practice=noun
    Use simple heuristics, flag uncertain cases as queries.
    """
    if self.region != "british":
        return None  # Only matters for British
    
    word_lower = word.lower()
    if word_lower not in ('practice', 'practise'):
        return None
    
    # Get surrounding context
    before = context[:context.find(word)].split()[-3:]  # 3 words before
    after = context[context.find(word)+len(word):].split()[:3]  # 3 words after
    
    # VERB indicators (should be 'practise' in British)
    verb_indicators = ['to', 'must', 'should', 'will', 'would', 'can', 'could', 
                       'may', 'might', "don't", "didn't", "doesn't", "won't",
                       'i', 'you', 'we', 'they', 'he', 'she', 'it']
    
    # NOUN indicators (should be 'practice' in British)
    noun_indicators = ['the', 'a', 'an', 'this', 'that', 'my', 'your', 'our',
                       'their', 'his', 'her', 'its', 'of', 'in', 'daily', 
                       'regular', 'spiritual', 'yoga']
    
    # Check indicators
    prev_word = before[-1].lower() if before else ''
    
    is_verb = prev_word in verb_indicators
    is_noun = prev_word in noun_indicators
    
    # Also check for verb forms: "practicing" should stay, "practice" as verb → "practise"
    if word_lower == 'practice' and is_verb:
        return Correction(
            original=word,
            corrected='practise' if word[0].islower() else 'Practise',
            severity=Severity.SUGGESTION,  # Not ERROR - we're not certain
            explanation="British English: verb form should be 'practise'",
        )
    elif word_lower == 'practise' and is_noun:
        return Correction(
            original=word,
            corrected='practice' if word[0].islower() else 'Practice',
            severity=Severity.SUGGESTION,
            explanation="British English: noun form should be 'practice'",
        )
    
    # Uncertain → flag as query
    if word_lower in ('practice', 'practise') and not (is_verb or is_noun):
        return Correction(
            original=word,
            corrected='',  # No auto-correction
            severity=Severity.QUERY,
            explanation="British English uses 'practise' (verb) and 'practice' (noun). Please verify usage.",
        )
    
    return None
```

**Option B: Skip Entirely (Safest)**

Given our "do no harm" principle, we could simply not attempt practice/practise correction:

```python
# In british_american mapping, REMOVE:
# "practise": "practice"  # Don't try to auto-correct this
```

Let humans handle this grammatically-dependent case.

---

### Fix 4: Query Deduplication

**The Insight:** Some decisions are policies, not per-instance. Deduplicate by decision type + content.

```python
class QueryDeduplicator:
    """
    Collapse identical queries into single policy decisions.
    """
    
    def __init__(self):
        self.seen_queries = {}  # signature → first query
        self.occurrence_counts = {}  # signature → count
    
    def _make_signature(self, query: Correction) -> str:
        """Create unique signature for deduplication."""
        if query.rule_ref == "number_format":
            # For numbers: dedupe by the number value
            return f"number_format:{query.original}"
        elif query.rule_ref == "capitalization_ambiguity":
            # For cap decisions: dedupe by the word
            return f"cap:{query.original.lower()}"
        else:
            # Default: dedupe by type + original text
            return f"{query.rule_ref}:{query.original}"
    
    def add(self, query: Correction) -> bool:
        """
        Add query. Returns True if this is a new unique query,
        False if it's a duplicate.
        """
        sig = self._make_signature(query)
        
        if sig in self.seen_queries:
            self.occurrence_counts[sig] += 1
            return False  # Duplicate
        
        self.seen_queries[sig] = query
        self.occurrence_counts[sig] = 1
        return True  # New
    
    def get_deduplicated_queries(self) -> List[Correction]:
        """Return deduplicated queries with occurrence counts."""
        result = []
        for sig, query in self.seen_queries.items():
            count = self.occurrence_counts[sig]
            if count > 1:
                # Update explanation to show it's a policy decision
                query.explanation = f"{query.explanation} (appears {count}× in manuscript)"
            result.append(query)
        return result
```

**Usage in proofread_document():**

```python
def proofread_document(blocks, style_engine):
    deduplicator = QueryDeduplicator()
    
    for block in blocks:
        corrections = proofreader.proofread_text(block.content, location)
        for c in corrections:
            if c.severity == Severity.QUERY:
                if deduplicator.add(c):  # Only add if new
                    result.queries.append(c)
            else:
                result.corrections.append(c)
    
    # Replace queries with deduplicated versions
    result.queries = deduplicator.get_deduplicated_queries()
```

**Result:** Instead of 176 queries asking "Spell out 44?", ONE query: "Spell out 44? (appears 176× in manuscript)"

---

## Part 3: Architecture Changes

### Before (Current)

```
PDF → Extract text → Pattern matching → Spell check → Add all corrections
                          ↓
                    No context
                    No domain awareness
                    No deduplication
```

### After (Proposed)

```
PDF → Clean extraction → Domain detection → Build document context
           ↓                    ↓                    ↓
    Fix PDF artifacts    "This is yoga"      Style decisions
           ↓                    ↓                    ↓
           └────────────────────┴────────────────────┘
                                ↓
                    Context-aware processing
                                ↓
                    ┌───────────┴───────────┐
                    ↓                       ↓
            High-confidence           Low-confidence
            corrections               → queries
                    ↓                       ↓
                    └───────────┬───────────┘
                                ↓
                        Query deduplication
                                ↓
                          Final output
```

### Key Changes

1. **Pre-processing layer** that cleans PDF artifacts BEFORE proofreading
2. **Domain detection** that adjusts sensitivity (yoga manuscript = protect Sanskrit)
3. **Context-aware spell checking** that considers surrounding text
4. **Confidence-based routing** - uncertain corrections become queries
5. **Post-processing deduplication** for document-wide policy decisions

---

## Part 4: Implementation Plan

### Phase 1: Emergency Fixes (Day 1)
**Goal:** Stop the bleeding. Prevent manuscript damage.

| Task | Time | Impact |
|------|------|--------|
| Expand Sanskrit skip list (add nadi, muni, sadhana + 50 more) | 1h | Prevents profanity insertion |
| Disable `missing_cap_start` pattern temporarily | 15m | Removes 2,208 false positives |
| Add query deduplication | 2h | Reduces 176 queries → 1 |
| Remove practice/practise from auto-correction | 15m | Prevents grammar errors |

**Day 1 Outcome:** Proofreader stops damaging manuscripts.

### Phase 2: Proper Fixes (Days 2-3)
**Goal:** Fix root causes properly.

| Task | Time | Impact |
|------|------|--------|
| Implement SanskritProtector class | 3h | Pattern-based protection |
| Implement detect_true_paragraphs() | 3h | Real paragraph vs line-wrap |
| Rewrite cap detection to use sentence boundaries | 2h | Accurate cap detection |
| Implement practice/practise heuristics | 2h | Grammar-aware handling |

**Day 3 Outcome:** Root causes fixed elegantly.

### Phase 3: Polish & Test (Days 4-5)
**Goal:** Verify quality, tune sensitivity.

| Task | Time | Impact |
|------|------|--------|
| Test on full Lifeyoga manuscript | 2h | Verify false positives eliminated |
| Test on other manuscripts (non-yoga) | 2h | Ensure no regression |
| Tune Sanskrit pattern thresholds | 2h | Balance protection vs detection |
| Document changes | 1h | Knowledge preservation |

**Day 5 Outcome:** Production-ready, high-precision proofreader.

---

## Part 5: Time Estimate

| Phase | Duration | Deliverable |
|-------|----------|-------------|
| Emergency fixes | 4 hours | Bleeding stopped |
| Root cause fixes | 10 hours | Architecture improved |
| Testing & polish | 6 hours | Quality verified |
| **Total** | **20 hours** | **Precision proofreader** |

**Calendar time:** 2-3 days of focused work.

---

## Part 6: Risk Assessment

### Risks After Fix

| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|------------|
| Over-protection of Sanskrit (miss actual typos) | Medium | Low | Tune pattern specificity |
| New edge cases in paragraph detection | Medium | Medium | Comprehensive test suite |
| Practice/practise heuristic wrong sometimes | Medium | Low | Flag uncertain as query |
| Performance impact of context checking | Low | Low | Optimize hot paths |

### Residual Risks

| Risk | Nature | Acceptance |
|------|--------|------------|
| Can't catch all typos in Sanskrit-heavy text | Precision trade-off | Better than damaging text |
| Some legitimate cap errors missed | False negative | Better than 2,208 false positives |
| Grammar-dependent corrections imperfect | Architectural limit | Queries catch uncertain cases |

---

## Part 7: Success Metrics

### Before (Current State)

| Metric | Value | Status |
|--------|-------|--------|
| False positive rate | ~70% (2,208/3,413) | ❌ Unacceptable |
| Sanskrit protection | 0% (nadi→nazi) | ❌ Dangerous |
| Query noise | 176 identical | ❌ Unusable |
| Manuscript damage | Active | ❌ Critical |

### After (Target State)

| Metric | Value | Status |
|--------|-------|--------|
| False positive rate | <5% | ✅ Acceptable |
| Sanskrit protection | 100% | ✅ No profanity |
| Query deduplication | 1 per decision type | ✅ Usable |
| Manuscript damage | None | ✅ Do no harm |

---

## Conclusion

The proofreader's problems stem from **context-blindness**:

1. Sanskrit mangled because **spell checker doesn't know this is yoga**
2. Caps flagged because **pattern doesn't distinguish paragraphs from line wraps**
3. Practice/practise wrong because **can't detect verb vs noun**
4. Query noise because **no document-wide policy awareness**

The elegant solution adds context at every level:
- **Domain context** (protect Sanskrit in yoga manuscripts)
- **Structural context** (real paragraphs vs PDF artifacts)
- **Grammatical context** (or admit uncertainty)
- **Document context** (deduplicate policy decisions)

**The principle:** When uncertain, don't guess. Ask. A proofreader that admits uncertainty is trustworthy. One that confidently changes "nadi" to "nazi" is dangerous.

---

*CTO Elegant Solution*  
*Ready for implementation*
