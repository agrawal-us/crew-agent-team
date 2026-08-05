# crew-agent-team

A learning curriculum for multi-agent memory management, built from scratch
on top of [LangGraph](https://langchain-ai.github.io/langgraph/) +
OpenAI. Each milestone under `milestones/` is a small, standalone script.
Run them in order — each one adds exactly one new building block on top of
the last, working toward a final swarm of parallel sub-agents that share
memory safely.

## Setup

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # then fill in OPENAI_API_KEY
```

Milestones 4-8 simulate agent work with plain async functions (no API key
needed) so the concurrency lessons are free to run and reproducible.
Milestones 1, 2, 3, and 9 make real OpenAI calls and need `OPENAI_API_KEY`.

## Roadmap

| # | Milestone | Concept |
|---|-----------|---------|
| 00 | [scaffolding](milestones/00_scaffolding) | environment setup |
| 01 | [hello_agent](milestones/01_hello_agent) | minimal `StateGraph`: one node, one LLM call |
| 02 | [conversation_memory](milestones/02_conversation_memory) | `add_messages` reducer + `MemorySaver` checkpointer |
| 03 | [shared_state_sequential](milestones/03_shared_state_sequential) | two agents sharing one state object, safely (sequential) |
| 04 | [fanout_race](milestones/04_fanout_race) | `Send`-based parallel fan-out creates a real race |
| 05 | [reducers_fix](milestones/05_reducers_fix) | reducers as LangGraph's concurrency-safe merge |
| 06 | [external_race](milestones/06_external_race) | a race reducers *can't* protect: an external shared store |
| 07 | [locking_fix](milestones/07_locking_fix) | `asyncio.Lock` fixes the external race |
| 08 | [namespaced_memory](milestones/08_namespaced_memory) | per-agent namespaced memory + deterministic merge |
| 09 | [swarm](milestones/09_swarm) | capstone: supervisor + N parallel LLM sub-agents, safe shared memory |

Each milestone folder has its own `README.md` with the concept and the
"done when" signal to check for.
