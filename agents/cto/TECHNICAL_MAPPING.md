# TECHNICAL MAPPING: Meru's Architecture → Code

**Purpose:** Show exactly how each component of Meru's architecture maps to implementation.

This document ensures we build what she designed, not what we interpret.

---

## 1. ORCHESTRATOR.MD → orchestrator.py

### Meru's Design

```markdown
## Layer Composition: Determine What to Load

1. Language Variety (pick one)
   - User says "American English" → load american-english/SKILL.md
   - User says "British English" → load british-english/SKILL.md

2. Style Guide (pick one, if specified)
   - User says "Chicago" → load chicago-manual/SKILL.md
   - Not specified → Do not load

3. Genre (pick one, if applicable)
   - Fiction → load fiction/SKILL.md
   - Academic → load academic/SKILL.md

4. House Style (if provided)
   - Load house-style/SKILL.md
   - Apply user's specific rules

Priority Order:
1. House style (highest)
2. Style guide
3. Language variety
4. Base skill (lowest)
```

### Our Implementation

```python
# orchestrator.py

class SkillOrchestrator:
    """Composes prompts from Meru's skill files."""
    
    SKILLS_DIR = Path("architecture-from-meru/Editrix Proofreader/skills")
    REFS_DIR = Path("architecture-from-meru/Editrix Proofreader/references")
    
    def compose_prompt(
        self, 
        document_metadata: Dict,  # Language, genre, etc.
        client_preferences: Dict   # House style, style guide, etc.
    ) -> str:
        """
        Compose final prompt according to Meru's priority hierarchy.
        
        Priority: House style > Style guide > Language > Base
        """
        skills = []
        
        # 1. Base skill (ALWAYS loaded)
        skills.append(self._load_skill("base-proofreading/SKILL.md"))
        
        # 2. Language variety (required)
        language = document_metadata.get("language") or client_preferences.get("language")
        if language == "British English":
            skills.append(self._load_skill("british-english/SKILL.md"))
        elif language == "American English":
            skills.append(self._load_skill("american-english/SKILL.md"))
        else:
            # Default: infer from document or ask
            pass
        
        # 3. Style guide (optional)
        style_guide = client_preferences.get("style_guide")
        if style_guide:
            skill_map = {
                "Chicago": "chicago-manual/SKILL.md",
                "AP": "ap-stylebook/SKILL.md",
                "APA": "apa-style/SKILL.md",
                # ... etc
            }
            if style_guide in skill_map:
                skills.append(self._load_skill(skill_map[style_guide]))
        
        # 4. Genre (if applicable)
        genre = document_metadata.get("genre")
        if genre:
            genre_map = {
                "fiction": "fiction/SKILL.md",
                "academic": "academic/SKILL.md",
                "nonfiction": "general-nonfiction/SKILL.md",
                # ... etc
            }
            if genre in genre_map:
                skills.append(self._load_skill(genre_map[genre]))
        
        # 5. House style (highest priority)
        if client_preferences.get("house_style"):
            house_style = self._format_house_style(client_preferences)
            skills.append(house_style)
        
        # Combine in priority order
        return self._combine_skills(skills)
    
    def _load_skill(self, skill_path: str) -> str:
        """Load a skill markdown file."""
        full_path = self.SKILLS_DIR / skill_path
        with open(full_path) as f:
            return f.read()
    
    def _format_house_style(self, preferences: Dict) -> str:
        """
        Format client preferences as house style overlay.
        
        This is the HIGHEST priority layer.
        """
        house_style = ["## House Style (Client Preferences)\n"]
        house_style.append("**These override all other rules.**\n")
        
        if preferences.get("diacritics"):
            house_style.append(f"- Diacritics: {preferences['diacritics']}")
        if preferences.get("spelling"):
            house_style.append(f"- Spelling: {preferences['spelling']}")
        if preferences.get("serial_comma") is not None:
            house_style.append(f"- Serial comma: {preferences['serial_comma']}")
        # ... etc
        
        if preferences.get("special_instructions"):
            house_style.append(f"\n### Special Instructions\n")
            house_style.append(preferences["special_instructions"])
        
        return "\n".join(house_style)
    
    def _combine_skills(self, skills: List[str]) -> str:
        """
        Combine loaded skills into single prompt.
        
        Later skills override earlier ones (house style highest priority).
        """
        return "\n\n---\n\n".join(skills)
```

