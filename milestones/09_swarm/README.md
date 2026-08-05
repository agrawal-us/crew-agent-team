# 09 - Capstone: supervisor/swarm

**Concept:** a supervisor dispatches a dynamic number of parallel *real*
LLM sub-agents (`Send`), each writing to its own namespaced memory slot
(milestone 08's dict-union reducer) and drawing from a shared external
call-budget counter protected by a lock (milestone 07's `asyncio.Lock`),
then a deterministic aggregator reports the merged, sorted results.

**Run (needs `OPENAI_API_KEY`):**

```bash
python milestones/09_swarm/main.py
```

**Done when:** both runs assert successfully - every sub-agent's id is
present in the merged report, in sorted order, regardless of which
sub-agent's LLM call finished first, and the shared budget counter always
equals exactly the number of subtasks (no lost updates). Note: unlike
milestones 05/08, the report *text* itself won't be byte-identical between
runs - these are real LLM calls, so wording naturally varies. What's
guaranteed deterministic is the *structure*: which agents contributed, the
order they're merged in, and the exact shared-resource accounting.

Point to the two lines that prevent the two race classes:
  - `merge_memory` (a **reducer**) - protects `agent_memory`, LangGraph's
    own state, from concurrent-write conflicts.
  - `SharedCounter`'s `asyncio.Lock` (in `store.py`) - protects `budget`,
    a resource entirely outside LangGraph's control, from lost updates.

This is the swarm the whole curriculum was building toward: from
milestone 00's `.env` file to here, every concept - reducers, checkpointing,
`Send` fan-out, external-store races, locking, namespacing - shows up as one
of this script's building blocks.
