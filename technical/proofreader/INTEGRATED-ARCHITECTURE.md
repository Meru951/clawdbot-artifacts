# Editrix Proofreader — Integrated Architecture

**Date:** 2026-01-28
**Status:** Incorporating all improvements into Manager-Worker QC system

---

## Executive Summary

This document integrates:
1. **Original architecture** — Manager-Worker QC with 11-dimension rubric
2. **SME Scoping** — Comprehensive task identification (Pass 0)
3. **Dynamic pass allocation** — Tasks distributed intelligently, not by fixed category
4. **Style fingerprint preservation** — At every step, not just final pass
5. **CTO improvements** — Visual context, structure analysis, domain expertise

---

## Intake vs Scoping (NEW)

We now distinguish:
- **Intake (authoritative)**: user/editor preferences collected *before* scoping (UI Step 0).
- **Scoping (gap-filling)**: Pass 0 questions derived from the document, but **must not re-ask or override Intake**.

Scope persistence:
- `scope.json.intake` = authoritative inputs
- `scope.json.scoping_decisions` = gap-filling answers + derived flags
- `scope.json.decisions` = merged view (backwards compatible; Intake wins)

See: `ARCHITECTURE-INTAKE-SCOPING.md` for schema + UI flow.

## System Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                        DOCUMENT IN                               │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                     PASS 0: SME SCOPING                          │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │ • Identify ALL domains that apply                           ││
│  │ • Create COMPREHENSIVE task list (everything to be done)    ││
│  │ • Capture style fingerprint (applies to ALL passes)         ││
│  │ • Extract key terms and consistency watchpoints             ││
│  │ • Identify safety/sensitivity areas                         ││
│  │ • Determine audience and prerequisites                      ││
│  │ • Extract document structure (chapters, cross-refs)         ││
│  └─────────────────────────────────────────────────────────────┘│
│                                                                  │
│  OUTPUT: SME Scope Document + Complete Task List                 │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                         MANAGER                                  │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │ RECEIVES:                                                   ││
│  │ • SME Scope (domains, terms, style fingerprint)             ││
│  │ • Complete Task List from Pass 0                            ││
│  │ • Document structure                                        ││
│  │                                                             ││
│  │ DOES:                                                       ││
│  │ • Chunks document intelligently (respecting structure)      ││
│  │ • DYNAMICALLY allocates tasks across 3 passes               ││
│  │ • Assigns chunks to workers with full context               ││
│  │ • Tracks progress and handles failures                      ││
│  └─────────────────────────────────────────────────────────────┘│
│                                                                  │
│  OUTPUT: Chunked document + Task allocation per pass             │
└─────────────────────────────────────────────────────────────────┘
                              │
            ┌─────────────────┼─────────────────┐
            ▼                 ▼                 ▼
┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐
│   WORKER 1      │ │   WORKER 2      │ │   WORKER N      │
│   (Chunk 1)     │ │   (Chunk 2)     │ │   (Chunk N)     │
│                 │ │                 │ │                 │
│ Receives:       │ │ Receives:       │ │ Receives:       │
│ • Chunk text    │ │ • Chunk text    │ │ • Chunk text    │
│ • SME context   │ │ • SME context   │ │ • SME context   │
│ • Style print   │ │ • Style print   │ │ • Style print   │
│ • Task list     │ │ • Task list     │ │ • Task list     │
│ • Pass number   │ │ • Pass number   │ │ • Pass number   │
│                 │ │                 │ │                 │
│ Preserves:      │ │ Preserves:      │ │ Preserves:      │
│ • Author voice  │ │ • Author voice  │ │ • Author voice  │
│ • Style finger  │ │ • Style finger  │ │ • Style finger  │
└────────┬────────┘ └────────┬────────┘ └────────┬────────┘
         │                   │                   │
         └───────────────────┼───────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                        QC AGENT                                  │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │ STAGE 1: No-Cut Precondition (MUST PASS)                    ││
