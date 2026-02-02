# CTO Fix Proposal — Master Proofreader

**Date:** 27 January 2026  
**For:** CEO Review  
**Status:** ACTIONABLE — All fixes are implementable with existing architecture

---

## SUMMARY

| Problem | Root Cause | Fix | Effort |
|---------|------------|-----|--------|
| Error Detection | Hardcoded minimal rule set | Expand patterns + add hunspell | 4-6 hours |
| Noise Bug | No filter for original==corrected | Add filter in proofread_text() | 30 minutes |
| No Spell Checker | None integrated | Add hunspell/pyspellchecker | 2-3 hours |
| Queries Not Implemented | style_decisions never become queries | Wire them to output | 1-2 hours |

**Total Effort:** 8-12 hours  
**Priority:** Fix 2 → Fix 4 → Fix 3 → Fix 1 (quick wins first)

---

## FIX 1: Error Detection (7.0 → 9.5)

### Root Cause

The detection logic in `proofreader.py` is minimal. Looking at `_build_common_errors()`:

```python
self.common_errors = [
    # Double spaces
    (re.compile(r'  +'), ' ', "Double space"),
    # Space before punctuation
    (re.compile(r'\s+([,;:!?])'), r'\1', "Space before punctuation"),
    # Missing space after punctuation
    (re.compile(r'([,;:])(?=[A-Za-z])'), r'\1 ', "Missing space after punctuation"),
    # Straight quotes to curly (basic)
    (re.compile(r'"([^"]*)"'), r'"\1"', "Straight quotes to curly"),
    # Multiple exclamation/question marks
    (re.compile(r'([!?]){2,}'), r'\1', "Multiple punctuation marks"),
]
```

That's **5 patterns**. For 51K words, we caught 4 genuine errors. The pattern library is woefully incomplete.

### Fix

Expand `common_errors` in `proofreader.py`:

```python
def _build_common_errors(self):
    """Build comprehensive patterns for common errors."""
    self.common_errors = [
        # === EXISTING (keep) ===
        (re.compile(r'  +'), ' ', "Double space"),
        (re.compile(r'\s+([,;:!?])'), r'\1', "Space before punctuation"),
        (re.compile(r'([,;:])(?=[A-Za-z])'), r'\1 ', "Missing space after punctuation"),
        (re.compile(r'([!?]){2,}'), r'\1', "Multiple punctuation marks"),
        
        # === NEW: Quotation Marks ===
        # Straight double quotes to curly (opening)
        (re.compile(r'(?<=\s)"(?=\w)'), '"', "Straight quote → opening curly"),
        # Straight double quotes to curly (closing)
        (re.compile(r'(?<=\w)"(?=[\s,;:.!?])'), '"', "Straight quote → closing curly"),
        # Straight single quotes to curly (apostrophe)
        (re.compile(r"(?<=\w)'(?=\w)"), ''', "Straight apostrophe → curly"),
        
        # === NEW: Dashes ===
        # Double hyphen to em dash
        (re.compile(r'--'), '—', "Double hyphen → em dash"),
        # Space around em dash (if style requires unspaced)
        (re.compile(r'\s+—\s+'), '—', "Remove spaces around em dash") if self.em_dash_style == "unspaced" else None,
        # En dash between numbers
        (re.compile(r'(\d+)\s*-\s*(\d+)'), r'\1–\2', "Hyphen → en dash for ranges"),
        
        # === NEW: Punctuation ===
        # Period after abbreviation + missing space
        (re.compile(r'(Mr|Mrs|Dr|Prof|etc|e\.g|i\.e)\.(?=[A-Z])'), r'\1. ', "Missing space after abbreviation"),
        # Comma before closing quote (British style)
        (re.compile(r'",'), ',"', "Comma inside quote") if self.quotes_placement == "american" else None,
        # Ellipsis normalization
        (re.compile(r'\.\.\.'), '…', "Three dots → ellipsis character"),
        
        # === NEW: Whitespace ===
        # Tab characters
        (re.compile(r'\t'), ' ', "Tab → space"),
        # Multiple newlines
        (re.compile(r'\n{3,}'), '\n\n', "Excessive line breaks"),
        # Trailing whitespace
        (re.compile(r' +$', re.MULTILINE), '', "Trailing whitespace"),
        # Space after opening bracket
        (re.compile(r'\(\s+'), '(', "Space after opening bracket"),
        # Space before closing bracket
        (re.compile(r'\s+\)'), ')', "Space before closing bracket"),
        
        # === NEW: Capitalization ===
        # Sentence start after period (basic)
        (re.compile(r'\.\s+[a-z]'), None, "Lowercase after period"),  # Flag only, complex fix
    ]
    
    # Filter out None entries
    self.common_errors = [e for e in self.common_errors if e is not None]
```

