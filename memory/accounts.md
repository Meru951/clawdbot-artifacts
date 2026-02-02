# Accounts & Services

## ⚠️ NEVER store actual passwords here. Only hints and context.

---

## Meru's Accounts

### Google Accounts
- **merugokhale@gmail.com** — Personal Gmail
- **Pumka French** — Alternate account (need credentials from Meru when using)

### Services Used
- **Telegram** — Primary communication channel
- **X/Twitter** — @MeruGokhale
- **AgentMail** — Signup started, not completed (console.agentmail.to)

---

## API Keys & Services (Clawdbot)

### Configured
- **Google/Gemini** — GOOGLE_API_KEY in proofreader .env
- **OpenAI** — OPENAI_API_KEY in proofreader .env (for Codex/GPT)

### Not Configured
- **Brave Search** — Needs BRAVE_API_KEY for web_search tool
- **Supermemory** — Decided NOT to use (security concerns, 2026-01-29)

---

## Editrix Infrastructure

### Proofreader Agent
- **Location:** /Editrix/proofreader-agent/
- **Model:** gemini-3-flash-preview
- **Env file:** .env with GOOGLE_API_KEY

### Indexing Agent
- **Location:** /Editrix/indexing-agent/
- **Model:** Uses OpenAI/ChatGPT (keys from proofreader .env)

---
*When Meru shares account info, store the context here (not the password).*
