# Indexing Agent

Professional back-of-book index generator using concept-based analysis.

## Philosophy

This indexer implements a fundamental shift from **keyword extraction** to **concept analysis**:

- **OLD approach**: "What named entities appear on this page?"
- **NEW approach**: "What is this page ABOUT? What substantive discussions would a reader find here?"

An index operates on the level of the signified (concepts), not the signifier (words).

See `INDEXING_PHILOSOPHY.md` for detailed documentation of the indexing approach.

## Features

- **Concept-based indexing** (V3): Analyzes what pages are ABOUT, not just what words appear
- **Metatopic detection**: Identifies the book's central subjects for sparse indexing
- **Substantive discussion filtering**: Only indexes topics that are explained, not just mentioned
- **Hierarchical entries**: Auto-generates subentries when locators exceed threshold
- **Cross-references**: "See" and "See also" references
- **Page ranges**: Consecutive pages merged (10, 11, 12 → 10-12)
- **Name inversion**: "Charles Darwin" → "Darwin, Charles"

## Setup

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Set API key for concept-based mode
export GEMINI_API_KEY=your_key_here
```

Get a free Gemini API key at: https://aistudio.google.com/apikey

## Command Line Usage

```bash
# V3 Concept Mode (recommended)
python3 -m src.main book.pdf --out output/ --mode concept

# V2 Entity Extraction Mode
python3 -m src.main book.pdf --out output/ --mode professional

# V1 Simple Mode (no API required)
python3 -m src.main book.pdf --out output/ --mode simple

# With configuration preset
python3 -m src.main book.pdf --out output/ --config academic
```

### Modes

| Mode | Description | API Required |
|------|-------------|--------------|
| `concept` (V3) | Analyzes what pages are ABOUT. Highest quality, most selective. | Yes |
| `professional` (V2) | Entity extraction with significance scoring. | Yes |
| `simple` (V1) | Basic keyword pattern matching. | No |

### Configuration Presets

- `nonfiction` (default): Standard configuration
- `academic`: More comprehensive, lower thresholds
- `fiction`: Focus on characters and places, less cross-referencing

## Output Files

- `index.md` — Final index in Markdown
- `index.docx` — Final index in Word format (if python-docx installed)
- `analysis_summary.md` — Statistics and top entries
- `book_profile.md` — Detected metatopics and themes (concept mode)
- `pages.jsonl` — Extracted text per page with locators

## Web UI

```bash
source venv/bin/activate
python3 app.py
```

Then open http://localhost:5001 in your browser.

## Example Output

```markdown
## D

- **Darwin, Charles**, 45, 89, 156
    - on divergence of character, 89
    - on geological record, 102
    - on instinct, 156
    - *See also* Natural selection

- **Divergence of character**, 89–102
    - and extinction, 95
    - defined, 89
    - geological evidence for, 100–102
```

## Architecture

```
Phase 0: Book Analysis      → Identify metatopics
Phase 1: Aboutness Analysis → What is each page ABOUT?
Phase 2: Topic Identification → What merits indexing?
Phase 3: Entry Formulation  → Create reader-centered entries
Phase 4: Structure Building → Hierarchy and cross-references
Phase 5: Output Rendering   → Markdown, DOCX
```

## Key Quality Metrics

A good index for a 500-page book typically has:
- 200-500 main entries (not 3,000+)
- 2-6 indexable topics per page
- 30-50% of extractions filtered as passing mentions
- Subentries for entries with 5+ locators
