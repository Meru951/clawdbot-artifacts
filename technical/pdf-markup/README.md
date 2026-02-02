# PDF Markup Proofreader

AI-powered tool that takes typeset PDF page proofs and produces an annotated PDF with proofreading marks — exactly like a human proofreader would deliver.

**Input:** PDF (page proofs from InDesign, etc.)  
**Output:** Same PDF with corrections highlighted + queries as sticky notes

## How It Works

The system runs through 8 stages:

```
┌─────────────────────────────────────────────────────────┐
│                      INPUT                              │
│                   📄 PDF File                           │
└─────────────────────┬───────────────────────────────────┘
                      ▼
┌─────────────────────────────────────────────────────────┐
│  1. SLICING                                             │
│     Detect book structure:                              │
│     • Prelims (title, copyright, TOC)                   │
│     • Main text (chapters)                              │
│     • Back matter (index, notes)                        │
└─────────────────────┬───────────────────────────────────┘
                      ▼
┌─────────────────────────────────────────────────────────┐
│  2. BOOK MAP + FURNITURE MASKING                        │
│     • Detect running heads, folios, printer marks       │
│     • Create masks to ignore non-text elements          │
└─────────────────────┬───────────────────────────────────┘
                      ▼
┌─────────────────────────────────────────────────────────┐
│  3. STYLE FINGERPRINT                                   │
│     • Detect dialect (US/UK English)                    │
│     • Quote style (" vs ')                              │
│     • Dash style (em vs en)                             │
└─────────────────────┬───────────────────────────────────┘
                      ▼
┌─────────────────────────────────────────────────────────┐
│  4. TEXT EXTRACTION                                     │
│     • Extract clean text per page                       │
│     • Build word→coordinate map for annotation          │
└─────────────────────┬───────────────────────────────────┘
                      ▼
┌─────────────────────────────────────────────────────────┐
│  5. PROOFREADING (Multi-Model AI)                       │
│     Pass 1: Gemini Flash → spelling/grammar             │
│     Pass 2: Claude Sonnet → consistency                 │
│     Pass 3: GPT-5.2 → final review                      │
│     QC: Claude Opus → validate (reject false positives) │
└─────────────────────┬───────────────────────────────────┘
                      ▼
┌─────────────────────────────────────────────────────────┐
│  6. RULER PASS                                          │
│     • Add micro queries (spacing, punctuation)          │
│     • Downgrade uncertain fixes → queries               │
│     • Deduplicate recurring patterns                    │
└─────────────────────┬───────────────────────────────────┘
                      ▼
┌─────────────────────────────────────────────────────────┐
│  7. VISUAL CHECKS                                       │
│     • Orphans/widows detection                          │
│     • Folio sequence (pagination)                       │
│     • Running head consistency                          │
└─────────────────────┬───────────────────────────────────┘
                      ▼
┌─────────────────────────────────────────────────────────┐
│  8. PDF ANNOTATION                                      │
│     • Highlight corrections on PDF                      │
│     • Add sticky notes for queries                      │
└─────────────────────┬───────────────────────────────────┘
                      ▼
┌─────────────────────────────────────────────────────────┐
│                     OUTPUTS                             │
│  📄 [book]_PROOFED.pdf — Annotated PDF                  │
│  📋 editorial_report.md — Summary for editor            │
│  📊 eval_scorecard.md — Quality metrics                 │
└─────────────────────────────────────────────────────────┘
```

## Pipeline Stages Explained

### 1. Slicing
Automatically detects book structure by analyzing page content:
- **Prelims:** Title page, copyright, dedication, TOC
- **Main text:** Chapters (detected via chapter openers)
- **Back matter:** Index, endnotes, bibliography

### 2. Book Map + Furniture Masking
Identifies and masks "furniture" — elements that shouldn't be proofread:
- Running heads (book/chapter titles at top of page)
- Folios (page numbers)
- Printer marks and registration marks