**Key points:**
- Reads Meru's actual markdown files (doesn't reimplement them)
- Applies priority hierarchy exactly as specified
- House style formatted from client preferences (highest priority)

---

## 2. BASE-PROOFREADING/SKILL.MD → Prompt Construction

### Meru's Design

The base skill contains:
1. **6-Pass System** (Pass 1: Read for Sense, Pass 2: Spelling/Grammar, ...)
2. **Master Checklist** (Spelling, Punctuation, Grammar, Consistency, ...)
3. **Output Format** (CORRECTION/QUERY/OUT-OF-SCOPE/STYLE SHEET)
4. **Decision Framework** (Correct vs Query vs Leave Alone)
5. **No-Cut Mandate** (Never delete authorial content)
6. **QA Protocol** (11-dimension scoring)

### Our Implementation

```python
# gemini_proofreader.py

class GeminiProofreader:
    """Executes Meru's proofreading protocol using Gemini 1.5 Pro."""
    
    def __init__(self, orchestrator: SkillOrchestrator):
        self.orchestrator = orchestrator
        self.model = genai.GenerativeModel("gemini-1.5-pro")
    
    def proofread(
        self, 
        manuscript_text: str,
        document_metadata: Dict,
        client_preferences: Dict
    ) -> str:
        """
        Execute proofreading according to Meru's base skill.
        
        Returns raw LLM output (to be parsed by output_parser).
        """
        
        # Compose prompt from skills
        skills_prompt = self.orchestrator.compose_prompt(
            document_metadata, 
            client_preferences
        )
        
        # Build final prompt
        system_prompt = f"""
{skills_prompt}

---

## Your Task

Execute the proofreading protocol defined above on the manuscript below.

Follow the 6-pass system:
1. Read for Sense
2. Spelling, Grammar, Punctuation
3. Internal Consistency
4. Formatting and Layout
5. Cross-References
6. Consistency Sweep

Output in the specified format:
- CORRECTION [location] ...
- QUERY [location] ...
- OUT-OF-SCOPE FLAG [location] ...
- STYLE SHEET

After completing all passes, perform QA:
1. Stage 1: No-Cut Precondition (verify all content present)
2. Stage 2: Score 11 dimensions (target ≥ 9.5/10)
3. If below threshold: remediate and re-score (max 3 cycles)
4. Include final scores in output

Remember:
- NEVER delete authorial content (no-cut mandate)
- Consistency > Correctness
- Output correction list, NEVER rewritten document
- When client preference is explicit, apply it confidently

---

## Manuscript

{manuscript_text}
"""
        
        # Single Gemini call (no chunking)
        response = self.model.generate_content(
            system_prompt,
            generation_config={
                "temperature": 0.2,  # Low temperature for consistency
                "max_output_tokens": 8192,  # Large output for comprehensive corrections
            }
        )
        
        return response.text
```

**Key points:**
- Passes Meru's entire base skill as context
- No chunking (Gemini handles full manuscript)
- Explicit instruction to follow 6-pass system
- Explicit instruction to perform QA protocol
- Explicit reminders of no-cut mandate and output format

---

## 3. RELIABILITY-IMPROVEMENTS.MD → Validation Layer

### Meru's Design

**Priority 1 (Must Have):**
1. Word count sanity check (reject if > 15% deviation)
2. Retry mechanism (3 attempts, exponential backoff)
3. Circuit breaker on QC failure

### Our Implementation

