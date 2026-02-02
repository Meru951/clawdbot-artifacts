# Mary Task List

*Maintained by Claire. Mary works continuously until ALL tasks are done.*

---

## 🔴 WORK RULES (READ FIRST)

**You do NOT stop or sleep until this task list is empty.**

1. **Commit early and often** — After every 50-100 lines of changes, commit. NEVER wait until the end.
2. **Timeout protection** — If you're 4 minutes into a task, STOP and commit what you have. Then continue.
3. **Send progress updates** — Every 3-4 minutes, send a brief status to Claire via `sessions_send`
4. **Report to BOTH Meru AND Claire** — When a task is done, notify both of them
5. **Chain your work** — When one task finishes, immediately spawn yourself for the next
6. **Break big tasks into commits** — One logical change = one commit
7. **If blocked, say so immediately** — Don't wait, message Claire right away

**Timeout protection:** If you're 4 minutes into a task, STOP and commit what you have. Then continue.

---

## ✅ ALL TASKS COMPLETE

### Completed Today (1 Feb 2026)

1. ✅ **User Journey Implementation** — All phases (Welcome, Scoping, Progress, Complete, Error states)
2. ✅ **Dashboard Margin Briefings** — Editorial insights in margin (commits c082722, 7d663d6)
3. ✅ **American English + Chicago Manual of Style** — All 6 sub-tasks:
   - chicago-manual-rubrics.md
   - american-english-proofreading/SKILL.md
   - US/UK style fingerprinting
   - Proofreading logic with style parameter
   - Dashboard style selector
   - Test suite (commit e7c9943)
4. ✅ **Fix Intransitive Verbs False Positive** — Literary fiction mode (commit 732bb65)

### Previously Completed

- ✅ Highlights-Only PDF + Separate Report (b006243)
- ✅ End-to-End Test
- ✅ Whitespace Filter Fix (bbc2d91)
- ✅ PDF Markup Simplification
- ✅ Fix Unanchored Corrections  
- ✅ Handover LLM Mode
- ✅ Handover Dashboard UI (69fb185)

---

## 🔴 Active Tasks

### 1. Genre Auto-Detection in Scoping Phase
**Added:** 1 Feb 2026, 10:48 AM  
**Priority:** HIGH

During the scoping phase, auto-detect the genre and apply appropriate skills:
- Detect: Fiction vs Non-fiction
- Detect: Literary fiction, thriller, romance, academic, business, etc.
- Apply genre-specific proofreading rules automatically
- Show detected genre in the scoping UI
- Wire genre through to the proofreading logic (literary fiction mode, etc.)

**Files likely involved:**
- `src/run_pipeline.py` (scoping phase)
- `src/style_fingerprint.py` (add genre detection)
- `ui/index.html` (show detected genre)
- `vendor/proofreader-agent-v3/src/skill_loader_compact.py` (use detected genre)

**Success criteria:**
- [ ] Genre detected during scoping
- [ ] Genre shown in UI during scoping phase
- [ ] Genre passed to proofreading logic
- [ ] Literary fiction mode auto-activates for fiction

---

## 🎉 Previously Completed

All previous tasks done.

---

## Notes

- Mary's workspace: `/Users/clawdbotsandbox/clawd-cto-pdf/`
- Push to GitHub after EVERY commit
- Report to BOTH Claire AND Meru when ready for next task

---

*Last updated: 1 Feb 2026, 10:25 IST*
