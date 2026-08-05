# 06 - A race reducers can't protect: external shared store

**Concept:** LangGraph reducers only protect LangGraph's own state merges.
Anything outside it - a shared dict, cache, or database - is unprotected.
`store.py`'s `SharedCounter.increment()` does read-modify-write with an
`await` in between (standing in for a real network round trip), which is
exactly where concurrent tasks can interleave and lose updates.

**Run (no API key needed):**

```bash
python milestones/06_external_race/main.py
```

**Done when:** you see `actual:` printed lower than `expected: 50` - a
directly observable lost-update bug, not a hypothetical one.

Milestone 07 fixes this with explicit locking.
