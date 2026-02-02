# Proofreader Edge Cases & Issues List

**Created:** 27 January 2026  
**Purpose:** Track all edge cases for testing and implementation  
**For:** CEO review

---

## NEW ISSUES FROM TEST MANUSCRIPT

### 1. Multi-Language / Multi-Script Content
**Example from CEO:**
```
बुद्धियुक्तो जहातीह उभे सुकृतदुष्कृते ।
तस्माद्योगाय युज्यस्व योगः कर्मसु कौशलम् ॥ २.५०॥

(भगवद्गीता)

The wise, united in Yoga, abandon the fruits of actions, both good and bad.
Therefore, be steadfast in Yoga. Yoga is skill in action (Bhagavad Gita 2.50)
```

**Questions:**
- [ ] How do we handle Devanagari script alongside English?
- [ ] Do we proofread the Sanskrit? (Likely no - different language)
- [ ] Do we proofread the English translation? (Yes)
- [ ] How do we detect script boundaries?
- [ ] What about other scripts? (Chinese, Arabic, Hebrew, Greek, etc.)

**Recommended approach:**
- Detect script changes
- Proofread English portions normally
- Flag non-Latin scripts as "out of scope - different language"
- Do NOT attempt to proofread/modify non-Latin text

---

### 2. Translation Accuracy Checking
**CEO asked:** "The proofreader needs to be able to check if the translation is accurate"

**Analysis:** This is **OUT OF SCOPE for proofreading**. Translation verification requires:
- Source language expertise
- Translation editing skills
- This is a separate discipline (translation editing, not proofreading)

**Recommended approach:**
- Flag presence of translated content
- Note: "Translation accuracy not verified - requires specialist review"
- This should be a separate service/agent if needed

---

### 3. Images & Visual Content (from test manuscript)
- [ ] Images preserved during editing?
- [ ] Captions proofread correctly?
- [ ] Image positions stable after text edits?
- [ ] Charts/diagrams flagged as "text not accessible"?

---

### 4. PDF Handling
- [ ] PDF with images - can we extract text reliably?
- [ ] Do images survive the round-trip?
- [ ] Formatting preserved?
- [ ] This is a harder challenge than Word docs

---

## PREVIOUSLY IDENTIFIED EDGE CASES

### From Test Suite (34 cases built)
- Over-editing (5 tests)
- Out-of-scope errors (5 tests)
- Genre-specific handling (8 tests)
- Dialect preservation (2 tests)
- Voice preservation (2 tests)
- Timeline verification (2 tests)