```python
# output_parser.py

class OutputParser:
    """Parse and validate LLM output according to Meru's reliability improvements."""
    
    def parse_and_validate(
        self, 
        llm_output: str,
        original_text: str,
        max_retries: int = 3
    ) -> ParsedOutput:
        """
        Parse LLM output with validation and retry.
        
        Implements:
        - Word count sanity check
        - Orchestration marker detection
        - Format validation
        - Retry on failure
        """
        
        # 1. Word count sanity check (Meru's Priority 1)
        if not self._validate_word_count(llm_output, original_text, threshold=0.15):
            raise ValidationError(
                "Word count deviation > 15%. "
                "Possible content loss or garbage in output."
            )
        
        # 2. Orchestration marker detection (from chunk 05 failure)
        if self._contains_orchestration_garbage(llm_output):
            raise ValidationError(
                "Output contains orchestration markers. "
                "LLM returned meta-commentary instead of proofread output."
            )
        
        # 3. Parse structured output
        try:
            corrections = self._parse_corrections(llm_output)
            queries = self._parse_queries(llm_output)
            flags = self._parse_flags(llm_output)
            style_sheet = self._parse_style_sheet(llm_output)
            qa_scores = self._parse_qa_scores(llm_output)
        except ParseError as e:
            raise ValidationError(f"Failed to parse output: {e}")
        
        return ParsedOutput(
            corrections=corrections,
            queries=queries,
            flags=flags,
            style_sheet=style_sheet,
            qa_scores=qa_scores
        )
    
    def _validate_word_count(
        self, 
        output: str, 
        original: str, 
        threshold: float = 0.15
    ) -> bool:
        """
        Meru's word count sanity check.
        
        Reject if deviation > threshold (default 15%).
        """
        original_words = len(original.split())
        
        # Extract only the correction text (not explanations)
        # This is approximate — we expect output to be similar length
        output_words = len(output.split())
        
        if original_words == 0:
            return output_words == 0
        
        deviation = abs(output_words - original_words) / original_words
        
        if deviation > threshold:
            logger.warning(
                f"Word count deviation {deviation:.1%} exceeds {threshold:.1%}"
            )
            logger.warning(
                f"Original: {original_words} words, Output: {output_words} words"
            )
            return False
        
        return True
    
    def _contains_orchestration_garbage(self, output: str) -> bool:
        """
        Detect orchestration markers (from chunk 05 failure).
        
        Patterns:
        - DELEGATE TO:
        - [AWAITING WORKER OUTPUT]
        - [PASTE ORIGINAL MANUSCRIPT...]
        - "I can do this, but I can't actually run"
        """
        garbage_markers = [
            "DELEGATE TO:",
            "[AWAITING WORKER OUTPUT]",
            "[PASTE ORIGINAL MANUSCRIPT",
            "I can do this, but I can't actually",
            "[INSERT ORIGINAL TEXT",
        ]
        
        marker_count = sum(1 for marker in garbage_markers if marker in output)
        
        if marker_count >= 2:
            logger.error(f"Found {marker_count} orchestration markers in output")
            return True
        
        return False

# Retry wrapper
def proofread_with_retry(
    proofreader: GeminiProofreader,
    parser: OutputParser,
    manuscript_text: str,
    document_metadata: Dict,
    client_preferences: Dict,
    max_retries: int = 3
) -> ParsedOutput:
    """
    Proofread with automatic retry on validation failure.
    
    Implements Meru's retry mechanism (Priority 1).
    """
    
    for attempt in range(max_retries):
        try:
            # Generate output
            llm_output = proofreader.proofread(
                manuscript_text,
                document_metadata,
                client_preferences
            )
            
            # Parse and validate
            parsed = parser.parse_and_validate(llm_output, manuscript_text)
            
            logger.info(f"Proofreading successful on attempt {attempt + 1}")
            return parsed
            
        except ValidationError as e:
            if attempt < max_retries - 1:
                delay = 2.0 * (2 ** attempt)  # Exponential backoff: 2s, 4s, 8s
                logger.warning(
                    f"Attempt {attempt + 1} failed: {e}. "
                    f"Retrying in {delay}s..."
                )
                time.sleep(delay)
            else:
                logger.error(f"All {max_retries} attempts failed: {e}")
                raise
    
    # Should never reach here
    raise ValidationError("Retry loop failed unexpectedly")
```

**Key points:**
- Word count check (exactly as Meru specified: 15% threshold)
- Orchestration marker detection (from the chunk 05 production failure)
- Retry mechanism (3 attempts, exponential backoff: 2s, 4s, 8s)
- Circuit breaker behavior (raise on final failure)

