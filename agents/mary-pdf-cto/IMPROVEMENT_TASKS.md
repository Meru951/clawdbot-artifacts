# Proofreader V3 Improvement Tasks

## Priority: URGENT (Meru's directive)

Goal: Match human proofreader quality on the "Between Yesterday and Tomorrow" manuscript.

## Gap Analysis Results

Compared Mary's output against human proofreader's 2,559 annotations on 14 pages.

### What Mary CATCHES WELL ✅
- Spelling errors (e.g., "daquiris" → "daiquiris")
- Punctuation consistency
- Hyphenation (ponytailed → pony-tailed)
- Oxford comma application
- Intelligent queries about style

### What Mary MISSES ❌

1. **Word Choice Changes (Stylistic)**
   - Example: "which is probably" → "that is probably"
   - Human made 4+ such changes in sample pages
   - These are "which/that" distinction fixes

2. **Tense/Verb Form Changes**
   - Example: "ones I went to before" → "ones I've been to before"
   - Human preferred present perfect over simple past in some contexts

3. **Missing Word Insertions**
   - Human added "whether" where it was missing
   - Detecting contextually missing words is hard

4. **Single Letter Typos**
   - Human caught missing letters (n, s, o, etc.)
   - These might be PDF extraction issues or OCR-like errors

## Improvement Actions Required

### Task 1: Add Which/That Distinction Rule
- Add explicit check for restrictive vs non-restrictive clauses
- Flag "which" without comma for review
- Suggest "that" for restrictive clauses

### Task 2: Improve Tense Consistency Checking
- Track tense usage across paragraphs
- Flag tense shifts that seem unintentional
- Focus on past simple vs present perfect

### Task 3: Enhance Missing Word Detection
- Use GPT-5.2's understanding of sentence completion
- Check for sentences that feel incomplete
- Look for common omission patterns

### Task 4: Validate PDF Text Extraction
- Compare extracted text with PDF character-by-character
- Flag potential OCR/extraction errors
- Check for missing characters

## Test Protocol

1. Run improved proofreader on same 14 pages
2. Compare against human annotations
3. Measure:
   - True positives (both caught)
   - False negatives (human caught, Mary missed)
   - False positives (Mary caught, human didn't mark)
4. Target: >80% recall on human corrections

## Anti-Cheat Verification

Mary does NOT have access to:
- `manuscripts/Original_Between Yesterday and Tomorrow.pdf` (human-annotated file)
- This IMPROVEMENT_TASKS.md should not contain specific corrections from that file

Mary CAN access:
- `manuscripts/Between_Yesterday_and_Tomorrow_v1.pdf` (clean manuscript)
- Her own extracted text files
- Proofreader V3 source code

---
Created: 2026-01-31 13:50
Priority: #1 for today per Meru
