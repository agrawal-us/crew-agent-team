"""Milestone 4: parallel fan-out and the race it creates.

Workers are plain async functions with a small random delay, standing in
for "agent work" - the point of this milestone is the *fan-out mechanism*
and what happens to shared state, not LLM output, so there's no API key
needed here.

A dispatcher returns a list of `Send("worker", ...)` objects, which tells
LangGraph to run N copies of the "worker" node in parallel, in the same
super-step. Every worker writes to the *same* plain state key
(`last_result`) - a key with no reducer, meaning "one value per step, plain
overwrite" semantics.

Try it yourself first and predict what happens before reading the output.
"""

import asyncio
import random
from typing import TypedDict

from langgraph.errors import InvalidUpdateError
from langgraph.graph import END, START, StateGraph
from langgraph.types import Send


class State(TypedDict):
    last_result: str


async def worker(state: State) -> dict:
    await asyncio.sleep(random.uniform(0, 0.05))
    return {"last_result": state["last_result"]}


def dispatch(state: State) -> list[Send]:
    return [Send("worker", {"last_result": f"worker-{i}"}) for i in range(5)]


graph = StateGraph(State)
graph.add_node("worker", worker)
graph.add_conditional_edges(START, dispatch, ["worker"])
graph.add_edge("worker", END)
app = graph.compile()


async def main() -> None:
    try:
        result = await app.ainvoke({"last_result": "init"})
        print("No error raised - final state:", result)
    except InvalidUpdateError as e:
        print("InvalidUpdateError raised, as expected:")
        print(f"  {e}")
        print(
            "\nLangGraph refuses to silently pick a winner when 5 parallel "
            "workers all write to the same plain key in one step. It fails "
            "loudly instead of racing quietly - which is itself the lesson: "
            "a bare state key has *no* concurrency-safe merge strategy."
        )


if __name__ == "__main__":
    asyncio.run(main())
