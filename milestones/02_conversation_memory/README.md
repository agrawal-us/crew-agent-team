# 02 - Conversation memory (short-term)

**Concept:** the `add_messages` reducer (state accumulates instead of being
overwritten) and the `MemorySaver` checkpointer (state persists across
separate `.invoke()` calls, keyed by `thread_id`).

**Run:**

```bash
python milestones/02_conversation_memory/main.py
```

**Done when:** the second turn correctly answers "Ada" (it remembered the
first turn), and the printed message count grows turn over turn instead of
resetting to 1 each time.

This reducer mechanism is the exact one that becomes load-bearing for
concurrency in milestones 04-05 - keep it in mind.
