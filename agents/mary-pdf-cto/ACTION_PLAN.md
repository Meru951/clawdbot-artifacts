# Mary's Action Plan — PDF Markup Proofreader

**Rule:** Complete each step fully. Prove it works. Only then move to the next.

Claire will check your work at each gate. No skipping ahead.

---

## PHASE 1: FOUNDATION (Day 1)

### Step 1.1: PDF Slicing
**Task:** Build a script that takes a PDF and slices it into three parts:
- Front matter (prelims)
- Main text (body)
- Back matter

**Deliverable:** 
- Script at `/pdf-markup-proofreader/src/slicer.py`
- Run it on `Between_Yesterday_and_Tomorrow_v1.pdf`
- Output three separate PDFs in `/output/sliced/`

**Gate:** Claire verifies the three PDFs exist and the splits make sense.

---

### Step 1.2: Book Map Generator
**Task:** Build a script that analyses a PDF and outputs a "book map":
- Page count per section
- Folio style detected (roman/arabic/none)
- TOC detected (yes/no, page range)
- Running head pattern detected

**Deliverable:**
- Script at `/pdf-markup-proofreader/src/book_map.py`
- Run it on the original PDF
- Output JSON at `/output/book_map.json`

**Gate:** Claire reviews the JSON and confirms it accurately describes the book.

---

## PHASE 2: TEXT EXTRACTION (Day 1-2)

### Step 2.1: Clean Text Extraction
**Task:** Build a script that extracts text from each page:
- Remove page furniture (folios, running heads)
- Repair broken words from line-end hyphenation
- Preserve reading order
- Output one text file per page

**Deliverable:**
- Script at `/pdf-markup-proofreader/src/extractor.py`
- Run it on 10 sample pages (front, middle, back)
- Output text files in `/output/extracted/`

**Gate:** Claire reads 3 random pages and confirms text is clean and readable.

---

### Step 2.2: Coordinate Mapping
**Task:** Build a function that maps each extracted word back to its PDF coordinates (x, y, page).

**Deliverable:**
- Function in `/pdf-markup-proofreader/src/coordinates.py`
- Demo: given a word on page 50, return its bounding box
- Output test results showing 10 words with correct coordinates

**Gate:** Claire verifies coordinates are accurate (within 2pt tolerance).

---

## PHASE 3: TEXT PROOFREADING (Day 2-3)

### Step 3.1: Proofreader Integration
**Task:** Connect the extracted text to the Proofreader V3 engine (or equivalent):
- Send clean text in
- Receive corrections and queries out
- Map corrections back to page coordinates

**Deliverable:**
- Integration script at `/pdf-markup-proofreader/src/proofread.py`
- Run it on 5 pages
- Output: list of corrections with coordinates

**Gate:** Claire reviews corrections — are they real errors? Are coordinates correct?

---

### Step 3.2: Annotation Writer
**Task:** Build a script that takes corrections + coordinates and writes them onto the PDF:
- Strikeout + caret for replacements
- Highlight + comment for queries
- Sticky notes where highlighting isn't possible

**Deliverable:**
- Script at `/pdf-markup-proofreader/src/annotator.py`
- Run it on 5 pages with known corrections
- Output: annotated PDF at `/output/annotated_sample.pdf`

**Gate:** Claire opens the PDF and confirms annotations appear at correct locations with correct formatting.

---

## PHASE 4: VISUAL CHECKS (Day 3-4)

### Step 4.1: Orphan/Widow Detection
**Task:** Build a function that detects:
- Orphans (single line at bottom of page)
- Widows (single line at top of page)

**Deliverable:**
- Function in `/pdf-markup-proofreader/src/visual_checks.py`
- Run on full manuscript
- Output: list of pages with potential orphans/widows

**Gate:** Claire spot-checks 5 flagged pages — are they real orphans/widows?

---

### Step 4.2: Folio/Running Head Validation
**Task:** Build a function that checks:
- Folio sequence (no gaps, no duplicates)
- Running head consistency

**Deliverable:**
- Function in `/pdf-markup-proofreader/src/folio_check.py`
- Run on full manuscript
- Output: list of anomalies as queries

**Gate:** Claire reviews anomaly list — are they valid concerns?

---

## PHASE 5: FULL PIPELINE (Day 4-5)

### Step 5.1: End-to-End Run
**Task:** Run the complete pipeline on the full manuscript:
1. Slice PDF
2. Generate book map
3. Extract text
4. Proofread
5. Run visual checks
6. Generate annotated PDF

**Deliverable:**
- Single command that runs everything
- Output: fully annotated PDF at `/output/Between_Yesterday_and_Tomorrow_PROOFED.pdf`
- Summary report at `/output/summary.md`

**Gate:** Claire reviews the full output. Meru reviews for production quality.

---

### Step 5.2: Quality Metrics
**Task:** Calculate and report:
- Total corrections made
- Total queries raised
- Corrections per category (spelling, punctuation, etc.)
- Visual issues flagged

**Deliverable:**
- Metrics in `/output/metrics.json`
- Human-readable summary in `/output/summary.md`

**Gate:** Meru reviews metrics and summary. Decides if ready for next manuscript.

---

## PHASE 6: VALIDATION (Day 5-6)

### Step 6.1: Multi-Run Test
**Task:** Run the pipeline 3 times on the same manuscript.
- Results should be identical (deterministic)
- If not, identify and fix variance sources

**Deliverable:**
- 3 output PDFs
- Diff report showing any variance

**Gate:** Claire confirms outputs are identical or variance is explained.

---

### Step 6.2: Second Manuscript Test
**Task:** Run the pipeline on a different manuscript (when provided).
- Confirm it generalises
- Note any failures

**Deliverable:**
- Annotated PDF for second manuscript
- Notes on what broke (if anything)

**Gate:** Meru reviews and approves for production use.

---

## CHECKPOINT PROTOCOL

After completing each step:

1. **Message Claire:** "Step X.X complete. [Deliverable location]. Ready for gate check."
2. **Wait for gate approval** before proceeding.
3. **If blocked:** Message immediately with the problem.

No skipping. No "I'll come back to it." Each gate must pass.

---

## TIMELINE

| Phase | Steps | Target |
|-------|-------|--------|
| Phase 1 | 1.1, 1.2 | Day 1 |
| Phase 2 | 2.1, 2.2 | Day 1-2 |
| Phase 3 | 3.1, 3.2 | Day 2-3 |
| Phase 4 | 4.1, 4.2 | Day 3-4 |
| Phase 5 | 5.1, 5.2 | Day 4-5 |
| Phase 6 | 6.1, 6.2 | Day 5-6 |

**Working prototype by Day 3. Production-ready by Day 6.**

---

*Claire is your gate checker. Meru is the final reviewer. Go.*