│  │ • Verify ALL content present                                ││
│  │ • If anything missing → reinstate from original             ││
│  │ • No iteration limit — must pass before Stage 2             ││
│  └─────────────────────────────────────────────────────────────┘│
│  ┌─────────────────────────────────────────────────────────────┐│
│  │ STAGE 2: 11-Dimension Scoring (max 3 iterations)            ││
│  │                                                             ││
│  │  1. Completeness                                            ││
│  │  2. Accuracy                                                ││
│  │  3. Consistency                                             ││
│  │  4. Scope Discipline                                        ││
│  │  5. Judgment Calibration                                    ││
│  │  6. Content Preservation (MUST BE 10)                       ││
│  │  7. Voice Preservation ← Style fingerprint check            ││
│  │  8. Style Sheet Quality                                     ││
│  │  9. Output Clarity                                          ││
│  │ 10. Cross-Reference Accuracy                                ││
│  │ 11. Formatting Integrity                                    ││
│  │                                                             ││
│  │ Threshold: 9.5/10 overall, no dimension below 8.0           ││
│  └─────────────────────────────────────────────────────────────┘│
│  ┌─────────────────────────────────────────────────────────────┐│
│  │ SANITY CHECKS:                                              ││
│  │ • Word count deviation < 15%                                ││
│  │ • No orchestration markers in output                        ││
│  │ • Structure hash preserved                                  ││
│  │ • No garbage/placeholder text                               ││
│  └─────────────────────────────────────────────────────────────┘│
│                                                                  │
│  IF FAILS: Retry with exponential backoff (max 3 attempts)       │
│  IF STILL FAILS: Preserve original + Limitations Statement       │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                        OUTPUT                                    │
│  • Correction list (Before/After pairs with locations)           │
│  • Query list (uncertainties for editor)                         │
│  • Out-of-scope flags (for copyeditor/developmental)             │
│  • Style sheet (conventions established)                         │
│  • SME flags (domain-specific issues for author review)          │
└─────────────────────────────────────────────────────────────────┘
```

---

## Pass 0: SME Scoping with Self-Learning (ENHANCED)

### Purpose
Analyze the document ONCE at the start to create a complete picture of:
1. What domains apply (yoga, anatomy, history, etc.)
2. Every single task that needs to be done
3. The author's style fingerprint (to preserve throughout)
4. Consistency watchpoints
5. Safety/sensitivity areas
6. **NEW: Skill assessment and generation** — Self-learning capability

### Self-Learning Flow (NEW)

```
┌─────────────────────────────────────────────────────────────────┐
│                  PASS 0: Self-Learning Process                   │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  1. SKILL ASSESSMENT                                             │
│     ┌────────────────────────────────────────────────────────┐  │
│     │ • Analyze document sample                              │  │
│     │ • Identify domain requirements (yoga, legal, etc.)     │  │
│     │ • Check skills/ folder for existing skills             │  │
│     │ • Determine confidence level (High/Medium/Low)         │  │
│     └────────────────────────────────────────────────────────┘  │
│                           ↓                                      │
│  2. GAP IDENTIFICATION                                           │
│     ┌────────────────────────────────────────────────────────┐  │
│     │ • Compare needed skills vs available skills            │  │
│     │ • Flag missing skills with High/Medium confidence      │  │
│     │ • Skip Low confidence to avoid noise                   │  │
│     └────────────────────────────────────────────────────────┘  │
│                           ↓                                      │
│  3. SKILL GENERATION                                             │
│     ┌────────────────────────────────────────────────────────┐  │
│     │ • Use LLM (gemini-3-flash-preview) to generate skill  │  │
│     │ • Create domain-specific SKILL.md                      │  │
│     │ • Save to skills/{domain}/SKILL.md                     │  │
│     │ • Add metadata.json with generation info               │  │
│     └────────────────────────────────────────────────────────┘  │
│                           ↓                                      │
│  4. SKILL LOADING                                                │
│     ┌────────────────────────────────────────────────────────┐  │
│     │ • Worker loads base + language + style + genre         │  │
│     │ • Worker loads domain-specific skills (generated)      │  │
│     │ • Skills compose in priority order                     │  │
│     │ • Available for THIS run and ALL future runs           │  │
│     └────────────────────────────────────────────────────────┘  │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### Example Self-Learning Scenario

**Document arrives:** "Life Yoga Teacher Training Manual"

**Pass 0 analyzes:**
```
Skills needed:
  ✓ british-english (exists)
  ✓ academic (exists)
  ✗ yoga (MISSING - High confidence)
  ✗ anatomy (MISSING - Medium confidence)
  ✗ sanskrit (MISSING - High confidence)
```

**System generates:**
1. Creates `skills/yoga/SKILL.md` with:
   - Yoga terminology rules
   - Capitalization of Sanskrit terms
   - Transliteration standards
   - Common mistakes to avoid

2. Creates `skills/anatomy/SKILL.md` with:
   - Anatomical term consistency
   - Latin naming conventions
   - Safety-related terminology

3. Creates `skills/sanskrit/SKILL.md` with:
   - Transliteration standards
   - Diacritic usage
   - Consistency rules

**Worker loads:**
```
Priority order:
1. DO NO HARM (non-negotiable)
2. base-proofreading (always)
3. british-english
4. academic
5. yoga          ← NEW, generated this run
6. anatomy       ← NEW, generated this run
7. sanskrit      ← NEW, generated this run
```

**Future runs:**
- Next yoga document already has yoga/anatomy/sanskrit skills
- System gets smarter over time
- No regeneration needed unless domain changes

### Output: SME Scope Document

```json
{
  "document_id": "lifeyoga-ttc",
  "analysis_timestamp": "2026-01-28T07:30:00Z",
  
  "domains": {
    "primary": ["yoga", "anatomy", "Indian philosophy"],
    "secondary": ["teacher training", "spirituality"]
  },
  
  "comprehensive_task_list": [
    {
      "id": "T001",
      "category": "terminology",
      "description": "Verify consistent transliteration of Sanskrit terms",
      "examples": ["Samakhya vs Samkhya", "Kapalbhati vs Kapalabhati"],
      "priority": "high",
      "suggested_pass": null  // Manager decides
    },
    {
      "id": "T002", 
      "category": "spelling",
      "description": "British English spelling consistency",
      "examples": ["practising not practicing", "organisation not organization"],
      "priority": "high",
      "suggested_pass": null
    },
    {
      "id": "T003",
      "category": "brand",
      "description": "Brand name consistency",
      "examples": ["Lifeyoga (one word) throughout"],
      "priority": "high",
      "suggested_pass": null
    },
    // ... complete list of ALL tasks
  ],
  
  "style_fingerprint": {
    "tone": "Reverent, philosophical, encouraging, technically precise",
    "voice": "Authoritative institutional ('We'), yet humble and student-centered",
    "sentence_style": "Mix of lyrical prose (philosophy) and concise imperatives (practice)",
    "formality": "High-level professional/academic",
    "distinctive_features": [
      "Sanskrit etymology to ground modern practices",
      "Integration of biological science with spiritual tradition"
    ],
    "preserve_absolutely": [
      "The warm, encouraging tone",
      "Technical precision in anatomical descriptions",
      "Respectful treatment of spiritual concepts"
    ]
  },
  
  "consistency_watchpoints": [
    "Lifeyoga vs Life Yoga",
    "Capitalization of yoga terms (Asana vs asana)",
    "Sanskrit transliteration style",
    "Hyphenation of compounds (breath-work vs breathwork)",
    "Number formatting (nine vs 9)"
  ],
  
  "key_terms": [
    "Lifeyoga", "prāṇāyāma", "āsana", "Hatha Yoga Pradipika",
    "Samkhya", "Nadi", "Chakra", "Kumbhaka", "Bandha"
  ],
  
  "safety_areas": [
    {
      "area": "Physical poses",
      "concern": "Injury risk without proper contraindications",
      "action": "Flag poses missing contraindication notes"
    },
    {
      "area": "Breath retention",
      "concern": "Kumbhaka can be dangerous without guidance",
      "action": "Verify safety warnings present"
    },
    {
      "area": "Medical claims",
      "concern": "Health claims need disclaimers",
      "action": "Flag absolute health claims for review"
    }
  ],
  
  "audience": {
    "primary": "Yoga teacher trainees with intermediate experience",
    "assumed_knowledge": ["Basic yoga practice", "Familiarity with common poses"],
    "reading_level": "Professional/academic"
  },
  
  "structure": {
    "chapters": 12,
    "sections": 47,
    "cross_references_found": 23,
    "figures": 15,
    "tables": 8
  }
}
```