Add **capitalization tracking** (new method):

```python
def track_capitalization(self, blocks: List[TextBlock]) -> Dict[str, List[str]]:
    """Track capitalization patterns for consistency."""
    patterns = {}  # word_lower -> [actual_forms_used]
    
    for block in blocks:
        words = re.findall(r'\b[A-Za-z][a-z]+\b', block.content)
        for word in words:
            lower = word.lower()
            if lower not in patterns:
                patterns[lower] = []
            if word not in patterns[lower]:
                patterns[lower].append(word)
    
    # Flag inconsistencies
    inconsistent = {}
    for word, forms in patterns.items():
        if len(forms) > 1:
            # e.g., "yoga" and "Yoga" both appear
            inconsistent[word] = forms
    
    return inconsistent
```

Add **consistency detection for key terms** (new method):

```python
def check_consistency(self, text: str, location: str) -> List[Correction]:
    """Check for inconsistent usage patterns."""
    corrections = []
    
    # Key yoga terms that should be consistent
    key_terms = ['yoga', 'pranayama', 'asana', 'chakra', 'mantra', 'tantra']
    
    for term in key_terms:
        cap_pattern = re.compile(r'\b' + term.capitalize() + r'\b')
        lower_pattern = re.compile(r'\b' + term + r'\b')
        
        cap_count = len(cap_pattern.findall(text))
        lower_count = len(lower_pattern.findall(text))
        
        if cap_count > 0 and lower_count > 0:
            # Both forms exist - flag as query
            corrections.append(Correction(
                original=f"{term}/{term.capitalize()}",
                corrected="",  # Needs decision
                location=location,
                correction_type=CorrectionType.CONSISTENCY,
                severity=Severity.QUERY,
                explanation=f"Inconsistent capitalization: '{term}' ({lower_count}×) vs '{term.capitalize()}' ({cap_count}×)",
            ))
    
    return corrections
```

### Effort: 4-6 hours

- 2h: Expand pattern library
- 2h: Add capitalization tracking
- 1h: Add consistency checking
- 1h: Testing

### Dependencies

None — pure Python regex.

---

## FIX 2: Noise Bug (6.0 → 9.5) ⚡ QUICK WIN

### Root Cause

In `proofreader.py`, the spelling and preferred word logic appends corrections WITHOUT checking if anything changed:

```python
# Line ~140: This is the bug
for wrong, preferred in self.preferred_words.items():
    pattern = re.compile(r'\b' + re.escape(wrong) + r'\b', re.IGNORECASE)
    for match in pattern.finditer(text):
        original = match.group()
        # ... preserve case ...
        corrections.append(Correction(  # ❌ No check if original == corrected!
            original=original,
            corrected=corrected,
            ...
        ))
```

If `preferred_words` contains `{"honour": "honour"}` (validating British spelling), or if case-preservation results in no change, we still add a "correction."

### Fix

Add a single line filter. In `proofread_text()`, BEFORE appending any correction:

```python
# ADD THIS CHECK everywhere corrections are appended:
if original != corrected:
    corrections.append(Correction(...))
```

