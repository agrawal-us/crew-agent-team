# 05 - Reducers as the concurrency-safe merge

**Concept:** fix milestone 04's `InvalidUpdateError` by giving the shared
key a reducer - `Annotated[list, operator.add]` - so LangGraph knows how to
combine concurrent writes (concatenate) instead of refusing them.

**Run (no API key needed):**

```bash
python milestones/05_reducers_fix/main.py
```

**Done when:** all 20 runs print `[OK]` - every one of the 5 workers'
results present, every time, regardless of finishing order.

Takeaway: concurrency-safety *inside* LangGraph state is a property of
choosing the right reducer, not of adding manual locks. Locks come back in
milestone 07, but only for state *outside* LangGraph's control.
