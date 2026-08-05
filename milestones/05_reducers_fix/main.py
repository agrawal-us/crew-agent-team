"""Milestone 5: reducers as LangGraph's concurrency-safe merge.

Same fan-out shape as milestone 04, but `results` is now
`Annotated[list, operator.add]` - a reducer that tells LangGraph *how* to
combine N concurrent writes instead of refusing them: concatenate the lists.

Run it repeatedly. Unlike milestone 04's error, this always succeeds, and
always contains every worker's contribution - the reducer makes the merge
deterministic and complete regardless of which worker happened to finish
first.
"""

import asyncio
import operator
import random
from typing import Annotated, TypedDict

from langgraph.graph import END, START, StateGraph
from langgraph.types import Send


class State(TypedDict):
    results: Annotated[list, operator.add]


async def worker(state: State) -> dict:
    await asyncio.sleep(random.uniform(0, 0.05))
    return {"results": state["results"]}


def dispatch(state: State) -> list[Send]:
    return [Send("worker", {"results": [f"worker-{i}"]}) for i in range(5)]


graph = StateGraph(State)
graph.add_node("worker", worker)
graph.add_conditional_edges(START, dispatch, ["worker"])
graph.add_edge("worker", END)
app = graph.compile()


async def run_once() -> list:
    result = await app.ainvoke({"results": []})
    return result["results"]


async def main() -> None:
    for i in range(20):
        results = await run_once()
        ok = sorted(results) == [f"worker-{j}" for j in range(5)]
        status = "OK" if ok else "MISSING RESULTS"
        print(f"run {i:2d}: {sorted(results)}  [{status}]")


if __name__ == "__main__":
    asyncio.run(main())