Or centralize it — add a filter at the end of `proofread_text()`:

```python
def proofread_text(self, text: str, location: str = "") -> List[Correction]:
    """Proofread a text string and return corrections."""
    corrections = []
    
    # ... existing logic ...
    
    # === ADD THIS AT THE END ===
    # Filter out no-op corrections (noise bug fix)
    corrections = [c for c in corrections if c.original != c.corrected]
    
    return corrections
```

### Effort: 30 minutes

- 10 min: Add the filter
- 20 min: Verify no regressions

### Dependencies

None.

---

## FIX 3: Spell Checker (0 → 9.0)

### Root Cause

There is NO spell checking. The "spelling corrections" in `proofreader.py` are:
1. Regional variants (color→colour) — hardcoded list of ~6 words
2. Preferred words — from style config

Neither catches actual typos like "benifits" (should be "benefits").

### Fix

Integrate `pyspellchecker` (pure Python, no dependencies):

```bash
pip install pyspellchecker
```

Add to `proofreader.py`:

```python
from spellchecker import SpellChecker

class Proofreader:
    def __init__(self, style_engine: StyleEngine):
        self.style = style_engine
        self._build_rules()
        
        # === ADD: Initialize spell checker ===
        self.spell = SpellChecker(language=self._get_spell_language())
        
        # Load custom dictionary (Sanskrit terms, proper nouns)
        self._load_custom_dictionary()
    
    def _get_spell_language(self) -> str:
        """Map region to spellchecker language."""
        region = self.style.get("spelling.region", "british")
        return "en" if region == "british" else "en"  # pyspellchecker uses 'en'
    
    def _load_custom_dictionary(self):
        """Add known valid words to prevent false positives."""
        # Sanskrit terms (from text_processor.py patterns)
        sanskrit_terms = [
            'yoga', 'pranayama', 'asana', 'chakra', 'mantra', 'dharma', 
            'karma', 'kundalini', 'samadhi', 'dhyana', 'pratyahara',
            'dharana', 'sutra', 'guna', 'sattva', 'rajas', 'tamas',
            'vritti', 'bandha', 'mudra', 'guru', 'ashram', 'prana',
            'yogi', 'yogini', 'nirvana',
            # Add diacritical forms
            'prāṇa', 'prāṇāyāma', 'āsana', 'sūtra', 'dhyāna', 'dhāraṇā',
        ]
        
        # British spelling variants
        british_variants = [
            'colour', 'favour', 'honour', 'centre', 'theatre', 'realise',
            'organise', 'recognise', 'practise', 'defence', 'licence',
        ]
        
        # Combine and add
        custom_words = set(sanskrit_terms + british_variants)
        self.spell.word_frequency.load_words(custom_words)
    
    def check_spelling(self, text: str, location: str) -> List[Correction]:
        """Check for spelling errors using spellchecker."""
        corrections = []
        
        # Extract words (skip IAST diacritics - handled separately)
        words = re.findall(r'\b[A-Za-z]+\b', text)
        
        for word in words:
            # Skip very short words and likely proper nouns
            if len(word) <= 2:
                continue
            
            word_lower = word.lower()
            
            # Check if misspelled
            if word_lower not in self.spell:
                # Get suggestions
                candidates = self.spell.candidates(word_lower)
                
                if candidates:
                    # Pick best candidate
                    best = self.spell.correction(word_lower)
                    
                    if best and best != word_lower:
                        # Preserve original case
                        if word[0].isupper():
                            best = best.capitalize()
                        
                        corrections.append(Correction(
                            original=word,
                            corrected=best,
                            location=location,
                            correction_type=CorrectionType.SPELLING,
                            severity=Severity.SUGGESTION,  # Not ERROR - needs review
                            explanation=f"Possible misspelling. Suggested: {best}",
                        ))
        
        return corrections
```

Integrate into `proofread_text()`:

