# TOOLS.md - Local Notes

Skills define *how* tools work. This file is for *your* specifics — the stuff that's unique to your setup.

## Sessions — Who's Who

| Agent | Label | Status | How to Reach |
|-------|-------|--------|--------------|
| **Claire (me)** | `main` | Always on | Meru messages on Telegram |
| **CTO** | `cto-main` | Wakes on schedule | `sessions_send` with sessionKey `agent:cto:main` |
| **CMO** | `cmo-main` | Wakes on demand | `sessions_send` with sessionKey `agent:cmo:main` |
| **Mary (PDF-CTO)** | `cto-pdf-main` | PDF Markup only | `sessions_send` with sessionKey `agent:cto-pdf:main` |
| **CFO** | `cfo` | On demand | Read `agents/cfo/COSTS.md` for data |

**Rule:** Meru talks to Claire. Claire coordinates with everyone else.

## CTO Communication Protocol

**DO NOT spawn new sub-agents or use sessions_spawn for CTO tasks.**

To send tasks to the CTO:
1. **When CTO is awake:** `sessions_send` with `agentId: "cto"` and `label: "cto-main"`
2. **When CTO is asleep:** Write task to `/Users/clawdbotsandbox/clawd-cto/HEARTBEAT.md` (CTO picks up when they wake)
3. **Queued (non-urgent):** Add to `/Users/clawdbotsandbox/clawd/agents/cos/cto-tasks-queued.md`

CTO workspace: `/Users/clawdbotsandbox/clawd-cto/`
CTO wakes: Via cron schedule (today: 9am, 10am, 11am, 12pm, 1pm, 2pm, 3pm, 5pm, 7pm)

## Mary (PDF-CTO) Communication Protocol

Dedicated CTO for PDF Markup Proofreader project.
- **Workspace:** `/Users/clawdbotsandbox/clawd-cto-pdf/`
- **Focus:** TEXT + VISUAL proofreading of typeset PDFs
- **Model:** GPT-5.2
- Reach via `sessions_send` with `agentId: "cto-pdf"`

## Email — AgentMail

| Agent | Email | Status |
|-------|-------|--------|
| **Claire** | `claire@editrix.ai` | ✅ Active (primary) |
| **Claire** | `amusedfamily858@agentmail.to` | Backup |

**API Key:** `am_2fea3ecd02ddffd16c59550b1276b65781fa1dc792f718a68e7ca884d2cf4624`

**Usage:**
```python
from agentmail import AgentMail
client = AgentMail(api_key="...")
client.inboxes.messages.send(
    inbox_id="claire@editrix.ai",
    to="recipient@example.com",
    subject="Subject",
    text="Body"
)
```

## CTO Communication Protocol

**DO NOT spawn new sub-agents or use sessions_spawn for CTO tasks.**

To send tasks to the CTO:
1. **When CTO is awake:** `sessions_send` with `agentId: "cto"` and `label: "cto-main"`
2. **When CTO is asleep:** Write task to `/Users/clawdbotsandbox/clawd-cto/HEARTBEAT.md` (CTO picks up when they wake)
3. **Queued (non-urgent):** Add to `/Users/clawdbotsandbox/clawd/agents/cos/cto-tasks-queued.md`

CTO workspace: `/Users/clawdbotsandbox/clawd-cto/`
CTO wakes: Via cron schedule (today: 9am, 10am, 11am, 12pm, 1pm, 2pm, 3pm, 5pm, 7pm)

## Sub-agents — The Rules

**Registry:** `memory/active-sessions.md` — CHECK BEFORE CREATING ANYTHING

**Before creating any new agent:**
1. Check the registry — does one already exist for this purpose?
2. If yes → Send message to existing one (don't create new)
3. If no → OK to create, but ADD TO REGISTRY immediately
4. Max 4 temporary workers at once

**Permanent team (NEVER duplicate):**
- Claire (`main`) — always exists
- CTO (`cto-main`) — always exists

**Temporary workers (OK to create when needed):**
- Use clear labels: `proofreader-test-1`, `indexer-test-1`
- Remove from registry when task complete

## What Goes Here

Things like:
- Camera names and locations
- SSH hosts and aliases  
- Preferred voices for TTS
- Speaker/room names
- Device nicknames
- Anything environment-specific

## Examples

```markdown
### Cameras
- living-room → Main area, 180° wide angle
- front-door → Entrance, motion-triggered

### SSH
- home-server → 192.168.1.100, user: admin

### TTS
- Preferred voice: "Nova" (warm, slightly British)
- Default speaker: Kitchen HomePod
```

## Why Separate?

Skills are shared. Your setup is yours. Keeping them apart means you can update skills without losing your notes, and share skills without leaking your infrastructure.

---

Add whatever helps you do your job. This is your cheat sheet.
