# Memory Architecture v2

*Adopted from PARA + Atomic Facts pattern. Implemented 1 Feb 2026.*

## Three Layers

### Layer 1: Knowledge Graph (PARA)
Structured facts about entities in the world.

```
memory/
├── projects/           # Active work with goals/deadlines
│   └── <name>/
│       ├── summary.md  # Quick context (loaded first)
│       └── facts.json  # Atomic facts (loaded when needed)
├── areas/              # Ongoing responsibilities (no end date)
│   ├── people/
│   │   └── <name>/
│   └── companies/
│       └── <name>/
├── resources/          # Reference material
│   └── <topic>/
├── archives/           # Inactive items
└── index.md            # Quick navigation
```

### Layer 2: Daily Notes
Raw timeline in dated files. Already implemented: `memory/YYYY-MM-DD.md`

### Layer 3: Tacit Knowledge
User patterns and preferences. Already implemented: `SOUL.md`, `USER.md`, `MEMORY.md`

---

## Atomic Fact Schema

Every fact in `facts.json`:

```json
{
  "id": "fact-001",
  "fact": "Joined Editrix as CEO in 2022",
  "category": "milestone",
  "timestamp": "2022-01-01",
  "source": "2026-01-26",
  "status": "active",
  "supersededBy": null,
  "relatedEntities": ["companies/editrix"],
  "lastAccessed": "2026-02-01",
  "accessCount": 5
}
```

**Categories:** `relationship`, `milestone`, `status`, `preference`, `context`, `decision`

**Rules:**
- Facts are NEVER deleted
- When outdated → set `status: "superseded"` and add `supersededBy` pointer
- `lastAccessed` and `accessCount` updated on every use

---

## Memory Decay Tiers

| Tier | Recency | In Summary? |
|------|---------|-------------|
| 🔥 Hot | Last 7 days | Yes, prominently |
| 🌡️ Warm | 8-30 days | Yes, lower priority |
| 🧊 Cold | 30+ days | No (still in facts.json) |

**Frequency resistance:** High `accessCount` resists decay.

---

## Weekly Synthesis (Heartbeat Task)

Every Sunday:
1. Load all active facts from `facts.json`
2. Sort by recency tier (Hot → Warm → Cold)
3. Within tier, sort by `accessCount` (descending)
4. Rewrite `summary.md` with Hot + Warm facts only
5. Cold facts remain in `facts.json` for search

---

## Retrieval Strategy

1. **Quick context:** Load `summary.md` first
2. **Deep lookup:** Search `facts.json` when summary isn't enough
3. **Timeline:** Check `memory/YYYY-MM-DD.md` for when things happened

---

## Migration Plan

### Phase 1: Structure (Today)
- [x] Create this architecture doc
- [ ] Create PARA directories
- [ ] Create initial `people/meru/` with facts.json

### Phase 2: Entities (This Week)
- [ ] Migrate key people to structured format
- [ ] Migrate companies to structured format
- [ ] Migrate active projects

### Phase 3: Automation (Next Week)
- [ ] Add heartbeat task for weekly synthesis
- [ ] Add access tracking to memory_search
- [ ] Add fact extraction from daily notes

---

*This is a living document. Update as the system evolves.*
