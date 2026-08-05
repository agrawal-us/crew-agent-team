"""Milestone 3: two agents sharing one state object, sequentially.

A "researcher" node writes `notes`, then a "writer" node reads `notes` and
writes `draft`. Both touch the same state dict, but LangGraph runs them in
strict order along a single edge - so there's no concurrency here, and no
possibility of a race. This is the baseline milestone 04 will deliberately
break by introducing parallelism.
"""

from typing import TypedDict

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langgraph.graph import END, START, StateGraph

load_dotenv()

llm = ChatOpenAI(model="gpt-4o-mini")


class State(TypedDict):
    topic: str
    notes: str
    draft: str


def researcher(state: State) -> dict:
    reply = llm.invoke(
        f"List three brief facts about: {state['topic']}. "
        "Plain text, one per line, no numbering."
    )
    return {"notes": reply.content}


def writer(state: State) -> dict:
    reply = llm.invoke(
        f"Using only these notes, write one short paragraph:\n{state['notes']}"
    )
    return {"draft": reply.content}


graph = StateGraph(State)
graph.add_node("researcher", researcher)
graph.add_node("writer", writer)
graph.add_edge(START, "researcher")
graph.add_edge("researcher", "writer")
graph.add_edge("writer", END)
app = graph.compile()


if __name__ == "__main__":
    result = app.invoke({"topic": "the history of the printing press"})
    print("notes (written by researcher):\n", result["notes"])
    print("\ndraft (written by writer, reading researcher's notes):\n", result["draft"])