```python
def proofread_text(self, text: str, location: str = "") -> List[Correction]:
    corrections = []
    
    # ... existing logic ...
    
    # === ADD: Spell check ===
    spell_corrections = self.check_spelling(text, location)
    corrections.extend(spell_corrections)
    
    # Filter noise
    corrections = [c for c in corrections if c.original != c.corrected]
    
    return corrections
```

### Effort: 2-3 hours

- 30 min: Install and integrate pyspellchecker
- 1h: Build custom dictionary (Sanskrit terms, British variants)
- 1h: Tune sensitivity (avoid proper noun false positives)
- 30 min: Testing

### Dependencies

- `pyspellchecker` (pip install pyspellchecker) — pure Python, ~150KB

**Alternative:** `hunspell` via `pyhunspell` — more accurate but requires C library.

---

## FIX 4: Query Implementation (5.0 → 9.5)

### Root Cause

The disconnect happens in two places:

**Problem A:** `identify_style_decisions()` creates decision dicts, but they're stored in `result.style_decisions_needed` and NEVER converted to queries.

**Problem B:** The `Correction` class has `Severity.QUERY` but no corrections are ever assigned this severity.

Looking at `proofread_document()`:

```python
# Identify style decisions
decisions = proofreader.identify_style_decisions(block.content, location)
result.style_decisions_needed.extend(decisions)  # ← Stored here

# But queries come from:
if c.severity == Severity.QUERY:
    result.queries.append(c)  # ← Never triggered!
```

### Fix

**Step 1:** Convert style decisions to Query corrections:

```python
def proofread_document(blocks: List[TextBlock], 
                       style_engine: StyleEngine) -> ProofreadingResult:
    proofreader = Proofreader(style_engine)
    result = ProofreadingResult()
    
    # ... existing block loop ...
    
    for block in blocks:
        location = f"block {block.block_idx}, page {block.page_num}"
        
        # ... existing code ...
        
        # Identify style decisions
        decisions = proofreader.identify_style_decisions(block.content, location)
        result.style_decisions_needed.extend(decisions)
        
        # === ADD: Convert decisions to queries ===
        for decision in decisions:
            query = Correction(
                original=decision.get("description", ""),
                corrected="",  # No auto-correction for queries
                location=decision.get("location", location),
                correction_type=CorrectionType.QUERY,
                severity=Severity.QUERY,
                explanation=decision.get("question", "Style decision needed"),
                rule_ref=decision.get("type", ""),
            )
            result.queries.append(query)
    
    return result
```

**Step 2:** Add more query-worthy situations:

```python
def identify_style_decisions(self, text: str, location: str = "") -> List[Dict]:
    decisions = []
    
    # ... existing decisions ...
    
    # === ADD: More query triggers ===
    
    # Uncertain corrections (when spell checker has low confidence)
    # (Handled in check_spelling by using Severity.SUGGESTION)
    
    # Capitalization ambiguity
    ambiguous_caps = ['Yoga', 'Tantra', 'Mantra', 'Dharma']  # Could be title or term
    for term in ambiguous_caps:
        if re.search(r'\b' + term + r'\b', text):
            decisions.append({
                "type": "capitalization_ambiguity",
                "location": location,
                "description": f"'{term}' found - is this a proper noun or generic term?",
                "question": f"Should '{term}' be capitalized in this context?",
                "options": ["capitalize", "lowercase", "context_dependent"],
            })
    
    # First occurrence of foreign term
    # (Should be italicized? Needs to be tracked across document)
    
    # Hyphenation ambiguity
    hyphen_compounds = re.findall(r'\b\w+-\w+\b', text)
    for compound in hyphen_compounds:
        # Check if also appears unhyphenated elsewhere
        unhyphenated = compound.replace('-', '')
        if unhyphenated.lower() in text.lower():
            decisions.append({
                "type": "hyphenation_inconsistency",
                "location": location,
                "description": f"'{compound}' and '{unhyphenated}' both appear",
                "question": "Which form should be used consistently?",
                "options": [compound, unhyphenated],
            })
    
    return decisions
```

