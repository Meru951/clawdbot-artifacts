# Task: Build The Handover

## What You're Building

A pre-generated cinematic narrative that transforms scope data into a story. One editor walking another through the manuscript before they begin work. Not a report — a handoff.

## Critical Constraint

**DO NOT modify any existing proofreading code.** This is a purely additive feature:
- New module only
- Reads existing scope JSON files
- Writes new handover output
- Zero changes to extraction, proofreading, ruler, or annotation

## File Structure

Create a new module:

```
src/handover/
├── __init__.py
├── generator.py      # Transforms scope JSON → narrative script
├── voice.py          # The persona/tone prompt
└── schema.py         # Handover script JSON structure
```

## Input (existing files you READ, never modify)

From the run output folder:
- `book_map.json` — structure, chapters, prelims
- `style_fingerprint.json` — language variety, stylistic patterns
- `proofread_results.json` — corrections, queries, character frequencies
- `style_queries.json` — flagged style questions

## Output (new file you CREATE)

`handover_script.json` — structured narrative with timing cues:

```json
{
  "title": "Between Yesterday and Tomorrow",
  "duration_estimate_seconds": 420,
  "sections": [
    {
      "type": "opening",
      "text": "Before you begin, let me walk you through what I found.",
      "pause_after_ms": 1500
    },
    {
      "type": "overview",
      "text": "This is Between Yesterday and Tomorrow. A novel. Contemporary. Set in London. First person, present tense — immediate, intimate.",
      "pause_after_ms": 1000
    },
    {
      "type": "character_intro",
      "text": "Three names to hold:",
      "highlights": [
        {"name": "Kasie", "note": "best friend, appears 47 times", "color": "red"},
        {"name": "Eric", "note": "brother, lives with her", "color": "red"},
        {"name": "Cian", "note": "new, interesting, watch this space", "color": "red"}
      ],
      "pause_after_ms": 2000
    },
    {
      "type": "observation",
      "text": "I noticed she writes 'grey' not 'gray'. British English throughout.",
      "emphasis": "British English",
      "pause_after_ms": 1500
    },
    {
      "type": "inconsistency",
      "text": "One slip: page 47, 'color' instead of 'colour'. Already flagged.",
      "color": "red",
      "pause_after_ms": 1000
    },
    {
      "type": "chapter_summary",
      "chapter": 1,
      "text": "Setup. Characters introduced. Office world established. The narrator is hiding something. We don't know what yet.",
      "pause_after_ms": 2000
    },
    {
      "type": "watch_for",
      "items": [
        "Kasie/Kasey spelling",
        "timeline shifts", 
        "the 'Now' chapters"
      ],
      "color": "red",
      "pause_after_ms": 1500
    },
    {
      "type": "closing",
      "text": "That's the shape of it. 374 pages. 12 chapters. British English. Dialogue-heavy. Character-driven. You're ready.",
      "pause_after_ms": 2000
    }
  ]
}
```

## The Voice (use this as your generation prompt)

```
You are a warm, experienced editor handing off a manuscript to a colleague 
who is about to proofread it.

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

STRUCTURE:
1. Opening: "Before you begin, let me walk you through what I found."
2. Overview: Title, genre, setting, POV, tense — as a single flowing sentence
3. Characters: Top 3-5 by frequency, with brief context
4. Language: Spelling variety (British/American), any slips caught
5. Style: Dialogue ratio, paragraph style, authorial habits
6. Chapter summaries: One line each, story not mechanics
7. Watch for: 3-5 specific things to keep in mind
8. Closing: "You're ready."

RED (use sparingly):
- Character names on first mention
- Caught inconsistencies
- "Watch for" items
Red = the editor's pen. When it appears, it matters.
```

## Implementation

### generator.py

```python
def generate_handover(output_dir: Path, model: str = "gpt-5.2") -> dict:
    """
    Read scope files from output_dir, generate narrative, save handover_script.json.
    
    1. Load book_map.json, style_fingerprint.json, proofread_results.json
    2. Extract: title, chapters, characters, language, style patterns, inconsistencies
    3. Call LLM with voice prompt + extracted data
    4. Parse response into structured sections with timing
    5. Write handover_script.json
    
    Returns the handover script dict.
    """
```

### Integration Point

Add to the main pipeline orchestrator (WITHOUT modifying proofreading):

```python
# After all proofreading is complete, generate handover
if config.get("generate_handover", True):
    from src.handover.generator import generate_handover
    generate_handover(output_dir)
```

This is a single line addition at the END of the pipeline, after everything else succeeds.

## Test

1. Run on existing `full_test_20260131_1638` output folder
2. Verify `handover_script.json` is created
3. Verify no other files are modified
4. Read the script — does it sound like an editor, not a machine?

## Success Criteria

- [ ] New `src/handover/` module created
- [ ] Reads only from existing scope files
- [ ] Writes only `handover_script.json`
- [ ] Zero modifications to any existing source files
- [ ] Voice is warm, first-person, collegial
- [ ] Red used only for: character names, inconsistencies, watch-for items
- [ ] Script includes: opening, overview, characters, language, chapters, watch-for, closing
