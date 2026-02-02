# Active Sessions Registry

*Before creating ANY new agent/session, CHECK THIS LIST FIRST.*

---

## Permanent Team (Never Spawn Duplicates)

| Agent | Label | Purpose | Status |
|-------|-------|---------|--------|
| Claire | `main` | Chief of Staff — talks to Meru | ✅ Always on |
| CTO | `cto-main` | Technical lead — testing, building | 🕐 Wakes on schedule |

**Rule:** These already exist. NEVER spawn new versions. Send messages to them instead.

---

## Temporary Workers (Sub-agents)

*Created for specific tasks, removed when done.*

| Label | Purpose | Created | Status |
|-------|---------|---------|--------|
| cto-main | CTO orchestrating tests | 30 Jan | ✅ Running |
| test-writer-proofreader | Create proofreader test docs | 30 Jan | ✅ Running |
| test-writer-indexer | Create indexer test docs | 30 Jan | ✅ Running |

**Test writers creating documents NOW.**

**Rules:**
1. Before creating: Search this list for existing worker with same purpose
2. Use clear labels: `proofreader-test-1`, `indexer-test-1`, etc.
3. Max 4 temporary workers at once (cost control)
4. When done: Mark as "completed" and remove

---

## Before Creating Any Session

```
STOP. Ask yourself:
1. Is this a permanent team member? → DON'T CREATE. Message existing one.
2. Does a temp worker with this purpose exist? → DON'T CREATE. Reuse it.
3. Do we have 4+ temp workers already? → DON'T CREATE. Wait for one to finish.
4. None of the above? → OK to create. Add to this registry.
```

---

*Last updated: 30 Jan 2026 08:29*
