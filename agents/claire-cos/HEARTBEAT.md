# HEARTBEAT.md

## Memory Maintenance (Weekly — Sundays)

### Layer 1: Knowledge Graph Synthesis
- [ ] For each entity in `memory/areas/` and `memory/projects/`:
  - Load `facts.json`
  - Update `lastAccessed` for any facts used this week
  - Sort by recency tier: 🔥 Hot (7d) → 🌡️ Warm (8-30d) → 🧊 Cold (30d+)
  - Rewrite `summary.md` with Hot + Warm facts only
  - Cold facts stay in `facts.json` for search

### Layer 2: Daily Notes Extraction
- [ ] Review daily files from past 7 days
- [ ] Extract durable facts → appropriate `facts.json`
- [ ] Mark extracted facts with `source: "YYYY-MM-DD"`

### Layer 3: Tacit Knowledge
- [ ] Check if any new patterns emerged
- [ ] Update `MEMORY.md` or `SOUL.md` if needed

### Cleanup
- [ ] Move completed projects → `memory/archives/`
- [ ] Update `memory/index.md` with current Hot/Warm entities

## When to Run
- **Weekly synthesis:** Sundays (track in `heartbeat-state.json`)
- **Fact extraction:** Can run more frequently if conversation was significant

## Architecture
See `memory/MEMORY_ARCHITECTURE.md` for full system design.
