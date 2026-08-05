"""Milestone 8: namespaced memory + deterministic merge.

Instead of N parallel agents fighting over one shared key (milestones 04-05)
or one shared external resource (milestones 06-07), give each agent its own
slot in a dict, keyed by agent id. No two agents ever write the same key, so
merging is trivially safe - a dict-union reducer - regardless of finishing
order. A separate aggregator node then combines the namespaces
deterministically (sorted by id) into one report.

This is the second of two techniques for concurrency-safe memory: instead
of locking around a shared mutable resource (milestone 07), avoid
contention entirely by isolating each agent's writes.
"""

import asyncio
import hashlib
import random
from typing import Annotated, TypedDict

from langgraph.graph import END, START, StateGraph
from langgraph.types import Send

N_AGENTS = 10


def merge_memory(left: dict, right: dict) -> dict:
    return {**left, **right}


class State(TypedDict):
    agent_memory: Annotated[dict, merge_memory]
    report: str


async def agent(state: State) -> dict:
    agent_id = state["agent_id"]
    await asyncio.sleep(random.uniform(0, 0.05))  # simulated random finish order
    return {"agent_memory": {agent_id: f"result-from-agent-{agent_id}"}}


def dispatch(state: State) -> list[Send]:
    return [Send("agent", {"agent_id": i}) for i in range(N_AGENTS)]


def aggregate(state: State) -> dict:
    ordered = sorted(state["agent_memory"].items())
    report = "\n".join(f"{agent_id}: {value}" for agent_id, value in ordered)
    return {"report": report}


graph = StateGraph(State)
graph.add_node("agent", agent)
graph.add_node("aggregate", aggregate)
graph.add_conditional_edges(START, dispatch, ["agent"])
graph.add_edge("agent", "aggregate")
graph.add_edge("aggregate", END)
app = graph.compile()


async def run_once() -> str:
    result = await app.ainvoke({"agent_memory": {}, "report": ""})
    return result["report"]


async def main() -> None:
    hashes = set()
    for i in range(10):
        report = await run_once()
        digest = hashlib.sha256(report.encode()).hexdigest()[:12]
        hashes.add(digest)
        print(f"run {i}: hash={digest}")

    print(f"\ndistinct hashes across 10 runs: {len(hashes)}")
    if len(hashes) == 1:
        print("Merged output is byte-identical every run, despite random finish order.")


if __name__ == "__main__":
    asyncio.run(main())
