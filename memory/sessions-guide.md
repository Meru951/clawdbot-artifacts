# Sessions Guide — Simple Version

*Last updated: 30 Jan 2026*

---

## What Are Sessions?

Think of sessions like **phone lines**. Each agent has their own phone. When they're "awake," their phone is on and you can call them. When they're "asleep," you have to wait for them to turn their phone on.

---

## Our Sessions

### 📱 Claire (Chief of Staff) — ALWAYS ON
- **What it does:** Talks to Meru via Telegram
- **Label:** `main`
- **Status:** ✅ Always awake when you message

### 🔧 CTO — WAKES ON SCHEDULE
- **What it does:** Technical work, testing, building
- **Label:** `cto-main`
- **Status:** Wakes at scheduled times (9am, 10am, 11am, etc. today)
- **Workspace:** `/Users/clawdbotsandbox/clawd-cto/`

---

## How to Know Who's Awake

Ask Claire: "Who's awake right now?"
I'll check and tell you.

---

## How Agents Wake Up

| Method | When It Happens |
|--------|-----------------|
| **Heartbeat** | Every 30 minutes automatically |
| **Cron job** | At specific scheduled times |
| **You message them** | If they have their own Telegram bot |
| **Claire messages them** | If they're already awake |

---

## Simple Rules

1. **Claire** — Always available. Just message on Telegram.
2. **CTO** — Wakes on schedule. Claire sends them tasks.
3. **Test workers** — Created when needed, disappear when done.

---

## For Meru

You only need to talk to **Claire** (me). I handle talking to everyone else.

Think of it like having an assistant (me) who coordinates with the technical team (CTO). You tell me what you need, I make sure the right people do it.
