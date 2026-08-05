# 04 - Parallel fan-out and the race it creates

**Concept:** use the `Send` API to fan out N parallel worker nodes that all
write to the *same* plain (non-reducer) state key.

**Run (no API key needed):**

```bash
python milestones/04_fanout_race/main.py
```

**Done when:** you see `InvalidUpdateError` printed, with LangGraph's own
explanation ("Can receive only one value per step..."). That error *is* the
artifact - it's LangGraph detecting the concurrent-write conflict and
refusing to guess, rather than silently letting one worker's write clobber
the others.

This is the first real concurrency milestone. Milestone 05 fixes it.
