# URGENT: Editor Conversation Layer — NOT BUILT YET

**Date:** 27 January 2026
**Priority:** CRITICAL
**Status:** CEO expected this done. It's not.

---

## What's Missing

The LLM can generate queries, but there's no system to:
1. Present queries to the editor
2. Capture their response
3. Save decision to client preferences
4. Apply to future manuscripts

---

## What Needs to Be Built

### 1. Query Presentation Layer

When proofreading completes, if there are queries:

```
=== EDITOR DECISION REQUIRED ===

Query 1 of 3:
Found "Rama" used 47 times without diacritics.
No client preference set.

What should we do?
  [1] Keep as "Rama" throughout
  [2] Add diacritics → "Rāma"
  [3] Flag for author decision
  [4] Save as client preference for future

Your choice: _
```

### 2. Response Capture

Editor's response is captured and processed.

### 3. Preference Persistence

If editor chooses [4] "Save as client preference":
- Update `/Editrix/memory/clients/[client].md`
- Add: `diacritics: yes` or `diacritics: no`
- Next manuscript for this client won't need to ask again

### 4. Integration with Workflow

```
Extract text
    ↓
LLM proofreads (generates corrections + queries)
    ↓
If queries exist:
    → Present to editor
    → Capture response
    → Save preference if requested
    → Apply decision
    ↓
Apply corrections
    ↓
Output
```

---

## Implementation

Create: `editor_conversation.py`

```python
class EditorConversation:
    """Handle editor queries and capture decisions."""
    
    def present_queries(self, queries: List[Correction]) -> List[EditorDecision]:
        """Present queries to editor, capture responses."""
        pass
    
    def save_preference(self, client_name: str, key: str, value: str):
        """Save decision to client preferences file."""
        pass
    
    def apply_decisions(self, decisions: List[EditorDecision], text: str) -> str:
        """Apply editor decisions to text."""
        pass
```

---

## This Is Core Functionality

The CEO said: "This is a tool for editors."

Without this layer, it's just an LLM that dumps corrections. The editor conversation is what makes it a TOOL.

---

**BUILD THIS NOW.**
