# THE HANDOVER

## What It Is

A cinematic presentation that transforms scope data into a story. One editor walking another through the manuscript before they begin their work. Not a report. A handoff.

**CRITICAL: No extra API calls.** This uses ONLY existing data from:
- `book_map.json` (structure, folios, running heads, TOC)
- `style_fingerprint.json` (spelling patterns, dash styles)
- `proofread_runs/*.md` (corrections found, queries raised)

We are using data we already have, intelligently, to keep the user engaged.

## The Voice

**Persona:** A warm, experienced colleague who just finished reading the manuscript and wants to prepare you.

**Tone:**
- First person: "I noticed..." / "Watch for..." / "You'll see..."
- Collegial, generous, unhurried
- Noticing, not judging
- Preparing, not testing

**Never say:**
- "The system detected..."
- "Analysis shows..."
- Bullet points or metrics without context

## Complete Scope Coverage

The Handover MUST cover every data point. Nothing is skipped. Everything is told as story.

### From book_map.json

| Data Point | How to Present |
|------------|----------------|
| Page count | "382 pages in total. 8 pages of prelims, then 374 pages of main text." |
| Structure | "The book opens with prelims — title page, copyright, dedication. The story proper begins on page 9." |
| TOC | "No table of contents. We're diving straight in." OR "There's a contents page on page [X] — [X] chapters." |
| Folio style | "Page numbers are arabic, starting from page 7. The first six pages have no folios — that's normal for prelims." |
| Running heads | "No running heads in this layout. Clean pages, text only." OR "Running heads alternate: author name on verso, title on recto." |
| Back matter | "No back matter — the story ends and that's it." OR "After the story: acknowledgments, about the author, also by." |
| Chapter detection | "First chapter opens on page 9. I'll walk you through each one." |

### From style_fingerprint.json

| Data Point | How to Present |
|------------|----------------|
| ise/ize pattern | "She writes 'realise', 'recognise', 'apologise'. **-ise spellings**, 88% consistent. I found 7 instances of -ize — those might be intentional or might need checking." |
| Dash style | "**Em dashes** throughout — no spaces. 84% consistent. A few spaced en dashes slipped in; I've flagged them." |

### From proofread_runs (corrections & queries)

| Data Point | How to Present |
|------------|----------------|
| Total corrections | "I found [X] things to fix across the manuscript." |
| Total queries | "And [X] questions for you — places where I wasn't sure, so I'm asking." |
| Correction types | "Most were punctuation — commas, dashes. Some spelling. A few consistency catches." |
| Character names | "Names I tracked: [list]. Watch the spellings — I caught a few variants." |
| Common issues | "The most frequent fix: [X]. Keep an eye out for more." |

## The Experience

### 1. Opening

"Before you begin, let me walk you through what I found."

[Pause]

### 2. The Book at a Glance

"This is Between Yesterday and Tomorrow.

382 pages. 8 pages of front matter, then 374 pages of story. No back matter — it ends when it ends.

**British English.** -ise spellings, em dashes, single quotes for dialogue."

[Pause]

### 3. The Prelims

"Let's start at the beginning."

[Text flows — title page]

"Title page. Copyright. Then the dedication: 'For Mum.' Short. Personal."

[Pause]

"Page numbers begin on page 7. Arabic numerals. No running heads — clean layout."

### 4. Chapter by Chapter

"Chapter One begins on page 9."

[Text flows, 3-word focus, paragraph faded behind]

"We meet our narrator. First person, present tense — immediate.

The dialogue moves fast. She's **sharp**. Funny. A little guarded.

**Names to hold:**
- **Kasie** — best friend
- **Eric** — brother
- **Cian** — new, interesting"

[Pause at chapter end]

"Chapter One: Setup. Characters introduced. London. Office. Something she's not telling us."

[Repeat for each chapter — brief intro, flowing text, summary]

### 5. Style Observations

"Some things I noticed along the way:

**-ise spellings.** 'Realise', 'recognise'. 88% consistent. 7 slips into -ize — might be intentional, might not. **Flagged in red.**

**Em dashes.** No spaces. 84% consistent. A few spaced en dashes crept in. **Flagged.**

**Dialogue.** Heavy throughout — often 70%+ of a chapter. The author trusts you to keep up."

### 6. What I Fixed

"Across 374 pages, I found [X] corrections.

Most were small: punctuation, spacing, consistency.

[X] queries for you — places I wasn't sure. Your call."

### 7. Watch For

"**Things to keep an eye on:**

- Kasie vs Kasey (I caught two variants)
- Timeline — 'Now' chapters vs flashbacks
- Em dashes — a few inconsistencies remain
- Any -ize spellings you want to keep"

### 8. Closing

"That's the shape of it.

374 pages. British English. Dialogue-driven. Character-focused.

You're ready."

[Fade]

## Visual Design

**Text Flow:**
- 3-word focus (sharp/highlighted)
- Surrounding paragraph at 30% opacity
- Adjustable speed: slow / medium / fast

**Colour:**
- Default: Warm ink (#1f1f1f) on paper (#f7f3ea)
- **RED (#c41e3a):** Used ONLY for:
  - Character names (first mention)
  - Style observations (-ise, em dashes)
  - Inconsistencies caught
  - "Watch for" items
- Red = the editor's pen. Sparingly. When it appears, it matters.

**Timing:**
- After observations: 1.5s pause
- Between chapters: 2s pause
- After "Watch for": 1s pause
- Transitions: gentle fade

## Technical Requirements

1. **Data source:** book_map.json, style_fingerprint.json, proofread_runs/*.md
2. **No new API calls** — everything comes from existing scope data
3. **Location:** Dashboard, alongside Findings feed
4. **Controls:** Play / Pause / Speed (slow, medium, fast)
5. **Independence:** Can run before, during, or after proofreading
6. **Duration:** 5-10 minutes for full walkthrough
7. **Responsive:** Works on desktop and tablet

## Success Criteria

- [ ] Every data point from scope is presented (nothing skipped)
- [ ] Feels thorough AND meaningful (not a checklist)
- [ ] An editor watching feels genuinely prepared
- [ ] Enjoyable — they'd watch it again
- [ ] Red appears sparingly, always meaningfully
- [ ] Feels like a colleague, not a machine
- [ ] Zero additional API calls
