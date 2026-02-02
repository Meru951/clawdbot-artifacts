# Product Issues Analysis: Editrix Proofreader
**Date:** 26 January 2026  
**From:** CTO  
**To:** CEO  
**Status:** ACTIONABLE

---

## Executive Summary

Three critical product issues identified. Here's the bottom line:

| Issue | Severity | Fix Complexity | Timeline | Priority |
|-------|----------|----------------|----------|----------|
| Formatting Loss | 🔴 Critical | Medium | 2-3 weeks | P0 |
| Content Cutting | 🔴 Critical | Low-Medium | 1 week | P0 |
| Front-End UX | 🟡 High | High | 4-6 weeks | P1 |

**Recommendation:** Fix Issues 1 & 2 first (they're trust-killers). Issue 3 is the differentiator — "a window to the soul of the editor." That soul takes craft time. Don't rush it.

**CEO Direction on Issue 3:** The UI must feel "absolutely and utterly human." Show deliberation, not results. Show the editor *thinking*. Make it feel like watching a master at work. An editor watching should think: *"Yes, that's exactly how I would think about it."*

---

# ISSUE 1: Formatting Loss

## What's Happening (Plain English)

When a user uploads a Word document with bold, italics, headers, and other formatting, it comes out the other end as plain text. All that careful formatting the author spent hours on? Gone.

Think of it like this: You hand someone a beautifully formatted book manuscript, they photocopy it in black and white, run it through a fax machine, and hand you back the fax. The words are there, but the presentation is destroyed.

## Technical Explanation

The current pipeline does this:

```
DOCX → Extract text → Send to LLM → Get text back → Create new DOCX
          ↑                                              ↑
     Formatting                                    Formatting
       LOST                                        NOT RESTORED
```

**Why it happens:**

1. **Text extraction strips formatting.** When we read the DOCX, we're extracting plain text strings. Bold, italic, underline, font changes, paragraph styles—none of this is captured in the text we send to the LLM.

2. **LLMs work with tokens, not formatting.** Claude sees `the quick brown fox`, not `the **quick** *brown* fox`. The model has no awareness that "quick" was bold.

3. **Reconstruction doesn't know what was formatted.** When we create the output DOCX, we have no record of what formatting existed. We just dump plain text back.

4. **The orchestrator.md references python-docx** for parsing, but the pipeline doesn't preserve formatting through the edit stages.

**The architectural gap:**

```
Current: text_in → LLM → text_out
Need:    (text + format_map) → LLM(text only) → merge(text_out, format_map)
```

## Proposed Solution

**Approach: Format-Aware Chunking with Reconstruction**

### Phase 1: Format Preservation (Week 1-2)

```python
# Ingest: Extract text WITH format markers
def extract_with_formatting(docx_path):
    """
    Returns structured representation:
    {
        "text": "The quick brown fox",
        "runs": [
            {"start": 0, "end": 3, "text": "The", "bold": False, "italic": False},
            {"start": 4, "end": 9, "text": "quick", "bold": True, "italic": False},
            {"start": 10, "end": 15, "text": "brown", "bold": False, "italic": True},
            {"start": 16, "end": 19, "text": "fox", "bold": False, "italic": False}
        ],
        "paragraphs": [...],  # Para boundaries, styles
        "headers": [...],     # H1, H2, etc.
    }
    """
```

### Phase 2: Diff-Based Reconstruction (Week 2-3)

When the LLM returns edited text:

1. **Compute character-level diff** between original and edited
2. **Map formatting from original to new positions**
3. **Apply formatting to output DOCX**

```python
def reconstruct_formatting(original_formatted, edited_text):
    # 1. Align original and edited text
    alignment = compute_alignment(original_formatted["text"], edited_text)
    
    # 2. Transfer formatting based on alignment
    new_runs = []
    for orig_run in original_formatted["runs"]:
        # Find where this text ended up in the edited version
        new_positions = map_positions(orig_run, alignment)
        new_runs.append({
            **orig_run,
            "start": new_positions.start,
            "end": new_positions.end
        })
    
    # 3. Build formatted DOCX
    return create_docx_from_runs(edited_text, new_runs)
```

### Edge Cases to Handle

| Case | Solution |
|------|----------|
| Text deleted | Drop the formatting for that text |
| Text inserted | New text gets surrounding formatting (or paragraph default) |
| Text moved | Formatting follows the text |
| Text split | Format runs are duplicated for each part |

### Alternative Approach: Track Changes in Native Format

A more robust but complex solution:

1. **Don't extract to plain text**—work with DOCX natively throughout
2. **LLM suggests edits as patches**: "At position X, change 'recieve' to 'receive'"
3. **Apply patches directly to DOCX** preserving all existing formatting

This is cleaner but requires significant refactoring of how we interface with the LLM.

## Effort Estimate

| Phase | Effort | Deliverable |
|-------|--------|-------------|
| Format extraction | 3-4 days | Ingest module captures formatting |
| Diff alignment | 2-3 days | Reliable text-to-text mapping |
| Reconstruction | 3-4 days | Output DOCX has correct formatting |
| Edge case handling | 2-3 days | Tests pass for complex documents |
| **Total** | **10-14 days** | Full formatting preservation |

## Priority Recommendation

**P0 - Must fix before commercial launch**

Rationale: Publishers and authors will not accept a tool that destroys their carefully formatted manuscripts. This is table stakes for professional proofreading software. Every competitor (Track Changes in Word, Google Docs suggestions) preserves formatting.

---

# ISSUE 2: Content Cutting

## What's Happening (Plain English)

On big manuscripts (80,000+ words), parts of the book randomly disappear. Chapter 5 might come back with half its content missing. The infamous "chunk 05" incident inflated word count by 26% while actually losing real content—the system was outputting garbage instead of the manuscript.

This is like sending your kid's birthday photos to be printed, and getting back a mix of some photos plus random stock images, with some of your originals missing entirely.

## Technical Explanation

The pipeline chunks large documents to fit within LLM context windows. Each chunk is processed separately. The failure modes:

### Failure Mode 1: Malformed Model Output

**What happened with chunk 05:**

```
Input: 5,000 words of manuscript
↓
LLM returns garbage: "DELEGATE TO: proofreader worker... [AWAITING OUTPUT]..."
↓
Parser can't find "### EDITED MANUSCRIPT" section
↓
Fallback logic: "Can't parse? Just use the whole response as the edit"
↓
25,720 words of garbage saved as chunk 05
↓
QC agent notices "worker output missing" but processing continues anyway
↓
Garbage merged into final output
```

**Root causes identified in `reliability-improvements.md`:**

| Cause | Impact |
|-------|--------|
| Silent failures | QC detected problem but didn't halt |
| No validation | 25% word increase triggered no alarm |
| Fragile parsing | Regex fails when model deviates from format |
| No retry | One bad response ruins chunk permanently |
| Permissive fallback | Garbage accepted instead of original preserved |

### Failure Mode 2: Context Window Truncation

When a chunk is too long for the model's output window, the response gets cut off mid-sentence. We have no "continue generating" logic.

### Failure Mode 3: Lost Chunks

Rate limits, timeouts, or transient API errors can cause a chunk to fail processing entirely. If error handling isn't robust, that chunk just... disappears.

### Current State

A band-aid fix was applied (commit `1d5e79b`): detect orchestration markers like `DELEGATE TO:` and reject those responses. But this catches only this specific failure—the systemic issues remain.

## Proposed Solution

**Three-layer defense against content loss:**

### Layer 1: Word Count Sanity Check (Immediate)

```python
def validate_chunk_output(original: str, edited: str, threshold: float = 0.15) -> bool:
    """Reject if word count deviates more than 15%."""
    orig_words = len(original.split())
    edit_words = len(edited.split())
    
    if orig_words == 0:
        return edit_words == 0
    
    deviation = abs(edit_words - orig_words) / orig_words
    
    if deviation > threshold:
        logger.error(f"Word count deviation {deviation:.1%} exceeds threshold")
        logger.error(f"Original: {orig_words}, Edited: {edit_words}")
        return False
    
    return True

# Usage: If validation fails, preserve original chunk content
if not validate_chunk_output(chunk_original, chunk_edited):
    chunk_edited = chunk_original  # Preserve original
    flags.append(f"Chunk {idx} processing failed - original preserved")
```

### Layer 2: Retry with Exponential Backoff

```python
async def process_chunk_with_retry(chunk: Chunk, max_retries: int = 3) -> ChunkResult:
    """Retry on malformed output."""
    for attempt in range(max_retries):
        result = await process_chunk(chunk)
        
        if validate_chunk_output(chunk.content, result.edited_text):
            return result
        
        if attempt < max_retries - 1:
            delay = 2.0 * (2 ** attempt)  # 2s, 4s, 8s
            logger.warning(f"Chunk {chunk.idx} attempt {attempt+1} failed, retry in {delay}s")
            await asyncio.sleep(delay)
    
    # All retries failed - preserve original
    logger.error(f"Chunk {chunk.idx} failed after {max_retries} attempts")
    return ChunkResult(
        edited_text=chunk.content,  # PRESERVE ORIGINAL
        change_log="[PROCESSING FAILED - ORIGINAL PRESERVED]",
        failed=True
    )
```

### Layer 3: Circuit Breaker on QC Critical Failure

```python
QC_CRITICAL_FAILURES = [
    "worker output is missing",
    "proofread manuscript is missing", 
    "no edited text",
    "output appears empty",
]

def check_qc_critical(qc_response: str) -> None:
    """Halt processing on critical QC failure."""
    response_lower = qc_response.lower()
    for failure in QC_CRITICAL_FAILURES:
        if failure in response_lower:
            raise ChunkProcessingError(f"QC critical failure: {failure}")
```

### Layer 4: Final Assembly Verification

Before delivering the final document:

```python
def verify_final_assembly(original_chunks: list, edited_chunks: list) -> bool:
    """Ensure no content was lost in assembly."""
    
    # 1. Count paragraphs
    orig_paras = sum(c.count('\n\n') for c in original_chunks)
    edit_paras = sum(c.count('\n\n') for c in edited_chunks)
    if abs(orig_paras - edit_paras) > orig_paras * 0.1:
        logger.error(f"Paragraph count mismatch: {orig_paras} → {edit_paras}")
        return False
    
    # 2. Check total word count
    orig_words = sum(len(c.split()) for c in original_chunks)
    edit_words = sum(len(c.split()) for c in edited_chunks)
    if abs(edit_words - orig_words) / orig_words > 0.15:
        logger.error(f"Total word count deviation too high")
        return False
    
    # 3. Verify chapter boundaries present
    # ... additional structural checks
    
    return True
```

## Effort Estimate

| Fix | Effort | Impact |
|-----|--------|--------|
| Word count sanity check | 0.5 days | Catches 80% of failures |
| Retry mechanism | 1 day | Recovers from transient failures |
| QC circuit breaker | 0.5 days | Stops bad output from saving |
| Final assembly verification | 1 day | Catches assembly-level issues |
| Testing & edge cases | 2 days | Confidence in production |
| **Total** | **5 days** | Near-100% content preservation |

## Priority Recommendation

**P0 - Fix immediately**

Rationale: This is the #1 trust-killer. A proofreading tool that randomly deletes parts of your manuscript is worse than useless—it's actively harmful. Users cannot review 100,000 words to find what might be missing. This must be bulletproof before any commercial use.

---

# ISSUE 3: Front-End UX (Editorial Thinking)

## CEO Vision: "A Window to the Soul of the Editor"

> "It should feel absolutely and utterly human, like a real editor's thought process. A window to the soul of the editor."

This is the product differentiator. Not faster processing. Not cheaper. **The editorial mind at work, visible.**

Editors watching this should think: *"Yes, that's exactly how I would think about it."*

---

## What's Happening (Plain English)

Our current UI tells users about the plumbing:
- "Processing chunk 3 of 12..."
- "Running QA pass..."
- "Validating output..."

But editors don't care about plumbing. They care about **editorial insight**:
- "Noticing you spell it 'grey' in chapter 1 but 'gray' in chapter 8..."
- "Checking if 'nau' is intentional Nigerian Pidgin dialect..."
- "Cross-referencing: Chidinma was 9 in 1987, so shouldn't be 14 in 1990..."

The CEO's insight is spot-on: showing the editorial thinking process would be **fascinating** to editors—it's like watching a skilled proofreader's brain at work. This is our differentiator.

## Technical Explanation

### Why We Don't Have This Now

The current architecture processes chunks and returns:
1. Edited text
2. A change log (before/after pairs)
3. QC score

The **reasoning** behind each decision isn't captured. The LLM is thinking about "is this dialect or typo?" but we don't see that thinking.

### What We Need

```
Current output:
{
    "edited_text": "...",
    "changes": [
        {"before": "grey", "after": "gray", "location": "p. 47"}
    ]
}

Needed output:
{
    "edited_text": "...",
    "changes": [
        {
            "before": "grey", 
            "after": "gray", 
            "location": "p. 47",
            "reasoning": "Document uses 'gray' (AmE) in 12 other instances. This is the only 'grey'. Standardizing for consistency.",
            "confidence": 0.95,
            "category": "spelling_consistency"
        }
    ],
    "observations": [
        {
            "type": "dialect_check",
            "text": "Encountered 'Wait for me nau!' - Checking if this is intentional Nigerian Pidgin...",
            "resolution": "Preserved. Consistent with character's established voice pattern.",
            "timestamp": "00:03:42"
        },
        {
            "type": "timeline_verification", 
            "text": "Cross-referencing ages: Chidinma was 9 in 1987...",
            "resolution": "FLAGGED: Would be 12-13 in 1990, but text says 14. Raised as query.",
            "timestamp": "00:04:15"
        }
    ]
}
```

## Proposed Solution

### Architecture Change: Structured Thought Output

**Option A: Extended Prompting + JSON Schema**

Modify the proofreading prompt to request reasoning in structured format:

```python
THOUGHT_SCHEMA = {
    "changes": [
        {
            "before": "string",
            "after": "string", 
            "location": "string",
            "reasoning": "string (why this change)",
            "confidence": "float 0-1",
            "category": "enum: spelling|grammar|consistency|formatting|punctuation"
        }
    ],
    "observations": [
        {
            "timestamp_offset": "float (seconds into processing)",
            "type": "enum: dialect_check|timeline_verify|style_decision|voice_analysis",
            "thought": "string (the editorial thinking)",
            "resolution": "string (what was decided)"
        }
    ]
}
```

Use Claude's structured output or JSON mode to enforce this schema.

**Option B: Streaming Thoughts**

Process chunks with streaming enabled. As the model generates, capture "thinking out loud" patterns:

```python
async def process_with_thought_capture(chunk: str):
    thoughts = []
    
    async for token in stream_response(chunk):
        # Pattern matching for editorial thoughts
        if "Noticing" in token or "Checking" in token:
            thoughts.append({
                "type": "observation",
                "text": capture_until_period(token),
                "timestamp": time.now()
            })
        
        # Continue accumulating response...
    
    return {"edited": final_text, "thoughts": thoughts}
```

**Option C: Two-Pass Processing**

1. **Pass 1 (Think):** Ask the model to analyze the text and describe what it notices
2. **Pass 2 (Edit):** Make the actual corrections with references to Pass 1

More expensive (2x API calls) but gives the richest thinking data.

### UI Design Philosophy: A Window to the Editorial Soul

**The Goal:** An editor watching this should think *"Yes, that's exactly how I would think about it."*

This isn't a progress bar with labels. This is watching a master craftsperson at work. The UI must convey:

1. **Deliberation** — the editor pausing, considering, weighing options
2. **Care** — genuine attention to the author's voice and intent
3. **Expertise** — pattern recognition, cross-referencing, deep knowledge
4. **Humility** — knowing when to flag rather than assume, respecting the author

---

### The Editorial Thinking Stream

**NOT this (mechanical):**
```
✓ Processing chunk 3/12
✓ Found 3 spelling errors
✓ Running consistency check
```

**THIS (human):**

```
┌─────────────────────────────────────────────────────────────────────┐
│                                                                      │
│  Chapter 3: The Homecoming                                          │
│  ─────────────────────────────────────────────────────────────────  │
│                                                                      │
│  "Wait for me nau!"                                                 │
│                                                                      │
│  Hmm. 'Nau' flagged as misspelling. But wait — let me check the    │
│  context. This is Adaeze speaking... and earlier she said "I no    │
│  fit run anymore." That's Nigerian Pidgin. This isn't a typo.      │
│  This is her voice.                                                 │
│                                                                      │
│  ✓ Preserved. Adaeze's dialect is consistent and intentional.      │
│                                                                      │
│  ─────────────────────────────────────────────────────────────────  │
│                                                                      │
│  "...her grey eyes sparkled in the lamplight..."                    │
│                                                                      │
│  Grey. But on page 12, it was 'gray'. And page 47, 'gray' again.   │
│  The manuscript is American English throughout — 'color', 'favor', │
│  'organize'. This single 'grey' looks like it slipped through.     │
│                                                                      │
│  → Correcting to 'gray' for consistency.                           │
│                                                                      │
│  ─────────────────────────────────────────────────────────────────  │
│                                                                      │
│  "Chidinma was fourteen years old when..."                          │
│                                                                      │
│  Hold on. Let me check my notes. In Chapter 1, she was nine in     │
│  1987. This is 1990 — so she should be twelve, maybe thirteen.     │
│  Fourteen doesn't add up.                                           │
│                                                                      │
│  I can't know which is right — maybe the year is wrong, maybe the  │
│  age is. But the author needs to see this.                         │
│                                                                      │
│  ⚠️ Flagged for author: "Chidinma's age appears inconsistent.      │
│     She was 9 in 1987; in 1990 she would be 12-13, not 14.        │
│     Please verify which detail should be adjusted."                 │
│                                                                      │
└─────────────────────────────────────────────────────────────────────┘
```

---

### The Language of Editorial Thinking

The model should output thoughts in natural editorial language:

| Mechanical ❌ | Human ✓ |
|--------------|---------|
| "Inconsistency detected" | "Hmm, this doesn't match what I saw earlier..." |
| "Checking dialect patterns" | "Let me make sure this isn't intentional voice..." |
| "Error: timeline mismatch" | "Hold on. The math doesn't add up here." |
| "Preserving original" | "No — this is the author's choice. Leaving it." |
| "Correction applied" | "Yes, this needs fixing." |
| "Flagged for review" | "I'm not certain. The author should decide." |
| "Processing complete" | "Done. A few things for you to look at." |

**Key phrases that convey deliberation:**
- "Let me check..."
- "Hmm."
- "Wait —"
- "Hold on."
- "Actually, no..."
- "On second thought..."
- "I noticed earlier that..."
- "This reminds me of..."
- "The pattern here suggests..."

**Key phrases that convey care:**
- "This feels intentional."
- "I want to be careful here..."
- "This is the author's voice."
- "I don't want to lose..."
- "The rhythm of this matters."

**Key phrases that convey expertise:**
- "In my experience, this usually means..."
- "Cross-referencing with page 47..."
- "Nigerian Pidgin often uses..."
- "Chicago style would say... but this manuscript follows..."

**Key phrases that convey humility:**
- "I can't be sure which is right."
- "The author knows their intent better than I do."
- "Flagging this rather than assuming."
- "I could be wrong, but..."

---

### Thought Categories with Human Voice

```python
EDITORIAL_THOUGHT_TEMPLATES = {
    "dialect_consideration": [
        "Hmm. '{text}' flagged as an error. But let me check the context...",
        "This character has used similar patterns before. Let me verify...",
        "Wait — is this dialect? Checking against the voice I've seen...",
    ],
    
    "consistency_check": [
        "'{word_a}' here, but I remember seeing '{word_b}' earlier...",
        "Let me cross-reference. On page {page}, it was spelled...",
        "Checking my notes. This name has appeared {count} times as...",
    ],
    
    "timeline_verification": [
        "Hold on. Let me do the math here...",
        "If {character} was {age_a} in {year_a}, then in {year_b}...",
        "Something doesn't add up. Let me trace this back...",
    ],
    
    "voice_preservation": [
        "This fragment feels intentional. It's doing work — creating pace.",
        "The repetition here isn't accidental. It's emphasis.",
        "I could 'fix' this, but it would flatten the author's style.",
    ],
    
    "deliberate_correction": [
        "Yes, this is a typo. No ambiguity.",
        "Clear error. Correcting.",
        "This one's straightforward — '{before}' should be '{after}'.",
    ],
    
    "flagging_uncertainty": [
        "I'm not certain which is correct. The author should decide.",
        "This could go either way. Flagging for review.",
        "I have a hunch, but I shouldn't assume. Querying the author.",
    ],
    
    "discovery_delight": [
        "Oh, interesting — the author is doing something deliberate here.",
        "I see what's happening. This isn't an error, it's a pattern.",
        "Actually, this is quite clever. Leaving it exactly as is.",
    ]
}
```

---

### Live UI Mockup: The Editorial Stream

```
┌──────────────────────────────────────────────────────────────────────┐
│                                                                       │
│   📖 THE SEED TAKES ROOT                                             │
│   Proofreading in progress...                                        │
│                                                                       │
│   ┌────────────────────────────────────────────────────────────────┐ │
│   │                                                                 │ │
│   │  Currently reading: Chapter 3 — The Homecoming                 │ │
│   │                                                                 │ │
│   │  ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░ 34%              │ │
│   │                                                                 │ │
│   └────────────────────────────────────────────────────────────────┘ │
│                                                                       │
│   ┌────────────────────────────────────────────────────────────────┐ │
│   │  EDITORIAL THINKING                                  ◉ LIVE    │ │
│   │  ────────────────────────────────────────────────────────────  │ │
│   │                                                                 │ │
│   │  ┌─ 2:34 ──────────────────────────────────────────────────┐   │ │
│   │  │                                                          │   │ │
│   │  │  "...she had lived there for fifteen years, maybe 20..."│   │ │
│   │  │                                                          │   │ │
│   │  │  Hmm. 'Fifteen' spelled out, but '20' as a numeral.     │   │ │
│   │  │  Let me check the pattern in this manuscript...          │   │ │
│   │  │                                                          │   │ │
│   │  │  [scanning earlier chapters]                             │   │ │
│   │  │                                                          │   │ │
│   │  │  Right. The author spells out numbers under a hundred.  │   │ │
│   │  │  Page 12: "seven years." Page 34: "forty-two steps."    │   │ │
│   │  │  This '20' should be 'twenty' to match.                 │   │ │
│   │  │                                                          │   │ │
│   │  │  → Correcting to 'twenty' for consistency.              │   │ │
│   │  │                                                          │   │ │
│   │  └──────────────────────────────────────────────────────────┘   │ │
│   │                                                                 │ │
│   │  ┌─ 2:31 ──────────────────────────────────────────────────┐   │ │
│   │  │                                                          │   │ │
│   │  │  "Make we go before dem come back!"                     │   │ │
│   │  │                                                          │   │ │
│   │  │  Flagged as grammar error. But wait — this is Emeka     │   │ │
│   │  │  speaking. Earlier, he said "I no get time for dis."    │   │ │
│   │  │                                                          │   │ │
│   │  │  This is Nigerian Pidgin. It's not an error. It's his   │   │ │
│   │  │  voice. The character would sound wrong without it.     │   │ │
│   │  │                                                          │   │ │
│   │  │  ✓ Preserved. This is intentional characterization.     │   │ │
│   │  │                                                          │   │ │
│   │  └──────────────────────────────────────────────────────────┘   │ │
│   │                                                                 │ │
│   │  ┌─ 2:28 ──────────────────────────────────────────────────┐   │ │
│   │  │                                                          │   │ │
│   │  │  "Its the only way forward," he said.                   │   │ │
│   │  │                                                          │   │ │
│   │  │  Missing apostrophe. 'Its' should be 'It's' — this is   │   │ │
│   │  │  the contraction, not the possessive.                   │   │ │
│   │  │                                                          │   │ │
│   │  │  → Corrected: "It's the only way forward"               │   │ │
│   │  │                                                          │   │ │
│   │  └──────────────────────────────────────────────────────────┘   │ │
│   │                                                                 │ │
│   │                                              [scroll for more]  │ │
│   └────────────────────────────────────────────────────────────────┘ │
│                                                                       │
│   ┌────────────────────────────────────────────────────────────────┐ │
│   │  SESSION NOTES                                                 │ │
│   │  ────────────────────────────────────────────────────────────  │ │
│   │  📝 Style established: Numbers under 100 spelled out          │ │
│   │  📝 Character voice: Emeka speaks Nigerian Pidgin              │ │
│   │  📝 Spelling: American English ('gray', 'color', 'favor')      │ │
│   │  ⚠️  1 query pending: Chidinma's age inconsistency             │ │
│   └────────────────────────────────────────────────────────────────┘ │
│                                                                       │
└──────────────────────────────────────────────────────────────────────┘
```

---

### The Completed Report: Proofreader's Notes

After processing, the report reads like a colleague's thoughtful handover:

```markdown
# Proofreader's Notes
## The Seed Takes Root — Manuscript Review

I've been through the full manuscript. Here's what I found and how I handled it.

---

### What I Corrected

**Spelling & Typos (23 corrections)**
Mostly straightforward — 'teh' → 'the', 'recieve' → 'receive', that sort of thing. 
One recurring issue: 'grey' appeared 3 times in a manuscript that's otherwise 
American English ('gray' appears 14 times). I standardized to 'gray'.

**Punctuation (18 corrections)**  
Several missing apostrophes in contractions ('its' → 'it's', 'didnt' → 'didn't').
A few unclosed quotation marks. One comma splice I converted to a semicolon.

**Consistency fixes (12 corrections)**
- 'Okonkwo' was spelled 'Okonkwu' once (p. 147). Corrected.
- Numbers: A few numerals that should have been spelled out per the manuscript's pattern.
- 'Chapter' capitalization was inconsistent in cross-references. Standardized.

---

### What I Preserved

**Character Voice**
Emeka and Adaeze both speak Nigerian Pidgin — "I no fit," "make we go," "nau" as emphasis. 
I initially flagged these, then realized they're consistent characterization. 
The characters would lose their authenticity without this voice. Left untouched.

**Intentional Fragments**
Several sentence fragments in tense moments. These create pace — they're doing work. 
I resisted the urge to "complete" them.

**Stylistic Repetition**  
"Home. She was finally home." The repetition is intentional emphasis. Preserved.

---

### What I'm Flagging for You

**1. Chidinma's Age (Chapters 1 & 5)**
In Chapter 1, Chidinma is 9 years old in 1987. In Chapter 5, she's described as 14 in 1990.
That math gives us 12-13, not 14. I can't know which detail is correct — the year, 
the starting age, or the later age. Please verify.

**2. Eye Color (Chapters 3 & 7)**
Adaeze has "warm brown eyes" on page 34, but "dark black eyes" on page 89.
Might be intentional (lighting, mood), might be an oversight. Wanted you to see it.

**3. Place Name: Umuahia / Umu-Ahia**
Both spellings appear. 'Umuahia' is the standard spelling for the Nigerian city. 
'Umu-Ahia' appears once (p. 203). Typo, or intentional variant for a fictional place?

---

### Style Sheet

For reference (and for future work on this manuscript):

| Category | Convention Used |
|----------|-----------------|
| English variety | American (gray, color, organize) |
| Numbers | Spelled out under 100 |
| Serial comma | Not used |
| Em dashes | Closed (no spaces) |
| Dialogue | Double quotes, British placement (outside periods) — interesting mix |
| Chapters | "Chapter One" (spelled out, capitalized) |

---

### A Note on the Writing

This is a beautiful manuscript. The voices are distinct, the prose has rhythm, 
and the Pidgin dialogue adds tremendous authenticity. I tried to stay out of 
the way of the author's craft while catching the mechanical issues.

The timeline query is the main thing to address. Everything else is minor.

— Editrix
```

---

### Implementation: Prompt Engineering for Human Voice

The key is prompting the model to *think out loud* as it works:

```python
EDITORIAL_THINKING_PROMPT = """
You are a thoughtful, experienced proofreader working through this manuscript. 
As you read, share your thinking process — not as a robot reporting results, 
but as a skilled editor talking through their work.

When you notice something, think out loud:
- "Hmm, this doesn't match what I saw earlier..."
- "Let me check if this is dialect..."
- "Hold on, the math doesn't add up..."
- "Actually, no — this is the author's voice. Leaving it."

Show your deliberation. Show when you're uncertain. Show when you catch yourself 
about to make a mistake. Show your respect for the author's choices.

You are not a machine processing text. You are a craftsperson caring for 
someone's manuscript.

For each observation, output in this format:
{
    "excerpt": "the relevant text",
    "thinking": "your editorial thinking, in natural language, showing deliberation",
    "action": "corrected|preserved|flagged",
    "result": "what you did and why, briefly"
}
"""
```

---

### Technical: Streaming Thoughts to UI

```python
async def stream_editorial_thoughts(manuscript_chunk: str, websocket):
    """Stream editorial thinking to the UI in real-time."""
    
    async for thought in process_with_thinking(manuscript_chunk):
        # Add human pacing — don't dump everything instantly
        await asyncio.sleep(0.5)  # Brief pause between thoughts
        
        await websocket.send_json({
            "type": "editorial_thought",
            "timestamp": time.time(),
            "excerpt": thought.excerpt,
            "thinking": thought.thinking,
            "action": thought.action,
            "result": thought.result
        })
        
        # Longer pause for significant moments
        if thought.action == "flagged":
            await asyncio.sleep(1.0)  # Let it sink in
```

The pacing matters. Real thinking takes time. Don't make it feel like a machine gun of observations.

## Effort Estimate

| Component | Effort | Notes |
|-----------|--------|-------|
| Human voice prompt engineering | 3-4 days | The hardest part — making it feel real |
| Thought template library | 2-3 days | Natural language patterns for each situation |
| Backend streaming + storage | 3-4 days | Real-time thought capture, WebSocket |
| Live thinking stream UI | 4-5 days | The editorial feed with proper pacing |
| Session notes panel | 2-3 days | Running notes sidebar |
| Proofreader's Notes report | 3-4 days | Human-voice final summary |
| Pacing & feel tuning | 2-3 days | Making the rhythm feel right |
| Testing with real editors | 3-4 days | Get feedback, iterate on voice |
| **Total** | **22-30 days** | ~4-6 weeks |

**Note:** The extra time is worth it. This is our differentiator. A mechanical implementation would be faster but wouldn't create the "window to the soul" experience. The human voice is the product.

## Priority Recommendation

**P1 - Do after P0 issues are fixed, but this IS the product**

Rationale: This is not a feature. This is the **soul of the product**. 

Any tool can find typos. Grammarly does that. Word does that. What makes Editrix different is showing the *craft* of proofreading — the deliberation, the care, the expertise, the humility.

When an editor watches our UI and thinks "Yes, that's exactly how I would think about it," we've won. We've built something that respects their profession. Something that feels like a colleague, not a machine.

Fix Issues 1 & 2 first — table stakes. Then give this the attention it deserves. The human voice is the product.

**This will take longer than a mechanical implementation.** That's fine. Craft takes time. A rushed version that feels robotic would be worse than no version at all.

---

# Implementation Roadmap

## Week 1 (Immediate - Content Safety)

| Day | Task | Owner | Deliverable |
|-----|------|-------|-------------|
| Mon | Implement word count sanity check | Backend | Validation in pipeline |
| Tue | Add retry mechanism for failed chunks | Backend | Retry with backoff |
| Wed | Wire up QC circuit breaker | Backend | Processing halts on critical |
| Thu | Final assembly verification | Backend | End-to-end content check |
| Fri | Testing, edge cases, deploy | QA | Production-ready |

**Exit criteria:** No content loss on 10 test manuscripts including 80k+ word docs.

## Week 2-3 (Formatting Preservation)

| Week | Task | Deliverable |
|------|------|-------------|
| Week 2 | Format extraction (python-docx deep integration) | Ingest captures all formatting |
| Week 2 | Diff alignment algorithm | Text-to-text mapping works |
| Week 3 | Reconstruction pipeline | Output DOCX has formatting |
| Week 3 | Edge case handling + testing | Complex docs work |

**Exit criteria:** Round-trip a DOCX with headers, bold, italic, lists, footnotes—formatting preserved.

## Week 4-8 (Editorial Thinking UX — "Window to the Soul")

| Week | Task | Deliverable |
|------|------|-------------|
| Week 4 | Human voice prompt engineering | Natural editorial thinking patterns |
| Week 4 | Thought template library | Language for every editorial situation |
| Week 5 | Backend streaming architecture | Real-time thought capture |
| Week 5 | Live thinking stream UI | Editorial feed with timestamps |
| Week 6 | Session notes panel | Running notes sidebar |
| Week 6 | Pacing & rhythm tuning | Make it feel like watching a real editor |
| Week 7 | Proofreader's Notes report | Human-voice summary |
| Week 7-8 | Testing with real editors | Iterate on voice and feel |

**Exit criteria:** A professional editor watches the UI and says "Yes, that's exactly how I think."

---

# Decision Points for CEO

1. **Content Safety (Issue 2):** Approve immediate start? This is 5 days to bulletproof the pipeline.

2. **Formatting (Issue 1):** Approve 2-week sprint? Consider: do we launch without this, or is it a blocker?

3. **Editorial Thinking UX (Issue 3):** 
   - **Option A:** Build after Issues 1 & 2 (conservative, 8-week total timeline)
   - **Option B:** Parallel track (more resources, faster, more risk)
   - **Option C:** Fast-follow — ship P0 fixes, then focus entirely on the soul
   
   **Recommendation:** Option C. The human voice is what makes this product special. Once the foundation is solid, this deserves full focus and craft time. Don't rush it.

4. **Resource allocation:** Do we need to bring in additional engineering support for the formatting work? The python-docx deep integration is specialized.

5. **Editorial voice testing:** We should have 2-3 real editors review the thinking stream before launch. Their feedback will be essential for tuning the voice. Budget time for this.

---

# Appendix: Technical Details

## A. Word Document Format Internals

DOCX files are ZIP archives containing XML:

```
manuscript.docx
├── [Content_Types].xml
├── word/
│   ├── document.xml      ← Main text content
│   ├── styles.xml        ← Paragraph/character styles  
│   ├── numbering.xml     ← List formatting
│   └── footnotes.xml     ← Footnote content
├── docProps/
│   └── core.xml          ← Metadata
```

The `document.xml` contains runs (`<w:r>`) with formatting:

```xml
<w:p>  <!-- paragraph -->
  <w:r>  <!-- run -->
    <w:rPr>  <!-- run properties -->
      <w:b/>  <!-- bold -->
      <w:i/>  <!-- italic -->
    </w:rPr>
    <w:t>formatted text</w:t>
  </w:r>
</w:p>
```

Our ingest needs to preserve this structure, not flatten to plain text.

## B. Chunking Strategy for Large Documents

Current: Fixed token count per chunk
Problem: May split mid-paragraph, mid-sentence

Better approach:

```python
def smart_chunk(document: str, max_tokens: int = 4000) -> list[Chunk]:
    """Chunk at natural boundaries."""
    chunks = []
    
    # 1. Split by chapter first (if chapters exist)
    chapters = split_by_chapters(document)
    
    for chapter in chapters:
        if token_count(chapter) <= max_tokens:
            chunks.append(chapter)
        else:
            # 2. Split large chapters by scene breaks
            scenes = split_by_scene_breaks(chapter)
            
            for scene in scenes:
                if token_count(scene) <= max_tokens:
                    chunks.append(scene)
                else:
                    # 3. Last resort: split by paragraph
                    chunks.extend(split_by_paragraph(scene, max_tokens))
    
    # 4. Add overlap for context
    return add_overlap(chunks, overlap_tokens=200)
```

## C. Editorial Thought Categories

For structured output, define these categories:

| Category | Examples |
|----------|----------|
| `spelling_consistency` | grey/gray, judgement/judgment |
| `dialect_check` | Verifying non-standard grammar is intentional |
| `timeline_verify` | Age calculations, date arithmetic |
| `character_consistency` | Name spelling, physical descriptions |
| `style_decision` | Serial comma, number format |
| `voice_preservation` | Fragment intentional, repetition intentional |
| `cross_reference` | Chapter mentions, figure numbers |
| `punctuation_fix` | Mechanical corrections |
| `grammar_fix` | Subject-verb agreement, etc. |

---

*Document prepared: 26 January 2026*  
*Ready for CEO review*