---

## Manager: Dynamic Task Allocation

### Key Change: No Fixed Categories

**OLD (Bad):**
- Pass 1: "Spelling/Grammar" 
- Pass 2: "Consistency"
- Pass 3: "Final"

**NEW (Dynamic):**
Manager receives the complete task list and allocates based on:
1. Task dependencies (some tasks must come before others)
2. Task complexity (spread heavy tasks across passes)
3. Document-specific needs

### Example Allocation for Life Yoga

```
PASS 1 (Terminology & Core Mechanics):
  T001: Sanskrit transliteration consistency
  T002: British spelling
  T003: Brand name (Lifeyoga)
  T007: Basic punctuation
  T012: Typo correction

PASS 2 (Consistency & Structure):
  T004: Capitalization rules
  T005: Hyphenation
  T006: Number formatting
  T008: Cross-reference validation
  T009: Heading hierarchy

PASS 3 (Domain & Safety):
  T010: Anatomical accuracy flags
  T011: Safety contraindication check
  T013: Audience prerequisite check
  T014: Final consistency sweep
```

### Manager Prompt (receives SME Scope)

```markdown
You are the MANAGER for this proofreading job.

## SME SCOPE (from Pass 0)
[Full SME scope document injected here]

## YOUR TASK
1. Review the comprehensive task list
2. Allocate tasks across 3 passes intelligently
3. Consider dependencies (terminology before consistency checks)
4. Balance workload across passes
5. Chunk the document respecting structure (don't split mid-paragraph)

## STYLE FINGERPRINT (apply to ALL passes)
[Style fingerprint injected here]

Every worker must preserve this voice. This is not optional.
"Instagram filter" — same author, subtly better.

## OUTPUT
Provide:
1. Task allocation for each pass
2. Chunking strategy
3. Special instructions for workers
```

---

## Worker: Enhanced with SME Context

### Worker Prompt Template

```markdown
You are a WORKER processing chunk {chunk_id} of {total_chunks}.

## PASS {pass_number} OF 3

## YOUR TASKS THIS PASS
{allocated_tasks_for_this_pass}

## SME CONTEXT
Primary domains: {domains}
Key terms to watch: {key_terms}
Consistency watchpoints: {watchpoints}

## STYLE FINGERPRINT (PRESERVE THIS)
{full_style_fingerprint}

You MUST preserve the author's voice exactly.
Every correction should feel like the same author wrote it.
"Instagram filter" — same person, subtly better.

## SAFETY AREAS (FLAG, DON'T CORRECT)
{safety_areas}
If you see potential safety issues, FLAG them for author review.
Do NOT make safety-related corrections yourself.

## CHUNK CONTENT
{chunk_text}

## OUTPUT FORMAT
Follow the standard correction format:

CORRECTION [location]
Category: {category}
Before: {exact original}
After: {corrected text}

QUERY [location]
Issue: {description}
Question: {specific question}

SME FLAG [location]
Domain: {domain}
Type: {type}
Issue: {description}
Recommendation: {for author review}

## CRITICAL REMINDERS
1. NO-CUT MANDATE: Never delete content. Substitutions only.
2. CONSISTENCY PRINCIPLE: Check style sheet before every correction.
3. PRESERVE VOICE: Match the style fingerprint exactly.
4. SCOPE DISCIPLINE: You are a proofreader, not a copyeditor.
```

---

## QC Agent: Enhanced Validation

### Voice Preservation Check (New)

Add to 11-dimension rubric:

```markdown
## Dimension 7: Voice Preservation (Enhanced)

Score 1-10 based on:
- Does the corrected text sound like the same author?
- Is the tone preserved (warm, technical, formal, etc.)?
- Are distinctive features maintained?
- Would a reader notice the edits changed the voice?

SCORING:
10: Corrections are invisible — same author, cleaner
9: Minor voice drift, barely noticeable
8: Noticeable but acceptable voice changes
7: Voice somewhat altered
<7: Voice significantly changed — FAIL

Compare against style fingerprint:
{style_fingerprint}

If score < 8: Flag for revision with specific examples.
```

### SME Validation (New)

```markdown
## SME Validation Check

For each SME FLAG raised:
1. Is the concern valid for this domain?
2. Is the recommendation appropriate?
3. Is it properly scoped (flag, not correct)?

For each domain term correction:
1. Does the correction maintain domain accuracy?
2. Is the terminology consistent with the style sheet?
```

---

## Retry Mechanism (From Your Architecture)

