# Mary Task List — 1 February 2026

Everything discussed this morning. Work through in order.

---

## Task 1: PDF Markup Simplification

### What's Wrong
The current PDF output uses carets, strikethroughs, highlights, and margin notes. It's visually confusing. The margin notes show "Before: / After:" but don't explain WHY.

### What to Change

**Remove:**
- Carets (insertion marks)
- Strikethrough annotations
- "Before:" text in margin notes (it's redundant — the original is on the page)
- "UNANCHORED:" label (confusing to users)

**Keep:**
- Yellow highlights on the text being corrected
- Pink margin notes

**New margin note format:**
```
→ pony-tailed
(Compound adjective before noun requires hyphen)
```

Not:
```
CORRECTION [bar description]
Before: ponytailed guys at the bar,
After: pony-tailed guys at the bar,
```

### Reasoning Sentences (Examples)

Each correction needs a brief explanatory sentence:

| Correction | Reasoning |
|------------|-----------|
| ponytailed → pony-tailed | Compound adjective before noun requires hyphen |
| daquiris → daiquiris | Spelling |
| which → that | Restrictive clause — 'which' should be 'that' |
| color → colour | British spelling consistency |
| seven pounds fifty → £7.50 | Number/currency formatting |
| hangovers which sit → hangovers that sit | Restrictive clause — no comma, use 'that' |

### Files to Modify

Look in `src/` for the annotation/PDF writing code. Likely:
- `src/annotate.py` or `src/pdf_annotator.py`
- Wherever `StrikeOut`, `Caret` annotation types are created

### Additional Fix: Filter Out Extraction Artifacts

**Bug found:** Mary is marking line-break repairs as corrections. Example:
- Before: `"...extinguishes when\nI open it."`
- After: `"...extinguishes when I open it."`

This is extraction cleanup, not a real error. **Don't mark these on the proof.**

**Filter rule:** Before writing any correction to the PDF, check:
```python
def is_real_correction(before: str, after: str) -> bool:
    """Return False if the only difference is whitespace/line breaks."""
    # Normalize both strings
    norm_before = ' '.join(before.split())
    norm_after = ' '.join(after.split())
    # If they're the same after normalization, it's just a line-break fix
    return norm_before != norm_after
```

Skip any correction where `is_real_correction()` returns `False`.

### Success Criteria
- [ ] PDF uses only Highlight + Text (margin note) annotations
- [ ] No carets, no strikethroughs
- [ ] Each margin note shows: `→ [correction]` + `(reasoning sentence)`
- [ ] No "Before:" text
- [ ] No "UNANCHORED:" label visible to users
- [ ] No line-break-only "corrections" appear on proof

---

## Task 2: Fix Unanchored Corrections (Root Cause)

### What's Wrong
Some corrections can't be placed precisely on the PDF because the text extraction doesn't preserve exact coordinates. These show up as floating "UNANCHORED" notes.

### Root Cause
Text extraction doesn't preserve word-level bounding boxes. When Mary finds an error, she can't reliably map it back to (x, y, page) coordinates.

### What to Fix

**1. Extraction phase:**
- Preserve word-level or line-level bounding boxes during extraction
- Store: `{ "text": "ponytailed", "page": 10, "bbox": [x0, y0, x1, y1] }`

**2. Proofreading phase:**
- Track which exact source span each correction refers to
- Use character offsets or word indices that map back to extraction data

**3. Annotation phase:**
- Look up bounding box for the correction's source span
- Place highlight precisely using those coordinates

### Files to Modify
- Extraction: wherever PDF text is extracted (likely using `fitz`/PyMuPDF)
- Annotation: wherever highlights are placed on the PDF

### Success Criteria
- [ ] Zero "unanchored" corrections in output
- [ ] Every highlight sits precisely on the corrected text
- [ ] Test on full book — no floating margin notes

---

## Task 3: Handover — LLM Mode

### What's Wrong
The current handover generator is template-based. Output is repetitive:
- All chapter summaries say the same thing
- "You" detected as a character name (it's a pronoun)
- Watch-for items duplicated

### What to Build

Add LLM mode to `src/handover/generator.py`:

```python
def generate_handover(output_dir: Path, llm_mode: bool = True, model: str = "gpt-5.2") -> dict:
    """
    If llm_mode=True, use LLM to generate rich narrative.
    If llm_mode=False, use template fallback.
    """
```

### LLM Prompt (The Voice)

```
You are a warm, experienced editor handing off a manuscript to a colleague who is about to proofread it.

VOICE:
- First person always: "I noticed...", "Watch for...", "You'll see..."
- Collegial, generous, unhurried
- Noticing, not judging
- Preparing, not testing

NEVER SAY:
- "The system detected..."
- "Analysis shows..."
- "The algorithm identified..."
- Any technical or robotic language

YOU WILL RECEIVE:
- Book title and metadata
- Chapter list with page ranges
- Character names and frequencies (filter out pronouns like "I", "You", "She")
- Style fingerprint (British/American spelling, dash style)
- Sample corrections and queries found
- Inconsistencies caught

GENERATE:
1. Opening: "Before you begin, let me walk you through what I found."
2. Overview: Title, genre feel, POV, tense — one flowing sentence
3. Characters: Top 3-5 actual character names (not pronouns), with brief context
4. Language: Spelling variety, any slips caught
5. Per-chapter summary: One unique sentence each — story beat, not mechanics
6. Watch for: 3-5 specific things (deduplicated)
7. Closing: "You're ready."

OUTPUT FORMAT:
Return valid JSON matching the handover_script schema.
```

### Filter Pronouns
Before sending to LLM, filter character list:
```python
PRONOUNS = {"I", "You", "She", "He", "They", "We", "It", "Me", "Her", "Him", "Them", "Us"}
characters = [c for c in characters if c["name"] not in PRONOUNS]
```

### Success Criteria
- [ ] LLM mode generates unique per-chapter summaries
- [ ] No pronouns in character list
- [ ] Watch-for items deduplicated
- [ ] Voice is warm, first-person, editorial
- [ ] Falls back to template mode if LLM fails

---

## Task 4: Handover — Dashboard UI Player

### What to Build

Add a "Handover" tab to the dashboard (`ui/index.html`) that plays the cinematic presentation.

### UI Requirements

**Layout:**
- New tab: "Handover" alongside "Findings"
- Full-width text display area
- Play / Pause / Speed controls at bottom

**Visual Design:**
- Same warm paper background (`--paper: #f7f3ea`)
- Text appears with gentle fade-in
- Red (`#c41e3a`) used sparingly for:
  - Character names on first mention
  - Inconsistencies caught
  - "Watch for" items
- Pauses between sections (use `pause_after_ms` from JSON)

**Behavior:**
1. Load `handover_script.json`
2. Play sections in sequence
3. Animate text (fade in, or typewriter effect)
4. Pause between sections per timing cues
5. Show red highlights inline where specified
6. End on closing message

### Controls
- ▶️ Play / ⏸️ Pause toggle
- Speed: 0.5x / 1x / 1.5x / 2x
- Progress bar (optional)

### Integration
- Add tab switching to existing dashboard
- Handover player loads from `/handover_script.json` endpoint (or embedded JSON)
- Works on completed runs (not live — handover is pre-generated)

### Success Criteria
- [ ] "Handover" tab visible on dashboard
- [ ] Clicking tab plays the cinematic presentation
- [ ] Text flows with proper pauses
- [ ] Red appears only where specified
- [ ] Play/Pause/Speed controls work
- [ ] Works on the full_test_20260131_1638 output

---

## Priority Order

1. **Task 1** — PDF Markup Simplification (core product)
2. **Task 2** — Fix Unanchored Corrections (core product)
3. **Task 3** — Handover LLM Mode (user-facing feature)
4. **Task 4** — Handover Dashboard UI (user-facing feature)

Tasks 1 & 2 affect the proof PDF (the deliverable).
Tasks 3 & 4 make the handover user-ready.

---

## Testing

After each task, test on:
```
output/full_test_20260131_1638/
```

This is the complete "Between Yesterday and Tomorrow" run from last night.

---

*Created: 1 Feb 2026, 06:30 IST*