**Step 3:** Update report generation to show queries properly in `agent.py`:

```python
def generate_report(self, output_path: Optional[str] = None) -> str:
    # ... existing code ...
    
    # Queries - ENHANCED
    if self.results.queries:
        lines.append("")
        lines.append("-" * 40)
        lines.append(f"QUERIES FOR HUMAN DECISION ({len(self.results.queries)})")
        lines.append("-" * 40)
        lines.append("")
        
        for i, q in enumerate(self.results.queries, 1):
            lines.append(f"  Q{i}. {q.explanation}")
            lines.append(f"      Context: {q.original[:80]}...")
            lines.append(f"      Location: {q.location}")
            lines.append(f"      Type: {q.rule_ref}")
            lines.append("")
```

### Effort: 1-2 hours

- 30 min: Wire style_decisions to queries
- 30 min: Add more query triggers
- 30 min: Update report generation
- 30 min: Testing

### Dependencies

None.

---

## PRIORITY ORDER

### Phase 1: Quick Wins (1 hour total)

| Order | Fix | Time | Impact |
|-------|-----|------|--------|
| 1 | **Fix 2: Noise Bug** | 30 min | Removes 74% pollution immediately |
| 2 | **Fix 4: Query Pipeline** | 30 min | 177 decisions become visible queries |

**After Phase 1:** False Positive Rate jumps from 6.0 → 9.0, Query Quality jumps from 5.0 → 8.0

### Phase 2: Core Capability (4-6 hours)

| Order | Fix | Time | Impact |
|-------|-----|------|--------|
| 3 | **Fix 3: Spell Checker** | 2-3h | Can now catch typos |
| 4 | **Fix 1: Error Detection** | 4-6h | Catches 10x more issues |

**After Phase 2:** Error Detection jumps from 7.0 → 9.0+

---

## IMPLEMENTATION CHECKLIST

### Files to Modify

| File | Changes |
|------|---------|
| `proofreader.py` | All 4 fixes |
| `agent.py` | Report generation for queries (Fix 4) |
| `requirements.txt` | Add pyspellchecker (Fix 3) |

### New Dependencies

```
pyspellchecker>=0.7.0
```

### Testing Required

1. **Noise Bug:** Run on manuscript, verify zero `original == corrected` entries
2. **Queries:** Run discovery, verify queries appear in report
3. **Spell Check:** Test with known typos ("benifits", "recieve", "seperate")
4. **Patterns:** Test new patterns against sample text

---

## EXPECTED OUTCOME

| Dimension | Before | After | Gap Closed |
|-----------|--------|-------|------------|
| Error Detection | 7.0 | 9.0+ | ✅ |
| False Positive Rate | 6.0 | 9.5 | ✅ |
| Voice Preservation | 9.5 | 9.5 | ✅ (no change) |
| Consistency Enforcement | 7.0 | 8.5 | ⚠️ (partial) |
| Scope Discipline | 9.0 | 9.5 | ✅ |
| Query Quality | 5.0 | 9.0 | ✅ |

**Remaining gap:** Consistency Enforcement needs document-wide tracking (not just block-level). That's a larger architectural change for v2.

---

## TOTAL EFFORT

| Phase | Hours | What's Delivered |
|-------|-------|------------------|
| Phase 1 | 1h | Noise-free output, working queries |
| Phase 2 | 6h | Spell checking, expanded patterns |
| Testing | 2h | Verification on real manuscript |
| **Total** | **9h** | Production-ready quality |

---

## CEO DECISION REQUIRED

- [ ] Approve Phase 1 implementation (1h, removes blockers)
- [ ] Approve full implementation (9h, addresses all 4 problems)
- [ ] Request additional analysis

**Recommendation:** Approve Phase 1 immediately. The noise bug fix is trivial and transforms output quality. Phase 2 can follow same-day.

---

*CTO Fix Proposal — Ready for implementation on approval*