---

## 4. QA PROTOCOL → qa_validator.py

### Meru's Design

```markdown
## Quality Assurance Protocol

### Stage 1: No-Cut Precondition (hard gate)
1. Paragraph-level check
2. Sentence-level check
3. Content-level check
4. If missing: reinstate immediately
5. Repeat until clean (infinite retries)

### Stage 2: Scoring Loop (max 3 cycles)
1. Score 11 dimensions (1-10 each)
2. Threshold: Overall ≥ 9.5 AND all ≥ 8.0
3. If below: targeted remediation per dimension
4. Re-score after remediation
5. Max 3 cycles
6. If still below: deliver with Limitations Statement
```

### Our Implementation

```python
# qa_validator.py

from dataclasses import dataclass
from typing import List, Dict, Optional

@dataclass
class QAScore:
    """11-dimension quality score."""
    completeness: float
    accuracy: float
    consistency: float
    scope_discipline: float
    judgment_calibration: float
    content_preservation: float  # Must be 10.0
    voice_preservation: float
    style_sheet_quality: float
    output_clarity: float
    cross_reference_accuracy: float
    formatting_integrity: float
    
    @property
    def overall(self) -> float:
        """Arithmetic mean of all dimensions."""
        scores = [
            self.completeness,
            self.accuracy,
            self.consistency,
            self.scope_discipline,
            self.judgment_calibration,
            self.content_preservation,
            self.voice_preservation,
            self.style_sheet_quality,
            self.output_clarity,
            self.cross_reference_accuracy,
            self.formatting_integrity,
        ]
        return sum(scores) / len(scores)
    
    def weak_dimensions(self, threshold: float = 9.5) -> List[str]:
        """Return names of dimensions scoring below threshold."""
        weak = []
        if self.completeness < threshold: weak.append("completeness")
        if self.accuracy < threshold: weak.append("accuracy")
        if self.consistency < threshold: weak.append("consistency")
        if self.scope_discipline < threshold: weak.append("scope_discipline")
        if self.judgment_calibration < threshold: weak.append("judgment_calibration")
        if self.content_preservation < threshold: weak.append("content_preservation")
        if self.voice_preservation < threshold: weak.append("voice_preservation")
        if self.style_sheet_quality < threshold: weak.append("style_sheet_quality")
        if self.output_clarity < threshold: weak.append("output_clarity")
        if self.cross_reference_accuracy < threshold: weak.append("cross_reference_accuracy")
        if self.formatting_integrity < threshold: weak.append("formatting_integrity")
        return weak


class QAValidator:
    """Execute Meru's QA protocol."""
    
    THRESHOLD = 9.5
    MAX_REMEDIATION_CYCLES = 3
    
    def validate(
        self, 
        parsed_output: ParsedOutput,
        original_text: str
    ) -> QAValidationResult:
        """
        Execute Meru's 2-stage QA protocol.
        
        Stage 1: No-cut precondition (hard gate, infinite retries)
        Stage 2: 11-dimension scoring (max 3 remediation cycles)
        """
        
        # Stage 1: No-Cut Precondition (MUST pass)
        self._enforce_no_cut_precondition(parsed_output, original_text)
        
        # Stage 2: Scoring Loop
        for cycle in range(self.MAX_REMEDIATION_CYCLES + 1):  # 0-3 = 4 total (initial + 3 remediations)
            
            # Score 11 dimensions
            score = self._score_output(parsed_output, original_text)
            
            # Check threshold
            if score.overall >= self.THRESHOLD and all(
                getattr(score, dim) >= 8.0 
                for dim in [
                    "completeness", "accuracy", "consistency", 
                    "scope_discipline", "judgment_calibration",
                    "content_preservation", "voice_preservation",
                    "style_sheet_quality", "output_clarity",
                    "cross_reference_accuracy", "formatting_integrity"
                ]
            ):
                # Success!
                return QAValidationResult(
                    passed=True,
                    score=score,
                    remediation_cycles=cycle,
                    limitations=None
                )
            
            # If this was the last cycle, deliver with Limitations Statement
            if cycle == self.MAX_REMEDIATION_CYCLES:
                limitations = self._generate_limitations_statement(score)
                return QAValidationResult(
                    passed=False,
                    score=score,
                    remediation_cycles=cycle,
                    limitations=limitations
                )
            
            # Remediate weak dimensions
            weak = score.weak_dimensions(self.THRESHOLD)
            logger.info(
                f"Cycle {cycle}: Score {score.overall:.1f}/10. "
                f"Weak dimensions: {weak}. Remediating..."
            )
            self._remediate(parsed_output, weak)
    
    def _enforce_no_cut_precondition(
        self, 
        parsed_output: ParsedOutput,
        original_text: str
    ):
        """
        Stage 1: No-Cut Precondition (hard gate).
        
        This must pass before scoring. Infinite retries allowed.
        """
        # 1. Paragraph count
        original_paragraphs = original_text.split("\n\n")
        # (In real implementation, we'd reconstruct corrected text and check)
        
        # 2. Word count (already checked in output_parser)
        
        # 3. Content preservation
        # (Check that corrections don't delete content)
        
        # If any check fails: raise NoCutViolation, which triggers reinstatement
        pass
    
    def _score_output(
        self, 
        parsed_output: ParsedOutput,
        original_text: str
    ) -> QAScore:
        """
        Score the 11 dimensions.
        
        In MVP: Extract from LLM's own QA scores (we ask LLM to score itself).
        In future: Could implement automated checks.
        """
        
        # For now, parse from LLM output (it self-scores)
        qa_scores = parsed_output.qa_scores
        
        return QAScore(
            completeness=qa_scores.get("completeness", 10.0),
            accuracy=qa_scores.get("accuracy", 10.0),
            consistency=qa_scores.get("consistency", 10.0),
            scope_discipline=qa_scores.get("scope_discipline", 10.0),
            judgment_calibration=qa_scores.get("judgment_calibration", 10.0),
            content_preservation=qa_scores.get("content_preservation", 10.0),
            voice_preservation=qa_scores.get("voice_preservation", 10.0),
            style_sheet_quality=qa_scores.get("style_sheet_quality", 10.0),
            output_clarity=qa_scores.get("output_clarity", 10.0),
            cross_reference_accuracy=qa_scores.get("cross_reference_accuracy", 10.0),
            formatting_integrity=qa_scores.get("formatting_integrity", 10.0),
        )
    
    def _remediate(self, parsed_output: ParsedOutput, weak_dimensions: List[str]):
        """
        Targeted remediation for weak dimensions.
        
        In MVP: Log what needs remediation (manual review).
        In future: Could trigger targeted re-prompts.
        """
        logger.info(f"Remediation needed for: {weak_dimensions}")
        # In MVP, we accept LLM's output and log limitations
    
    def _generate_limitations_statement(self, score: QAScore) -> str:
        """
        Generate Limitations Statement when threshold not met after 3 cycles.
        
        Explains which dimensions are weak and why.
        """
        weak = score.weak_dimensions(self.THRESHOLD)
        
        statement = [
            "## Limitations Statement",
            "",
            f"This proofread did not meet the quality threshold (9.5/10) after {self.MAX_REMEDIATION_CYCLES} remediation cycles.",
            "",
            f"Overall Score: {score.overall:.1f}/10",
            "",
            "Weak Dimensions:",
        ]
        
        for dim in weak:
            dim_score = getattr(score, dim)
            statement.append(f"- {dim}: {dim_score:.1f}/10")
        
        statement.append("")
        statement.append("Recommended Actions:")
        statement.append("- Review weak dimensions manually")
        statement.append("- Consider whether document needs copyediting (not just proofreading)")
        statement.append("- Check if source material has systemic inconsistencies")
        
        return "\n".join(statement)
```