```python
async def process_with_retry(chunk, max_retries=3, base_delay=2.0):
    """Process chunk with automatic retry on failure."""
    
    for attempt in range(max_retries):
        result = await process_chunk(chunk)
        
        # Validate against all checks
        if validate_all(result, chunk):
            return result
        
        if attempt < max_retries - 1:
            delay = base_delay * (2 ** attempt)
            log(f"Attempt {attempt + 1} failed, retrying in {delay}s")
            await sleep(delay)
    
    # All retries exhausted
    log_error(f"Chunk {chunk.id} failed after {max_retries} attempts")
    return preserve_original_with_warning(chunk)

def validate_all(result, original):
    """Run all validation checks."""
    checks = [
        validate_word_count(result, original, threshold=0.15),
        validate_no_orchestration_markers(result),
        validate_structure_preserved(result, original),
        validate_no_cut(result, original),
        validate_voice_preserved(result, original),  # NEW
    ]
    return all(checks)
```

---

## Circuit Breaker (Critical Failure Handling)

### What Triggers a Critical Failure

```python
CRITICAL_FAILURES = [
    "worker output is missing",
    "content was deleted",
    "voice significantly changed",
    "output appears to be empty",
    "no-cut violation",
]
```

### What Happens on Critical Failure

1. **Processing halts immediately** — No more chunks processed
2. **Work done so far is preserved** — All corrections/queries from completed chunks
3. **User sees clear status** — Output file shows exactly what completed

### User-Facing Output on Failure

```markdown
# ⚠️ PROOFREADING INCOMPLETE: {title}

---

## 🛑 PROCESSING HALTED

**Reason:** Critical failure: content was deleted

**Progress at failure:**
- Pass: 2 of 3
- Chunk: 5 of 12
- Chunks completed: 16

**Your document is safe.** The original has not been modified.

**Work completed before failure is shown below.** This work is valid and can be used.

---

## ✅ WORK COMPLETED BEFORE FAILURE

The following corrections, queries, and flags were generated before processing halted.
This work is valid and can be applied to your document.

## Corrections
*23 corrections found*
[corrections listed here]

## Queries  
*5 queries raised*
[queries listed here]

---

## Next Steps

1. Review the corrections above — they are valid and can be applied
2. The chunk that caused the failure may need manual review
3. Contact support if this error persists
```

### Console Output on Failure

```
    🛑 CRITICAL FAILURE: Critical failure: content was deleted
    ═══════════════════════════════════════════════════════════
    Processing halted to protect document integrity.
    Completed: Pass 2, Chunk 5/12
    All work done so far has been saved.
    ═══════════════════════════════════════════════════════════

============================================================
⚠️ PROOFREADING INCOMPLETE
============================================================
Reason: Critical failure: content was deleted
Completed: 16 of 36 chunks

Work saved to: manuscript_proofread.md
The corrections completed before failure are valid and usable.
```

### Key Principle: No Work Lost

- Every chunk that completed successfully is included in output
- User can apply valid corrections while investigating the failure
- Original document is never modified

---

## Output Format (Anti-Cutting Architecture)

### ALWAYS output correction list, NEVER rewritten document

```markdown
# Proofreading Results: {document_title}

## Metadata
- Document: {title}
- Words: {word_count}
- Passes: 3
- Model: {model}
- Time: {processing_time}
- QC Score: {final_score}/10

## SME Scope Applied
- Domains: {domains}
- Key Terms: {term_count}
- Safety Areas: {safety_count}
- Style: {style_summary}

## Corrections

CORRECTION [Chapter 1, p. 12]
Category: Terminology
Before: Samakhya
After: Samkhya

CORRECTION [Chapter 3, p. 45]
Category: British Spelling  
Before: practicing
After: practising

## Queries

QUERY [Chapter 2, p. 28]
Issue: Inconsistent capitalization
Question: Should "pranayama" be capitalized throughout? Currently mixed.

## SME Flags (For Author Review)

SME FLAG [Chapter 5, p. 67]
Domain: Safety
Type: Missing contraindication
Issue: Sirsasana (headstand) instructions don't mention contraindications
Recommendation: Add standard contraindications (neck injury, high BP, glaucoma, pregnancy)

## Out-of-Scope (For Copyeditor/Developmental)

OUT-OF-SCOPE [Chapter 7]
Type: Structural
Issue: This chapter seems out of order — references concepts not yet introduced
Note: May need reordering (developmental editing decision)

## Style Sheet

### Spelling
- British English throughout
- "Lifeyoga" (one word)

### Capitalization
- Yoga terms capitalized: Asana, Pranayama, Bandha
- General concepts lowercase: yoga, meditation

### Sanskrit Transliteration
- IAST without diacritics: Samkhya, Kapalabhati, Khechari
- Exception: prāṇa when emphasizing etymology

### Numbers
- Spell out one-ten
- Numerals for 11+
- Measurements in numerals: 5 litres, 12 cm
```

---

## Implementation Files

```
/Editrix/proofreader-agent/
├── INTEGRATED-ARCHITECTURE.md    # This document
├── src/
│   ├── pass_zero_interactive.py  # Pass 0: SME Scope + Skill Assessment (ENHANCED)
│   ├── skill_generator.py        # NEW: Skill generation using LLM
│   ├── skill_loader.py           # Skill loading and composition (ENHANCED)
│   ├── manager.py                # Manager: Task allocation + chunking
│   ├── worker.py                 # Worker: Chunk processing (ENHANCED)
│   ├── qc_agent.py               # QC: 11-dimension validation
│   ├── orchestrator.py           # Main orchestrator
│   ├── validation.py             # All validation checks
│   └── retry_handler.py          # Retry with exponential backoff
└── skills/
    ├── base-proofreading/
    │   └── SKILL.md              # Base skill (always loaded)
    ├── [21 specialized skills]   # Language, style guide, genre skills
    └── [generated domains]/      # NEW: Auto-generated domain skills
        ├── SKILL.md              # Generated skill content
        └── metadata.json         # Generation metadata
```

---

## Self-Learning Skill System — Technical Details

### Module: skill_generator.py

**Purpose:** Generate domain-specific proofreading skills using LLM analysis.

