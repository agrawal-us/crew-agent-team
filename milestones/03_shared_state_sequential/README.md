# 03 - Shared state, sequential agents

**Concept:** two nodes reading/writing distinct keys of the *same* state
object. Safe by construction, because LangGraph executes them in strict
order along a single edge - one agent's write always happens-before the
next agent's read.

**Run:**

```bash
python milestones/03_shared_state_sequential/main.py
```

**Done when:** you can print the final state and see both `notes` (from the
researcher) and `draft` (from the writer, which used those notes) present
together - and explain why no race is possible here.

This is the last "safe by construction" milestone. Milestone 04
deliberately replaces the sequential edge with parallel fan-out to show
what breaks.