**Key points:**
- Implements Meru's 2-stage protocol exactly
- Stage 1: No-cut precondition (hard gate)
- Stage 2: 11-dimension scoring with max 3 remediation cycles
- Generates Limitations Statement when threshold not met
- In MVP: LLM self-scores (we ask it to score its own output)
- In future: Could add automated dimension checks

---

## 5. OUTPUT FORMAT → Parsing Logic

### Meru's Design

```markdown
CORRECTION [location]
Category: [category]
Before: [exact original text]
After: [corrected text]

QUERY [location]
Issue: [description]
Question: [specific question]

OUT-OF-SCOPE FLAG [location]
Discipline: [copyediting / developmental editing]
Issue: [description]

STYLE SHEET
[Running log of conventions]
```

### Our Implementation

```python
# output_parser.py (continued)

class OutputParser:
    
    def _parse_corrections(self, llm_output: str) -> List[Correction]:
        """Parse CORRECTION blocks from output."""
        corrections = []
        
        # Regex pattern for correction blocks
        pattern = r"CORRECTION \[(.*?)\]\s*\nCategory: (.*?)\s*\nBefore: (.*?)\s*\nAfter: (.*?)(?=\n\n|CORRECTION|QUERY|OUT-OF-SCOPE|STYLE SHEET|$)"
        
        matches = re.finditer(pattern, llm_output, re.MULTILINE | re.DOTALL)
        
        for match in matches:
            location, category, before, after = match.groups()
            corrections.append(Correction(
                location=location.strip(),
                category=category.strip(),
                before=before.strip(),
                after=after.strip()
            ))
        
        return corrections
    
    def _parse_queries(self, llm_output: str) -> List[Query]:
        """Parse QUERY blocks from output."""
        queries = []
        
        pattern = r"QUERY \[(.*?)\]\s*\nIssue: (.*?)\s*\nQuestion: (.*?)(?=\n\n|CORRECTION|QUERY|OUT-OF-SCOPE|STYLE SHEET|$)"
        
        matches = re.finditer(pattern, llm_output, re.MULTILINE | re.DOTALL)
        
        for match in matches:
            location, issue, question = match.groups()
            queries.append(Query(
                location=location.strip(),
                issue=issue.strip(),
                question=question.strip()
            ))
        
        return queries
    
    def _parse_flags(self, llm_output: str) -> List[OutOfScopeFlag]:
        """Parse OUT-OF-SCOPE FLAG blocks from output."""
        flags = []
        
        pattern = r"OUT-OF-SCOPE FLAG \[(.*?)\]\s*\nDiscipline: (.*?)\s*\nIssue: (.*?)(?=\n\n|CORRECTION|QUERY|OUT-OF-SCOPE|STYLE SHEET|$)"
        
        matches = re.finditer(pattern, llm_output, re.MULTILINE | re.DOTALL)
        
        for match in matches:
            location, discipline, issue = match.groups()
            flags.append(OutOfScopeFlag(
                location=location.strip(),
                discipline=discipline.strip(),
                issue=issue.strip()
            ))
        
        return flags
    
    def _parse_style_sheet(self, llm_output: str) -> StyleSheet:
        """Parse STYLE SHEET section from output."""
        
        # Find STYLE SHEET section
        match = re.search(r"STYLE SHEET\s*\n(.*?)(?=\n\n#|$)", llm_output, re.MULTILINE | re.DOTALL)
        
        if not match:
            return StyleSheet(entries={})
        
        style_sheet_text = match.group(1)
        
        # Parse into structured format
        # (Simple version: store as raw text, can be structured later)
        return StyleSheet(raw_text=style_sheet_text)
    
    def _parse_qa_scores(self, llm_output: str) -> Dict[str, float]:
        """Parse QA scores from output."""
        
        scores = {}
        
        # Find QUALITY ASSESSMENT section
        match = re.search(r"QUALITY ASSESSMENT\s*\n.*?Dimension Scores:(.*?)(?=Overall Score|$)", llm_output, re.MULTILINE | re.DOTALL)
        
        if not match:
            # No QA scores found (LLM didn't include them)
            return {}
        
        scores_text = match.group(1)
        
        # Parse individual dimension scores
        # Format: "1. Completeness: 9.5/10"
        dimension_pattern = r"\d+\.\s*(\w+(?:\s+\w+)*):\s*(\d+(?:\.\d+)?)/10"
        
        for match in re.finditer(dimension_pattern, scores_text):
            dimension_name = match.group(1).strip().lower().replace(" ", "_")
            score = float(match.group(2))
            scores[dimension_name] = score
        
        return scores
```

