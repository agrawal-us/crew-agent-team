# 07 - Explicit locking fixes the external race

**Concept:** `asyncio.Lock()` around the read-modify-write critical section
serializes access, so no two coroutines can interleave inside it.

**Run (no API key needed):**

```bash
python milestones/07_locking_fix/main.py
```

**Done when:** the unlocked run reproduces milestone 06's under-count in the
same script execution, and the locked run always prints exactly `50`.

This is the core "memory under concurrency" skill: reducers fix races
*inside* LangGraph state (milestone 05); locks fix races on *external*
shared resources that reducers can't see.
