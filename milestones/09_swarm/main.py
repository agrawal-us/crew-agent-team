"""Milestone 9 (capstone): supervisor + N parallel LLM sub-agents, safe
shared memory.

Combines everything from milestones 01-08:
  - real LLM calls per node (milestone 01)
  - Send-based parallel fan-out (milestones 04-05)
  - namespaced per-agent memory merged via a dict-union reducer, so no two
    sub-agents ever collide on a state key (milestone 08)
  - a genuinely external shared resource - a call-budget counter - guarded
    by asyncio.Lock so concurrent sub-agents never lose an update to it
    (milestone 07)
  - a deterministic aggregator node that reports results sorted by agent id
    regardless of which sub-agent finished first (milestones 05/08)

Two race classes are handled by two different, deliberately distinct
mechanisms - point to each in the code:
  - in-graph state race (agent_memory)  -> reducer  (merge_memory below)
  - external shared-resource race (budget) -> lock   (store.SharedCounter)
"""

import asyncio
from typing import Annotated, TypedDict

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langgraph.graph import END, START, StateGraph
from langgraph.types import Send

from store import SharedCounter

load_dotenv()

llm = ChatOpenAI(model="gpt-4o-mini")

SUBTASKS = [
    "Name one fact about Saturn's rings.",
    "Name one fact about octopuses.",
    "Name one fact about the printing press.",
    "Name one fact about coral reefs.",
    "Name one fact about the Roman aqueducts.",
    "Name one fact about lightning.",
    "Name one fact about honeybees.",
    "Name one fact about the Great Wall of China.",
]

budget = SharedCounter()  # external shared resource - protected by a lock, not a reducer


def merge_memory(left: dict, right: dict) -> dict:
    return {**left, **right}  # in-graph shared state - protected by a reducer, not a lock


class State(TypedDict):
    subtasks: list[str]
    agent_memory: Annotated[dict, merge_memory]
    report: str


async def sub_agent(state: State) -> dict:
    agent_id = state["agent_id"]
    subtask = state["subtask"]

    reply = await llm.ainvoke(subtask)
    await budget.increment()  # locked: every sub-agent safely draws from the shared budget

    return {"agent_memory": {agent_id: reply.content.strip()}}


def dispatch(state: State) -> list[Send]:
    return [
        Send("sub_agent", {"agent_id": i, "subtask": task})
        for i, task in enumerate(state["subtasks"])
    ]


def aggregate(state: State) -> dict:
    ordered = sorted(state["agent_memory"].items())
    lines = [f"[{agent_id}] {text}" for agent_id, text in ordered]
    report = "\n".join(lines)
    return {"report": report}


graph = StateGraph(State)
graph.add_node("sub_agent", sub_agent)
graph.add_node("aggregate", aggregate)
graph.add_conditional_edges(START, dispatch, ["sub_agent"])
graph.add_edge("sub_agent", "aggregate")
graph.add_edge("aggregate", END)
app = graph.compile()


async def run_once() -> tuple[str, list[int], int]:
    budget.value = 0  # reset the shared external resource before each run
    result = await app.ainvoke({"subtasks": SUBTASKS, "agent_memory": {}, "report": ""})
    agent_ids = sorted(int(k) for k in result["agent_memory"].keys())
    return result["report"], agent_ids, budget.value


async def main() -> None:
    expected_ids = list(range(len(SUBTASKS)))

    for run in range(1, 3):
        report, agent_ids, calls_used = await run_once()
        print(f"=== run {run} ===")
        print(report)
        print(f"\nagent ids present (sorted): {agent_ids}")
        print(f"shared budget counter: {calls_used} / {len(SUBTASKS)} expected")

        assert agent_ids == expected_ids, "every sub-agent's namespaced result must be present"
        assert calls_used == len(SUBTASKS), "the lock must prevent any lost budget updates"
        print("all agent ids present, in order; budget counter exact - no race in either mechanism\n")


if __name__ == "__main__":
    asyncio.run(main())