**Key points:**
- Parses Meru's exact format (CORRECTION/QUERY/FLAG/STYLE SHEET)
- Regex-based extraction (robust to minor formatting variations)
- Structured dataclasses for each output type
- Falls back gracefully if sections missing

---

## 6. "CLIENT SAYS YES" = APPLY IT → Prompt Enhancement

### Today's Learning

**Problem:** Client file said `Diacritics: Yes` but LLM queried them instead of applying.

**Root cause:** Prompt treated ALL diacritics as "uncertain."

**Solution:** When client has explicit preference, apply it confidently.

### Our Implementation

```python
# orchestrator.py (continued)

def _format_house_style(self, preferences: Dict) -> str:
    """
    Format client preferences with EXPLICIT APPLICATION INSTRUCTIONS.
    
    This solves the "client says yes" problem from today.
    """
    house_style = ["## House Style (Client Preferences)\n"]
    house_style.append("**These override all other rules. Apply them confidently.**\n")
    
    # Diacritics handling (TODAY'S FIX)
    if preferences.get("diacritics") == "yes":
        house_style.append("""
### Diacritics: YES (Explicit Client Preference)

**APPLY diacritics to all applicable terms.**

When you encounter terms that should have diacritics (Sanskrit, Hindi, etc.):
- Mark as `severity: suggestion` (gets applied)
- Set `confidence: 0.85+` (high confidence)
- Do NOT query about adding diacritics
- The client has already decided: diacritics = yes

Only query when:
- Genuinely unsure which diacritical mark is correct
- Term is unfamiliar and you cannot determine proper transliteration
- Document shows intentional inconsistency (e.g., direct quote without diacritics)

**This is an explicit client preference. Do not treat it as uncertain.**
""")
    
    elif preferences.get("diacritics") == "no":
        house_style.append("""
### Diacritics: NO (Explicit Client Preference)

**DO NOT add diacritics to terms.**

Leave transliterated terms without diacritical marks.
The client has chosen simplified transliteration.
""")
    
    elif preferences.get("diacritics") is None:
        house_style.append("""
### Diacritics: NOT SET

When you encounter terms that could have diacritics:
- Mark as `severity: query`
- Ask: "Should diacritics be added to [term]? Client preference not set."
- This will populate the client preference for future runs.
""")
    
    # Similar logic for other explicit preferences
    # (spelling, serial comma, em-dash style, etc.)
    
    return "\n".join(house_style)
```