**Key Methods:**

```python
class SkillGenerator:
    def assess_skill_needs(document_sample, existing_skills) -> List[Dict]:
        """
        Analyze document and determine needed skills.
        Returns: [
            {
                "domain": "yoga",
                "confidence": "High",
                "reason": "Document contains extensive yoga terminology",
                "key_indicators": ["asana", "pranayama", "Sanskrit terms"],
                "exists": False
            }
        ]
        """
    
    def generate_skill(domain, document_sample, context) -> Dict:
        """
        Generate a complete SKILL.md for the domain.
        Uses gemini-3-flash-preview to analyze domain requirements
        and create comprehensive proofreading guidelines.
        """
    
    def generate_missing_skills(needed_skills, document_sample) -> Dict:
        """
        Generate all missing High/Medium confidence skills.
        Returns summary of what was generated/skipped/failed.
        """
```

**LLM Prompt Strategy:**

The skill generator uses a structured prompt that asks the LLM to:
1. Understand the domain based on document sample
2. Extract domain-specific terminology and conventions
3. Identify common pitfalls for proofreaders
4. Note safety/sensitivity issues
5. Create actionable rules with examples
6. Reference authoritative sources where applicable

**Output Format:**

Generated skills follow the same structure as hand-crafted skills:
```markdown
# Domain Name — Domain-Specific Proofreading Skill

**Generated:** YYYY-MM-DD
**Authority:** Based on document analysis
**Type:** Domain-specific

## Domain Overview
[What this domain is and why it needs special handling]

## Terminology
[Domain-specific terms and proper usage]

## Style Conventions
[Capitalization, hyphenation, numbers, etc.]

## Common Pitfalls
[What proofreaders often get wrong]

## Safety/Sensitivity
[Safety issues or cultural sensitivity concerns]

## Consistency Rules
[What needs to be consistent]

## Examples
[Correct vs incorrect usage]
```

### Module: pass_zero_interactive.py (ENHANCED)

**Added Method:**

```python
def assess_and_generate_skills(manuscript: str) -> Dict:
    """
    NEW: Integrated into Pass 0 scoping.
    
    1. List available skills
    2. Assess document needs using SkillGenerator
    3. Identify gaps (High/Medium confidence, not available)
    4. Generate missing skills
    5. Add to scope document
    
    Returns summary for logging/reporting.
    """
```

**Integration in Scoping Flow:**

```python
# Pass 0 now includes skill assessment
run_interactive_scoping(
    manuscript=manuscript,
    title=title,
    api_key=api_key,
    get_editor_response=callback,
    enable_skill_generation=True  # NEW parameter
)

# Flow:
# 1. Analyze document → decision points
# 2. Get editor decisions
# 3. Capture style fingerprint
# 4. Assess & generate skills ← NEW STEP
# 5. Generate task list
# 6. Finalize scope
```

### Module: skill_loader.py (ENHANCED)

**Added Method:**

```python
def load_domain_skill(domain: str) -> Optional[str]:
    """
    NEW: Load domain-specific skill (generated or hand-crafted).
    
    Normalizes domain name and looks for skills/{domain}/SKILL.md
    Adds to self.domain_skills list for composition.
    """
```

**Enhanced Composition:**

```python
def compose_prompt() -> str:
    """
    Priority order (highest to lowest):
    1. DO NO HARM (non-negotiable)
    2. base-proofreading (always)
    3. Language variety (British/American)
    4. Style guide (Chicago, Hart's, etc.)
    5. Genre (fiction, academic, etc.)
    6. Domain-specific skills ← NEW, loaded dynamically
    7. House style (overrides all above)
    """
```

### Module: worker.py (ENHANCED)

**Enhanced Method:**

```python
def _load_skills_from_scope():
    """
    Now loads domain-specific skills from scope.
    
    Previously: Only loaded language, style guide, genre
    Now: ALSO loads domain skills identified in Pass 0
    
    Checks scope['skills_needed'] for High/Medium confidence
    domains and loads them via skill_loader.load_domain_skill()
    """
```

### Skill Priority in Composition

When multiple skills are loaded, they compose in this order:

```
1. DO NO HARM          ← Core mandate (non-negotiable)
2. Base Proofreading   ← Always active
3. Language Variety    ← British/American English
4. Style Guide         ← Chicago, Hart's, AP, etc.
5. Genre               ← Fiction, academic, etc.
6. Domain Skills       ← Yoga, legal, medical, etc. (NEW)
7. House Style         ← Client overrides (highest priority)
```

Each layer adds specificity. Later layers can override earlier ones.
Domain skills sit between genre and house style — specific enough to 
matter, but house style still wins.

### Metadata Tracking

Each generated skill includes `metadata.json`:

```json
{
  "domain": "yoga",
  "domain_normalized": "yoga",
  "generated_at": "2026-01-28T10:30:00Z",
  "generator": "SkillGenerator",
  "model": "gemini-3-flash-preview",
  "auto_generated": true
}
```

This allows:
- Tracking what was auto-generated vs hand-crafted
- Regenerating skills if model improves
- Auditing skill quality over time
- Understanding system learning trajectory

### Benefits of Self-Learning

1. **Adapts to new domains** — First yoga doc generates yoga skill; 
   future yoga docs use it immediately

2. **Reduces manual work** — No need to hand-craft skills for every domain

3. **Learns from documents** — Generated skills are based on actual 
   document analysis, not generic rules

4. **Improves over time** — As more domains are encountered, 
   the skills library grows

5. **Consistent quality** — Generated skills follow the same structure 
   as hand-crafted skills

6. **Traceable** — Metadata shows when and how each skill was created

---

## Summary: What Changed

