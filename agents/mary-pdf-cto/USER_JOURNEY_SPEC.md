# User Journey Spec: Editrix Proofreader Dashboard

*Spec by Claire, approved by Meru — 1 Feb 2026*

---

## Overview

The current dashboard shows "Hmm. Warming up..." immediately with no onboarding. This spec defines the complete user journey from first visit to completed proofread.

**Key principles (from UX research):**
- Never leave users with an empty/blank state
- Show progress at every step
- Provide clear next actions
- Keep users engaged during wait times
- Celebrate completion

---

## Phase 1: Welcome Screen

**When:** User first loads the dashboard (no active job)

```
┌─────────────────────────────────────────────────┐
│  📖 Editrix Proofreader                        │
│                                                 │
│  I'll review your typeset PDF and give you:    │
│                                                 │
│  📄 A highlighted PDF showing where            │
│     corrections are needed                      │
│                                                 │
│  📋 An editorial report explaining             │
│     what to change, where, and why             │
│                                                 │
│  ┌─────────────────────────────────────────┐   │
│  │                                         │   │
│  │     📤 Drop your PDF here               │   │
│  │        or click to browse               │   │
│  │                                         │   │
│  │     ✓ PDF files up to 500 pages        │   │
│  │     ✓ Typeset proofs work best         │   │
│  │                                         │   │
│  └─────────────────────────────────────────┘   │
│                                                 │
│  💬 Need help?                                  │
└─────────────────────────────────────────────────┘
```

**Behaviour:**
- Drag-drop zone accepts PDF files
- Click anywhere in zone opens file picker
- "Need help?" links to support/documentation
- Validate: PDF only, max 500 pages
- On invalid file: friendly error message

---

## Phase 2: Upload & Scoping

**When:** User drops/selects a PDF

```
┌─────────────────────────────────────────────────┐
│  📖 Editrix Proofreader                        │
│                                                 │
│  ✅ Uploaded: The Lost Souls Division.pdf      │
│                                                 │
│  📊 Analyzing your document...                  │
│  ▓▓▓▓▓▓░░░░░░░░  42%                           │
│                                                 │
│  📚 Structure Detected:                         │
│  ✓ Front matter (pp. 1-12)                     │
│  ✓ Chapter 1: The Beginning (pp. 13-45)        │
│  → Detecting more...                            │
│                                                 │
│  💬 Need help?                                  │
└─────────────────────────────────────────────────┘
```

**Behaviour:**
- Show filename immediately after upload
- Progress bar updates as pages are analyzed
- Show detected structure (chapters, front/back matter)
- Structure detection reassures user the system understands their book

---

## Phase 3: Proofreading In Progress

**When:** Scoping complete, proofreading begins

```
┌─────────────────────────────────────────────────┐
│  📖 Editrix Proofreader                        │
│                                                 │
│  Currently reviewing:                           │
│  Chapter 2: The Journey (page 47)               │
│                                                 │
│  ▓▓▓▓▓▓▓░░░░░░░  16% complete                  │
│                                                 │
│  Found 23 items to review                       │
│                                                 │
│  Estimated time remaining: ~12 minutes          │
│                                                 │
│  ─────────────────────────────────────────────  │
│                                                 │
│  ☕ Here's what you could do with that time:    │
│                                                 │
│     • Make a cup of tea                         │
│     • Stretch your legs                         │
│     • Reply to that email you've been avoiding  │
│     • Refill your water bottle                  │
│     • Take a quick walk around the office       │
│     • Finally clear those tabs                  │
│                                                 │
│  I'll be here when you get back.                │
│                                                 │
│  💬 Need help?                                  │
└─────────────────────────────────────────────────┘
```

**Behaviour:**
- Show current chapter name + page number
- Progress bar shows overall completion
- Running count of items found
- Time estimate (recalculated as we go)
- Rotate friendly suggestions based on estimated time:
  - Short (~5 min): stretch, refill water, check calendar
  - Medium (~10-15 min): make tea, reply to email, clear tabs, step outside
  - Long (~20+ min): coffee break, walk, tackle admin task
- "I'll be here when you get back" — reassuring

---

## Phase 4: Complete

**When:** Proofreading finished

```
┌─────────────────────────────────────────────────┐
│  📖 Editrix Proofreader                        │
│                                                 │
│  ✅ Done! Your proofread files are ready.      │
│                                                 │
│  📊 Summary:                                    │
│  • 288 pages reviewed                           │
│  • 147 corrections marked                       │
│  • 12 queries for your attention                │
│                                                 │
│  ─────────────────────────────────────────────  │
│                                                 │
│  📄 Highlighted PDF                             │
│     Shows where corrections are needed          │
│     [Download PDF →]                            │
│                                                 │
│  📋 Editorial Report                            │
│     Your key to each highlight —                │
│     what to change, where, and why              │
│     [View Report →]                             │
│                                                 │
│  🎬 Handover Video (optional)                   │
│     Watch me walk through the findings          │
│     [Play →]                                    │
│                                                 │
│  ─────────────────────────────────────────────  │
│                                                 │
│  [Start a new proofread →]                      │
│                                                 │
│  💬 Questions? We're here.                      │
└─────────────────────────────────────────────────┘
```

**Behaviour:**
- Celebration moment! ✅ Done!
- Clear summary stats
- Three deliverables clearly explained:
  1. Highlighted PDF — visual marks
  2. Editorial Report — the key explaining each highlight
  3. Handover Video — optional walkthrough
- "Start a new proofread" button resets to Phase 1
- Help link always visible

---

## Error States

### Upload Error
```
┌─────────────────────────────────────────────────┐
│  ⚠️ Couldn't process that file                 │
│                                                 │
│  Please check:                                  │
│  • File is a PDF                                │
│  • File is under 500 pages                      │
│  • File isn't password-protected                │
│                                                 │
│  [Try again →]                                  │
│                                                 │
│  💬 Need help?                                  │
└─────────────────────────────────────────────────┘
```

### Processing Error
```
┌─────────────────────────────────────────────────┐
│  ⚠️ Something went wrong                       │
│                                                 │
│  I ran into a problem on page 47.              │
│                                                 │
│  [Try again →]  [Download partial results →]    │
│                                                 │
│  💬 Need help?                                  │
└─────────────────────────────────────────────────┘
```

---

## Technical Notes

### State Management
- Store state in localStorage or URL params so refresh doesn't lose progress
- Poll backend for status updates every 2-3 seconds during proofreading

### Time Estimates
- Calculate based on: pages remaining × average time per page
- Update estimate every 10 pages
- Round to nearest 5 minutes for display

### Suggestions Rotation
- Pick 3-4 suggestions randomly from the appropriate time bucket
- Don't show same suggestions twice in a row

### Responsive Design
- Works on desktop (primary) and tablet
- Mobile: simplified view, same flow

---

## Implementation Priority

1. **Phase 1 (Welcome)** — FIRST: Replace blank "Warming up" state
2. **Phase 3 (Proofreading)** — Add progress + suggestions
3. **Phase 4 (Complete)** — Clear deliverables
4. **Phase 2 (Scoping)** — Structure detection display
5. **Error states** — Handle gracefully

---

*This spec supersedes the current dashboard behaviour.*