### From Style Guide Research
- Conflicting style rules between guides
- House style overrides
- Word lists (blond/blonde, awhile/a while, till/'til)
- Prohibited words/constructions

---

## NOT YET BUILT INTO TESTS

### Multi-Script Content
- [ ] Devanagari + English
- [ ] Chinese + English
- [ ] Arabic + English (RTL script!)
- [ ] Greek + English (academic texts)
- [ ] Hebrew + English
- [ ] Mixed Cyrillic/Latin (Russian names)

### Technical Elements
- [ ] Mathematical notation
- [ ] Chemical formulas
- [ ] Musical notation
- [ ] Code blocks/programming
- [ ] URLs and hyperlinks

### Complex Formatting
- [ ] Footnotes/endnotes
- [ ] Cross-references
- [ ] Index entries
- [ ] Bibliography/citations
- [ ] Running heads (FUTURE - page proofs)

---

## FUTURE CHALLENGE (NOT NOW)

### Page Proofs / Laid-Out Proofs (PDF)
*CEO noted: "Think it through, then talk after current challenge"*

Elements to handle:
- Running heads
- Headers/footers
- Page numbers
- Indexes
- Visual material placement
- Widow/orphan control
- Line breaks
- Page breaks

---

## DISCOVERED FROM PROOFREADING SIMULATION (27 Jan 2026)

### Simulated Proofreading: Test Manuscript Sample

**Sample analyzed:** Pages 1-20 of extracted text (Lifeyoga TTC Manual)

#### Errors We WOULD Catch:

1. **Subject-verb agreement**
   - "The wise, united in Yoga, abandons the fruits" → "abandon" (plural subject)
   - "If the strings are too tight... the sound is off" → correct as-is (good)

2. **Consistency issues**
   - "Samakhya" vs "Samkhya" (spelling varies in document)
   - "Yoga" capitalisation (mostly consistent, capitalised)
   - "asana" vs "Asana" (inconsistent capitalisation)

3. **Formatting artifacts from PDF extraction**
   - "Samakhya:" split across lines → appears as "Samakhya:\nNoticing"
   - Broken words: "Motilal\nBanarsidass\nPublishing\nHouse" (each word on separate line)
   - Extra whitespace throughout

4. **Minor punctuation**
   - Missing Oxford commas in lists
   - Inconsistent em-dash usage

5. **Word-level issues**
   - "practise" vs "practice" (UK/US variant)
   - Potential homophone confusion (would catch)

#### Errors We MIGHT Miss or Flag Incorrectly:

1. **Intentional stylistic choices**
   - Poetic line breaks in opening pages
   - Placeholder text: "(Cover Designer's Name)" - legitimate placeholder?
   
2. **Domain-specific terminology**
   - Sanskrit transliterations (IAST diacritics)
   - Yoga terms: "dhyana", "pratyahara", "nadi"
   - Need vocabulary list to avoid false positives

3. **PDF extraction artifacts**
   - We can flag but may not know what's intentional
   - Line breaks might be intentional (poems) or artifacts

4. **Translation accuracy**
   - Cannot verify Sanskrit→English accuracy
   - Can only check consistency

#### New Edge Cases Identified:

| Case | Example | Handling |
|------|---------|----------|
| Placeholder text | "(Team Members' Names)" | Query: legitimate placeholder? |
| PDF line break artifacts | "Motilal\nBanarsidass" | Flag as potential extraction issue |
| UK/US variant mixing | "practise" + "practicing" | Query for consistency |
| Capitalisation of yoga terms | "Asana" vs "asana" | Query for style decision |
| Footnote markers in text | "[Footnote: *A sacred grass...]" | Preserve, proofread content |
| Poetic/intentional formatting | Opening pages with short lines | Don't "fix" intentional style |

---

### PDF-Specific Edge Cases (New Category)

| Case | Issue | Handling |
|------|-------|----------|
| Multi-column extraction | Text may interleave incorrectly | Note in report, flag suspicious transitions |
| Figure captions | May extract separately from context | Maintain page reference for manual matching |
| Headers/footers | May appear in middle of paragraphs | Detect patterns, strip or mark |
| Hyphenated line breaks | "medi-\ntation" | Reconstruct common patterns |
| Page numbers in text | "[PAGE 42]" appearing mid-sentence | Strip page markers |
| OCR errors | "rn" → "m", "cl" → "d" | Flag unusual words |
| Table content | Loss of structure | Note as "Table content - verify formatting" |

---

### Multi-Script Edge Cases (New Category)

| Case | Issue | Handling |
|------|-------|----------|
| IAST transliteration | "dhyāna" with macron | Preserve diacritics, proofread as Latin |
| Mixed-script paragraph | Hindi-English code-mixing | Proofread English portions only |
| Script detection edge | Single Greek letter in math | Don't flag whole paragraph as Greek |
| RTL script mixing | English in Arabic text | Handle text direction carefully |
| Unicode normalization | Multiple ways to encode same char | Normalize for comparison, preserve for output |
| Verse numbering | "॥१.२॥" vs "॥1.2॥" | Note inconsistency, don't "fix" |

---

### Translation Checking Edge Cases (New Category)

| Case | Issue | Handling |
|------|-------|----------|
| Intentional term variation | "dhyana" = meditation AND contemplation (different contexts) | Query but respect author choice |
| Paraphrase vs literal | Summary translation vs word-for-word | Note length discrepancy, don't judge |
| Multiple source traditions | Different verse numbering systems | Note, don't assume error |
| Partial translations | Some verses untranslated | Note: "Verse without apparent translation" |
| Secondary citations | Translation from another translation | Cannot verify chain of translation |

---

*This list will grow as we test. Review with CEO regularly.*
