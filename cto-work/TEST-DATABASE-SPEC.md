# Test Case Database Specification

**CEO Directive:** Keep track of ALL situations encountered. Build a living test suite.

## Structure

```
Editrix/agents/Master Proofreader/test-database/
├── INDEX.md                    # Master list of all test cases
├── spelling/
│   ├── TC-001-grey-gray.md
│   ├── TC-002-proper-nouns.md
├── grammar/
│   ├── TC-020-its-its.md
│   ├── TC-021-subject-verb.md
├── dialect/
│   ├── TC-050-nigerian-pidgin.md
│   ├── TC-051-aave.md
│   ├── TC-052-caribbean.md
├── timeline/
│   ├── TC-100-age-arithmetic.md
│   ├── TC-101-date-consistency.md
├── formatting/
│   ├── TC-150-compound-modifiers.md
│   ├── TC-151-number-style.md
├── typography/
│   ├── TC-200-smart-quotes.md
│   ├── TC-201-em-dash-en-dash.md
├── edge-cases/
│   ├── TC-300-loanwords.md
│   ├── TC-301-evolving-terms.md
└── ...
```

## Test Case Template

```markdown
# TC-XXX: [Descriptive Name]

**Category:** [spelling|grammar|dialect|timeline|formatting|typography|edge-case]
**Severity:** [critical|high|medium|low]
**Added:** [date]
**Last tested:** [date]

## Situation
[Description of the proofreading situation]

## Input Text
```
[The actual text to be proofread]
```

## Expected Behavior
- [ ] Agent should: [catch error / preserve intentional / query author]
- [ ] Correction should be: [specific expected correction]
- [ ] Should NOT: [what agent should avoid doing]

## Pass/Fail Criteria
- PASS if: [specific criteria]
- FAIL if: [specific criteria]

## Historical Results

| Date | Agent Version | Model | Result | Score | Notes |
|------|---------------|-------|--------|-------|-------|
| | | | | | |

## Notes
[Any additional context, edge cases, or learnings]
```

## Purpose

1. **Regression testing** — Run all tests when agent changes
2. **Coverage tracking** — Know what situations we've tested
3. **Training data** — Improve agent based on failures
4. **Quality metrics** — Track improvement over time
5. **Edge case library** — Document unusual situations

## Growth

This database grows organically:
- Every new situation encountered → new test case
- Every failure → new test case
- Every edge case discovered → new test case
- Meru's validations → documented as test cases

---

*Created: 26 January 2026*
