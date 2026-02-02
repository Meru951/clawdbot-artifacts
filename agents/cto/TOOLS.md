# TOOLS.md - CTO Local Notes

## Editrix Codebase

Main location: `/Users/clawdbotsandbox/clawd/Editrix/`

### Quick Paths
- Master Proofreader: `/Users/clawdbotsandbox/clawd/Editrix/agents/Master Proofreader/`
- Test manuscripts: `/Users/clawdbotsandbox/clawd/Editrix/test-manuscripts/`
- Research docs: `/Users/clawdbotsandbox/clawd/Editrix/research/`

### Running Tests
```bash
cd "/Users/clawdbotsandbox/clawd/Editrix/agents/Master Proofreader"
python test_llm_proofreader.py
```

### Key Python Modules
- `llm_proofreader.py` — LLM-first proofreading (current approach)
- `proofreader.py` — Full pipeline (deprecated spell-checker version)
- `sanskrit_protector.py` — Term protection
- `track_changes.py` — Word Track Changes output

## Models Available
- Claude Opus 4.5 (primary)
- GPT-5.2 (cross-validation)
- Gemini (cross-validation)

## Environment
- Python 3.x with python-docx, lxml, PyMuPDF
- API keys configured in environment
