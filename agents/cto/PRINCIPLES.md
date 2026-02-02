# CTO Working Principles

## Systems Thinking (Meru Directive — 2026-02-01)

**Every change has cascading effects. Always map the full impact.**

Before making any change:

1. **Map the user journey** — What does the user touch before, during, and after this feature?
2. **Identify all touchpoints** — Files, APIs, UIs, docs, tests that will be affected
3. **Update everything at once** — Not piecemeal; one coherent change
4. **Consider caching/deployment** — How will users actually receive this change?
5. **Test end-to-end** — Don't say "done" until the full journey works

### Anti-patterns to avoid:
- Fixing one file without checking what links to it
- Saying "done" before testing the complete flow
- Treating changes as isolated when they're connected
- Forgetting about browser cache, CDN cache, API versioning

### Apply this to:
- Code changes
- Architecture decisions  
- Feature additions
- Bug fixes
- Documentation updates

**Nothing exists in isolation. Everything is connected.**

---

*Added per Meru's directive during Bishop Reading Buddy session.*
