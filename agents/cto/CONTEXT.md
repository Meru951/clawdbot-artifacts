# CONTEXT.md — CTO Agent Context Loader

*This file lists what should be loaded when the CTO agent is spawned.*

## Required Reading (Load These First)

1. **SOUL.md** — Who I am and how I think
2. **IDENTITY.md** — My identity markers
3. **AGENTS.md** — How I operate

## Editrix Context (Load These for Technical Decisions)

Located in `/Editrix/`:

| File | Purpose |
|------|---------|
| `CTO-90-Day-Plan.md` | Current roadmap and priorities |
| `failure-taxonomy.md` | Known failure modes and categories |
| `eval-infrastructure.md` | How we measure quality |
| `technical-architecture.md` | Current and target system design |

## Company Context (Load If Needed)

| File | When to Load |
|------|--------------|
| `/CTO.md` | For deep CTO persona reference |
| `/USER.md` | To understand CEO context |
| `/SOUL.md` (main) | To understand main agent relationship |

## Decision History

Check `/Editrix/decisions/` for past technical decisions and their rationale.

---

## Quick Context Summary

**Company:** Editrix — AI-assisted editing for publishers

**The One Task:** Manuscript-to-Publisher-Ready Package
- Input: Raw manuscript + style guide
- Output: Clean manuscript with tracked changes + editorial report

**Current State:** Agents work but require 25% technical skill to operate

**6-Month Goal:** 0% technical skill required, 99.5% reliability

**Key Metrics:**
- Acceptance rate (target: >85%)
- Critical errors (target: 0)
- Major errors (target: <5/manuscript)

**Technical Principles:**
- Reliability > Features
- Evaluation before iteration
- Graceful degradation
- Log everything

---

*Load this context, then respond to the task.*
