# 08 - Namespaced memory + deterministic merge

**Concept:** give each of N parallel agents its own slot in a shared dict
(keyed by agent id) instead of a shared mutable value. No two agents ever
write the same key, so a dict-union reducer merges them safely no matter
the finishing order. A separate `aggregate` node then combines namespaces
deterministically (sorted by id).

**Run (no API key needed):**

```bash
python milestones/08_namespaced_memory/main.py
```

**Done when:** all 10 runs print the same hash, even though each agent
finishes at a random simulated time - proving the merged output is
deterministic despite unordered, concurrent arrival.

This is technique #2 for concurrency-safe memory (technique #1 was locking,
milestone 07): avoid contention by isolating writes instead of serializing
access to a shared one. Milestone 09 combines both.