| Component | Before | After |
|-----------|--------|-------|
| Pass 0 | None | SME Scoping with comprehensive task list + **SELF-LEARNING** |
| Skills system | 22 static skills | 22 base + **auto-generated domain skills** |
| Skill loading | Manual/fixed | **Dynamic based on document analysis** |
| Domain expertise | Generic | **Learns from each document** |
| Task allocation | Fixed categories | Dynamic based on document |
| Style fingerprint | Pass 3 only | Every pass |
| Passes 1-3 | Pre-defined focus | Tasks from comprehensive list |
| Voice preservation | Not checked | QC dimension 7 enhanced |
| SME flags | Not present | New output category |
| Manager-Worker-QC | Ignored | Properly integrated |
| Retry mechanism | Ignored | Integrated |
| Circuit breaker | Ignored | Integrated |
| **System learning** | **Static** | **Self-improving over time** |

---

## Critical Principles (Preserved from Meru's Architecture)

1. **No-Cut Mandate**: Never delete authorial content
2. **Consistency Principle**: Consistency overrides individual correctness
3. **Anti-Cutting Architecture**: Output correction list, not rewritten document
4. **Quality Threshold**: 9.5/10 overall, no dimension below 8.0
5. **Scope Discipline**: Proofreader, not copyeditor
6. **Decision Framework**: Correct when certain, query when uncertain, leave alone when valid choice
7. **Style Fingerprint**: Preserve at every step — "Instagram filter"

---

## Skills System: 22 Specialized Skills

### Overview

The proofreader-agent includes 22 specialized skills that can be dynamically loaded and composed based on the document requirements. Skills are located in `/skills/` and loaded via `skill_loader.py`.

### Skill Priority Order

Skills are composed in strict priority order (highest to lowest):

