# Proposed Approach: Proofreader V2
## Chief of Staff → CEO

**Date:** 27 January 2026  
**Status:** Research complete, awaiting CEO input on style guides

---

## EXECUTIVE SUMMARY

Three challenges to solve, in order:

| Phase | Challenge | Effort | Blocking |
|-------|-----------|--------|----------|
| **1** | Long Context (85K words) | 2-3 weeks | Everything |
| **2** | Formatting Preservation | 2-3 weeks | Production use |
| **3** | Style Guide Handling | 2-4 weeks | Publisher adoption |

**Total:** 6-10 weeks to production-ready proofreader

---

## PHASE 1: LONG CONTEXT (85,000 words)

### The Problem (Plain English)
When we process a full novel (85K words), things break:
- Parts of the manuscript disappear
- Internal system messages get pasted into the output
- The agent's decisions become inconsistent across chapters

### Why It Happens
- **85K words = ~113K tokens** — fits in Claude's input window
- **But output is limited to 4-16K tokens** — we MUST chunk
- Current chunking doesn't validate properly
- No overlap between chunks = context lost at boundaries
- No checksums = can't detect when output is garbage

### The Fix (CTO Research Summary)

**Chunking Strategy:**
- Chapter-based chunking (natural boundaries)
- 500-token overlap between chunks
- 200-token lookahead for context
- Chunk markers with checksums

**Validation:**
- Pre-flight: Word count, structure check
- Per-chunk: Output matches expected format, word count sanity (±15%)
- Post-assembly: Total word count, paragraph count, chapter markers intact
- Detect orchestration leakage ("DELEGATE TO:", "AWAITING OUTPUT")

**Reassembly:**
- Deduplication algorithm for overlapping regions
- Hash-based verification
- Original preserved, edits applied as patches

### Effort Estimate
| Task | Time |
|------|------|
| Chunking architecture | 3-4 days |
| Validation layer | 2-3 days |
| Reassembly algorithm | 2-3 days |
| Testing on real manuscripts | 3-4 days |
| **Total** | **2-3 weeks** |

---

## PHASE 2: FORMATTING PRESERVATION

### The Problem (Plain English)
A publisher sends a Word doc in Times New Roman 12pt, double-spaced. After proofreading, it comes back as plain text. All formatting gone.

Publishers won't accept this.

### Why It Happens
Current pipeline:
```
Word doc → Extract text → Send to AI → Get text back → ???
```
The formatting is lost at extraction and never restored.

### The Fix (CTO Research Summary)

**Tools Evaluated:**

| Tool | What It Does | Verdict |
|------|--------------|---------|
| python-docx | Read/write Word docs with formatting | ✅ **USE** (free, good enough) |
| diff-match-patch | Find differences between texts | ✅ **USE** (for mapping edits) |
| Aspose.Words | Full Word manipulation + Track Changes | 💰 $2K/year, best if budget exists |
| Pandoc | Convert between formats | ❌ Loses formatting on roundtrip |

**Recommended Architecture:**
```
Word doc (original)
    ↓
Extract text + formatting map
    ↓
Send text to AI
    ↓
Get corrections back
    ↓
Compute diff (original vs corrected)
    ↓
Apply diff to original Word doc (preserving formatting)
    ↓
Output: Word doc with edits, formatting intact
```

**Track Changes (Optional):**
- If user wants Track Changes: Use Aspose.Words ($2K/year) OR custom XML
- If user wants clean output: python-docx + diff-match-patch (free)

### Effort Estimate
| Task | Time |
|------|------|
| Format extraction + mapping | 3-4 days |
| Diff computation | 2-3 days |
| Patch application | 3-4 days |
| Track Changes (optional) | 3-5 days |
| Testing | 3-4 days |
| **Total** | **2-3 weeks** (without Track Changes) |

---

## PHASE 3: STYLE GUIDE HANDLING

### The Problem (Plain English)
Publishers don't just want "correct" proofreading. They want proofreading that follows THEIR specific style guide.

Examples:
- "Use Chicago Manual of Style, but with -ize spelling (not -ise)"
- "Use New Hart's Rules, but put punctuation inside quotation marks"
- "Use our house style sheet (attached)"

This is complex because style guides can be mixed and customized.

### Key Insight from Research
**Style is parametric, not monolithic.**

We don't need to implement "Chicago" as one thing. We need composable rules:
- Spelling region (British/American)
- -ize/-ise preference (separate from spelling region!)
- Quotation mark style (single/double, punctuation inside/outside)
- Serial comma (yes/no)
- Number styling (spell out under 10? under 100?)
- Capitalization conventions

### MVP Parameters (covers 80% of cases)

| Parameter | Options |
|-----------|---------|
| Spelling region | British / American / Canadian / Australian |
| -ize/-ise | Always -ize / Always -ise / Follow region |
| Quote style | Single-inside / Double-inside / Logical |
| Serial comma | Yes / No / Follow source |
| Numbers | Spell <10 / Spell <100 / Always numerals |
| Caps style | Title case / Sentence case / Follow source |

### What I Still Need
**Your detailed note on style guides** — to understand:
- What combinations publishers actually request
- Edge cases that trip up proofreaders
- How house style sheets work in practice
- What "excellent" looks like vs "good enough"

### Effort Estimate (Preliminary)
| Task | Time |
|------|------|
| Parameter architecture | 3-4 days |
| Core rules implementation | 5-7 days |
| House style sheet import | 3-5 days |
| Testing across variations | 5-7 days |
| **Total** | **2-4 weeks** |

---

## RECOMMENDED SEQUENCE

```
Week 1-2:  PHASE 1 — Long Context
           └─ CTO builds chunking + validation
           └─ Test on 3-5 real manuscripts

Week 3-4:  PHASE 2 — Formatting
           └─ CTO builds format preservation
           └─ Test Word doc round-trips

Week 5-8:  PHASE 3 — Style Guides
           └─ Implement parameter system
           └─ Add major style guides
           └─ House style import
```

---

## QUESTIONS FOR CEO

1. **Budget for Aspose.Words?** ($2K/year gets us Track Changes immediately. Otherwise we build custom, which takes longer.)

2. **Real manuscripts for testing?** Do we have 3-5 manuscripts at 60-85K words we can use for long-context testing?

3. **Priority: Track Changes vs Clean Output?** Which do publishers want more? This affects Phase 2 scope.

4. **Style guide priority?** Once I have your detailed note — which style guides should we support first? (Chicago, Hart's, AP?)

5. **House style sheets — examples?** Do you have any real house style sheets I can study?

---

## WHAT'S READY NOW

| Research | Location | Size |
|----------|----------|------|
| Long Context | `/Editrix/research/LONG-CONTEXT-RESEARCH.md` | 21KB |
| Formatting | `/Editrix/research/FORMATTING-RESEARCH.md` | 30KB |
| Style Guides | `/Editrix/research/STYLE-GUIDE-EXPLAINER.md` | 22KB |

All research available for your review.

---

## NEXT STEPS

1. ⏳ **Awaiting:** Your detailed note on style guides
2. ⏳ **Awaiting:** Answers to questions above
3. 🔧 **Ready to start:** Phase 1 (Long Context) can begin immediately
4. 🔧 **CTO available:** Standing by for implementation

---

*Chief of Staff*  
*27 January 2026*