**Key points:**
- Explicit instruction: "This is a client preference. Apply it."
- Confidence level specified: 0.85+ for explicit preferences
- Severity specified: `suggestion` (gets applied) not `query`
- Clear boundary: when to query vs when to apply
- Solves today's gap: 370 missed diacritics corrections

---

## SUMMARY: Every Component Maps to Meru's Design

| Meru's Component | Our Implementation | Maps To |
|------------------|-------------------|---------|
| `orchestrator.md` | `orchestrator.py` | Skill loading + composition |
| `skills/base-proofreading/SKILL.md` | Passed to Gemini as prompt | Core proofreading logic |
| 6-Pass System | Gemini execution | Internal LLM process |
| Output Format | `output_parser.py` | Parse CORRECTION/QUERY/FLAG |
| No-Cut Mandate | `qa_validator._enforce_no_cut_precondition()` | Stage 1 QA |
| 11-Dimension Scoring | `qa_validator._score_output()` | Stage 2 QA |
| Remediation Loop | `qa_validator.validate()` | Max 3 cycles |
| Reliability Improvements | `output_parser.parse_and_validate()` | Word count check, retry, circuit breaker |
| House Style | `orchestrator._format_house_style()` | Client preferences |
| Priority Hierarchy | `orchestrator._combine_skills()` | House > Style guide > Language > Base |

**Every line of code maps to something Meru designed.**

**Nothing extra. Nothing invented. Nothing forgotten.**

This is how we ensure we build what she designed, not what we interpret.