### 3. Style Fingerprint
Analyzes the manuscript to detect its dominant style:
- **Dialect:** American (-ize, -or) vs British (-ise, -our)
- **Quotes:** Double-primary vs single-primary
- **Dashes:** Em-dash vs en-dash conventions
- **Serial comma:** Oxford comma or not

This prevents false positives from style differences.

### 4. Text Extraction
Extracts clean, proofreadable text with coordinate mapping:
- Reconstructs paragraphs from PDF tokens
- Repairs soft hyphens and layout artifacts
- Maps each word to its PDF coordinates (for annotation)

### 5. Proofreading (Multi-Model AI)
The hybrid approach uses multiple AI models for cost-efficiency:

| Pass | Model | Purpose | Cost/50K tokens |
|------|-------|---------|-----------------|
| 1 | Gemini Flash | Spelling/grammar | $1 |
| 2 | Claude Sonnet | Consistency | $14 |
| 3 | GPT-5.2 | Final review | $28 |
| QC | Claude Opus | Validation | $71 |

**Result:** ~9/10 quality at ~$22/book (69% cheaper than all-Opus)

### 6. Ruler Pass
Post-processing to refine findings:
- Adds micro-level checks (double spaces, punctuation)
- Downgrades uncertain corrections to queries
- Deduplicates recurring pattern issues
- Separates "no-brainers" from "needs judgment"

### 7. Visual Checks
Catches typographic/layout issues:
- **Orphans:** Single line at top of page
- **Widows:** Single line at bottom of page
- **Pagination:** Gaps, duplicates, out-of-order folios
- **Running heads:** Inconsistencies or missing heads

### 8. PDF Annotation
Writes findings back to the PDF:
- **Highlights:** Corrections (with replacement text)
- **Sticky notes:** Queries for editor judgment
- Uses original PDF coordinates for precise placement

## Outputs

| File | Description |
|------|-------------|
| `[book]_PROOFED.pdf` | Annotated PDF with highlights and sticky notes |
| `editorial_report.md` | Human-readable summary by page |
| `proofread_results.json` | Structured data of all findings |
| `style_fingerprint.json` | Detected style preferences |
| `eval_scorecard.md` | Quality metrics (if ground truth provided) |

## Quick Demo (GitHub Codespaces)

This repo includes a `.devcontainer` so Codespaces will install dependencies automatically.

### 1) Create a Codespace
GitHub → repo → **Code** → **Codespaces** → **Create codespace on main**

### 2) Make a demo PDF
```bash
python3 scripts/make_demo_pdf.py
```

### 3) Run the pipeline (demo mode)
```bash
python3 src/run_pipeline.py --pdf demo/demo.pdf --outdir output --demo
```

The `--demo` flag runs without API keys (uses heuristics instead of AI).

### 4) View outputs
```bash
ls output/
# Open the *_PROOFED.pdf to see annotations
```

### Optional: Start the UI
```bash
python3 src/ui_server.py --log output/run_state.jsonl --port 8765
```

## Local Setup

```bash
git clone https://github.com/Meru951/pdf-markup-proofreader.git
cd pdf-markup-proofreader
pip install -r requirements.txt

# For real proofreading (not demo), set API keys:
export OPENAI_API_KEY=...
export ANTHROPIC_API_KEY=...
export GOOGLE_API_KEY=...
```

## Project Structure

```
├── src/                    # Main pipeline code
│   ├── run_pipeline.py     # Entry point
│   ├── book_map.py         # Slicing & structure detection
│   ├── extractor.py        # Text extraction
│   ├── folio_check.py      # Pagination validation
│   └── ...
├── skills/                 # Proofreading rules
├── prompts/                # AI prompt templates
├── evals/                  # Test manuscripts
├── docs/                   # Architecture documentation
└── vendor/                 # Vendored proofreader engine
```

## Current Status

- **Quality:** ~7.5/10 (targeting 9/10)
- **Full book test:** 374 pages, 1,561 corrections, 5.6 hours
- **Cost:** ~$22/book with hybrid pipeline

### Known Gaps
- Drop cap false positives on chapter openings
- Some hyphenation edge cases
- Occasional false positives on intentional style choices

## License

Proprietary — Editrix.ai