1. **DO NO HARM** (non-negotiable, always first)
2. **House style** (if provided — overrides all below)
3. **Style guide** (Chicago, Hart's, AP, etc.)
4. **Language variety** (American/British English)
5. **Base proofreading skill** (always loaded, core foundation)

### Complete Skill Inventory (22 Skills)

#### 1. Core Foundation

| Skill | Path | Purpose |
|-------|------|---------|
| **base-proofreading** | `skills/base-proofreading/` | **ALWAYS LOADED.** Core proofreading role definition, no-cut mandate, consistency principle, systematic approach |

#### 2. Language Varieties (2 skills)

| Skill | Path | Purpose |
|-------|------|---------|
| **american-english** | `skills/american-english/` | AmE spelling, punctuation, date formats |
| **british-english** | `skills/british-english/` | BrE spelling, punctuation, date formats |

#### 3. Style Guides (10 skills)

| Skill | Path | Purpose |
|-------|------|---------|
| **chicago-manual** | `skills/chicago-manual/` | Chicago Manual of Style (CMOS) rules |
| **new-harts-rules** | `skills/new-harts-rules/` | New Hart's Rules (Oxford style) |
| **ap-stylebook** | `skills/ap-stylebook/` | Associated Press (journalism) |
| **apa-style** | `skills/apa-style/` | APA Publication Manual (academic psychology) |
| **mla-handbook** | `skills/mla-handbook/` | MLA Handbook (humanities) |
| **guardian-style** | `skills/guardian-style/` | Guardian newspaper style |
| **economist-style** | `skills/economist-style/` | The Economist style |
| **bluebook** | `skills/bluebook/` | The Bluebook (legal citation) |
| **mhra-style** | `skills/mhra-style/` | MHRA Style Guide (humanities research) |
| **ama-style** | `skills/ama-style/` | AMA Manual of Style (medical) |
| **butchers-copyediting** | `skills/butchers-copyediting/` | Butcher's Copy-editing guide |

#### 4. Genre-Specific (5 skills)

| Skill | Path | Purpose |
|-------|------|---------|
| **fiction** | `skills/fiction/` | Dialogue, character voice, narrative style |
| **academic** | `skills/academic/` | Citations, formal register, discipline-specific |
| **general-nonfiction** | `skills/general-nonfiction/` | Narrative nonfiction conventions |
| **digital-content** | `skills/digital-content/` | Web content, SEO, accessibility |
| **multilingual-content** | `skills/multilingual-content/` | Mixed-language documents, transliteration |

#### 5. Specialized Capabilities (3 skills)

| Skill | Path | Purpose |
|-------|------|---------|
| **comparative-proofreading** | `skills/comparative-proofreading/` | Compare against master/previous edition |
| **diacritics** | `skills/diacritics/` | Orthographic spectrum: when to retain/drop diacritics in loanwords |
| **house-style** | `skills/house-style/` | Template for custom house style overrides |

### How Skills Are Loaded

#### 1. From Pass 0 Scope

When Pass 0 analyzes the document, it determines:
- Language variety (British vs American)
- Style guide (if specified)
- Genre (fiction, academic, etc.)

These decisions are stored in `scope['decisions']`.

#### 2. Worker Initialization

When `Worker` is initialized with a scope, it:

```python
# In worker.py __init__():
self.skill_loader = SkillLoader()
self._load_skills_from_scope()
```

#### 3. Skill Loading Logic

```python
def _load_skills_from_scope(self):
    """Load skills based on scope decisions."""
    # ALWAYS load base skill first (non-negotiable)
    self.skill_loader.load_base_skill()
    
    # Load language variety
    decisions = self.scope.get('decisions', {})
    language = decisions.get('language_variety', '')
    if 'British' in language:
        self.skill_loader.load_language_skill('british')
    elif 'American' in language:
        self.skill_loader.load_language_skill('american')
    
    # Load style guide
    style_guide = decisions.get('style_guide', '')
    if 'Chicago' in style_guide:
        self.skill_loader.load_style_guide('chicago')
    elif 'Hart' in style_guide:
        self.skill_loader.load_style_guide('harts')
    # ... etc for all style guides
    
    # Load genre skill
    genre = decisions.get('genre', '')
    if 'fiction' in genre.lower():
        self.skill_loader.load_genre_skill('fiction')
    # ... etc for all genres
    
    # Specialized capabilities
    # Load diacritics skill if document contains loanwords with accents
    if scope.get('needs_diacritics', False):
        self.skill_loader.load_specialized_skill('diacritics')
    
    # Load comparative-proofreading if comparing against master
    if scope.get('comparative_mode', False):
        self.skill_loader.load_specialized_skill('comparative-proofreading')
    
    # House style (if provided)
    house_style = decisions.get('house_style', '')
    if house_style:
        self.skill_loader.set_house_style(house_style)
```

#### 4. Prompt Composition

When processing a chunk, Worker composes the full prompt:

```python
def process(self, chunk_text, ...):
    # Compose skills prompt (includes Do No Harm + all loaded skills)
    skills_prompt = self.skill_loader.compose_prompt()
    
    # Add worker-specific instructions
    prompt = f"""{skills_prompt}
    
    ---
    
    # WORKER ASSIGNMENT
    
    You are processing chunk {chunk_index} of {total_chunks}.
    Pass {pass_number} of 3.
    
    {sme_context}
    {style_fingerprint}
    {tasks}
    
    {chunk_text}
    """
```

### Skill File Structure

Each skill is a directory containing `SKILL.md`:

```
skills/
├── base-proofreading/
│   └── SKILL.md          # Core role definition, always loaded
├── british-english/
│   └── SKILL.md          # BrE conventions
├── chicago-manual/
│   └── SKILL.md          # CMOS rules
└── fiction/
    └── SKILL.md          # Fiction-specific guidance
```

### Skill Composition Example

For a British English fiction manuscript following Hart's Rules:

**Skills loaded (in priority order):**
1. DO NO HARM (from `do_no_harm_prompt.py`)
2. base-proofreading (always)
3. british-english
4. new-harts-rules
5. fiction

**Resulting prompt structure:**
```markdown
# DO NO HARM (HIGHEST PRIORITY)
[no-cut mandate, consistency principle, voice preservation]

# BASE PROOFREADING SKILL (ALWAYS ACTIVE)
[core role definition, systematic approach, master checklist]

# LANGUAGE VARIETY
[British English spelling, punctuation, date formats]

# STYLE GUIDE
[Hart's Rules specifics]

# GENRE-SPECIFIC GUIDANCE
[Fiction conventions: dialogue, character voice, narrative]
```

### Using SkillOrchestrator

For external tools (like `gemini_proofreader.py`), use `SkillOrchestrator`:

```python
from orchestrator import SkillOrchestrator

orchestrator = SkillOrchestrator()

# Load specific skills
orchestrator.load_skill('base-proofreading')
orchestrator.load_skill('british-english')
orchestrator.load_skill('chicago-manual')

# Compose prompt
prompt = orchestrator.compose_prompt(
    skill_names=['base-proofreading', 'british-english', 'chicago-manual'],
    house_style="Always use single quotes for dialogue"
)
```

### Skill Development Guidelines

When creating new skills:

1. **One skill = one concern** (language variety OR style guide OR genre)
2. **Skills are additive** — they layer on top of base-proofreading
3. **Include priority guidance** — what overrides what
4. **Provide examples** — show don't tell
5. **Test composition** — verify the skill works in combination

### Skill Maintenance

- **Skills are version-controlled** with the agent
- **Each skill has a header** indicating source authority
- **Skills can reference** base-proofreading principles
- **Skills should be comprehensive** for their domain

---

## Complete Self-Learning Flow Example

### Scenario: First Yoga Document

**Document:** "Life Yoga Teacher Training Manual" (never seen before)

#### Pass 0 Execution:

```
┌─────────────────────────────────────────────────────────────────┐
│ PASS 0: Interactive Scoping + Self-Learning                     │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│ Step 1: Analyze Document                                         │
│   ✓ Found 12 decision points (British English, terminology...)  │
│   ✓ Captured style fingerprint                                  │
│                                                                  │
│ Step 2: Editor Decisions                                         │
│   ✓ British English                                              │
│   ✓ New Hart's Rules                                             │
│   ✓ Academic/instructional genre                                 │
│                                                                  │
│ Step 3: Self-Learning — Skill Assessment                         │
│   Checking available skills...                                   │
│   Found 21 existing skills                                       │
│                                                                  │
│   Analyzing document requirements...                             │
│   Document needs 5 domain skills:                                │
│     [✓ Available] british-english (High confidence)              │
│     [✓ Available] academic (High confidence)                     │
│     [✗ MISSING] yoga (High confidence)                           │
│       Reason: Extensive yoga terminology and Sanskrit terms      │
│     [✗ MISSING] anatomy (Medium confidence)                      │
│       Reason: Anatomical descriptions for poses                  │
│     [✗ MISSING] sanskrit (High confidence)                       │
│       Reason: Sanskrit transliteration inconsistencies           │
│                                                                  │
│ Step 4: Skill Generation                                         │
│   Generating 3 missing skills...                                 │
│                                                                  │
│   [1/3] Generating yoga skill...                                 │
│   ✓ Created skills/yoga/SKILL.md                                 │
│     Contains:                                                    │
│     • Yoga terminology (asana, pranayama, mudra...)              │
│     • Capitalization rules for Sanskrit terms                    │
│     • Common transliteration errors                              │
│     • Safety-related terminology                                 │
│                                                                  │
│   [2/3] Generating anatomy skill...                              │
│   ✓ Created skills/anatomy/SKILL.md                              │
│     Contains:                                                    │
│     • Anatomical term consistency                                │
│     • Latin naming conventions                                   │
│     • Muscle/bone terminology                                    │
│     • Body system references                                     │
│                                                                  │
│   [3/3] Generating sanskrit skill...                             │
│   ✓ Created skills/sanskrit/SKILL.md                             │
│     Contains:                                                    │
│     • IAST transliteration standards                             │
│     • Diacritic usage rules                                      │
│     • Common mistakes (Samakhya → Samkhya)                       │
│     • Consistency requirements                                   │
│                                                                  │
│   Generation Summary:                                            │
│   • Generated: 3 new skills                                      │
│   • Skipped: 0                                                   │
│   • Failed: 0                                                    │
│                                                                  │
│ Step 5: Task List Generation                                     │
│   ✓ Generated 23 tasks based on decisions and domain needs      │
│                                                                  │
│ Step 6: Scope Finalization                                       │
│   ✓ Scope complete and ready for Manager                        │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

#### Worker Execution (Pass 1, Chunk 1):

```python
# Worker initialization
worker = Worker(api_key=api_key, scope=scope_document)

# Skills loaded from scope:
worker._load_skills_from_scope()

# Loaded skills (in priority order):
# 1. DO NO HARM
# 2. base-proofreading
# 3. british-english
# 4. new-harts-rules
# 5. academic
# 6. yoga          ← Generated this run!
# 7. anatomy       ← Generated this run!
# 8. sanskrit      ← Generated this run!

# Prompt composition:
prompt = worker.skill_loader.compose_prompt()
# Result: 8 skills composed into single comprehensive prompt

# Processing:
worker.process(chunk_text, ...)
# Uses all skills to proofread chunk
# Yoga terminology corrections now domain-aware
# Sanskrit transliteration follows generated rules
# Anatomical terms consistent with medical conventions
```

#### Output Quality:

**Before self-learning:**
- Generic proofreading only
- Missed domain-specific issues:
  - "Samakhya" not corrected (should be "Samkhya")
  - Inconsistent "prāṇāyāma" vs "pranayama"
  - Mixed capitalization of yoga terms

**After self-learning:**
- Domain-aware proofreading
- Caught and corrected:
  - "Samakhya" → "Samkhya" (Sanskrit skill)
  - Consistent "prāṇāyāma" throughout (transliteration rules)
  - Capitalized "Asana" when referring to category (yoga skill)
  - "deltoid muscle" → "deltoid" (anatomy skill)

### Scenario: Second Yoga Document (Next Week)

**Document:** "Hatha Yoga Fundamentals"

#### Pass 0 Execution:

```
┌─────────────────────────────────────────────────────────────────┐
│ PASS 0: Interactive Scoping + Self-Learning                     │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│ Step 3: Self-Learning — Skill Assessment                         │
│   Checking available skills...                                   │
│   Found 24 existing skills (21 base + 3 generated)               │
│                                                                  │
│   Analyzing document requirements...                             │
│   Document needs 5 domain skills:                                │
│     [✓ Available] british-english (High confidence)              │
│     [✓ Available] academic (High confidence)                     │
│     [✓ Available] yoga (High confidence) ← REUSED!               │
│     [✓ Available] anatomy (Medium confidence) ← REUSED!          │
│     [✓ Available] sanskrit (High confidence) ← REUSED!           │
│                                                                  │
│ Step 4: Skill Generation                                         │
│   All needed skills are available! ✓                             │
│   No generation needed.                                          │
│                                                                  │
│   Generation Summary:                                            │
│   • Generated: 0 (all available)                                 │
│   • Reusing: 3 previously generated skills                       │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

**Result:** System learned from first document, immediately applies 
that knowledge to second document. No regeneration needed.

### Scenario: Medical Document (Month Later)

**Document:** "Clinical Anatomy for Physiotherapists"

#### Pass 0 Execution:

```
┌─────────────────────────────────────────────────────────────────┐
│ Step 3: Self-Learning — Skill Assessment                         │
│   Found 24 existing skills                                       │
│                                                                  │
│   Document needs:                                                │
│     [✓ Available] anatomy (High) ← From yoga doc!                │
│     [✗ MISSING] medical (High)                                   │
│     [✗ MISSING] physiology (Medium)                              │
│                                                                  │
│ Step 4: Skill Generation                                         │
│   Generating 2 missing skills...                                 │
│   ✓ Created skills/medical/SKILL.md                              │
│   ✓ Created skills/physiology/SKILL.md                           │
│                                                                  │
│   Reusing 1 previously generated skill (anatomy)                 │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

**Result:** System reuses anatomy skill from yoga document, 
generates only what's new (medical, physiology). Learning compounds.

### System Learning Trajectory

```
Week 1: Yoga doc       → Generate: yoga, anatomy, sanskrit
        Skills total: 24

Week 2: Yoga doc #2    → Generate: 0 (reuse all)
        Skills total: 24

Week 3: Legal doc      → Generate: legal, contract-law
        Skills total: 26

Week 4: Medical doc    → Generate: medical, physiology (reuse anatomy)
        Skills total: 28

Week 5: Yoga doc #3    → Generate: 0 (reuse all)
        Skills total: 28

Week 6: Technical doc  → Generate: software, api-documentation
        Skills total: 30

...after 6 months...    → Skills total: 45-50
                        → Most documents need 0-1 new skills
                        → System highly optimized for your domain mix
```

### Key Insight

The system becomes **increasingly efficient** over time:
- First document in a domain: Generates needed skills (~30-60 seconds)
- Subsequent documents: Reuses skills (immediate, 0 cost)
- Related domains: Shares skills (anatomy used in yoga AND medical)
- Learning compounds: Each new domain adds to available knowledge

**This is true self-learning.** The agent gets better at its job 
with every document it processes.

---

*Document created: 2026-01-28*
*Updated: 2026-01-28 — Added Self-Learning Skill System*
*Integrates: Original architecture + SME Scoping + Dynamic allocation + CTO improvements + Skills System + Self-Learning*
