"""Milestone 1: the smallest possible LangGraph agent.

One state shape, one node, one LLM call. The point isn't the prompt - it's
seeing the four pieces every later milestone reuses: StateGraph, add_node,
add_edge(START/END), and compile()+invoke().
"""

from typing import TypedDict

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langgraph.graph import END, START, StateGraph

load_dotenv()

llm = ChatOpenAI(model="gpt-4o-mini")


class State(TypedDict):
    input: str
    output: str


def respond(state: State) -> dict:
    reply = llm.invoke(state["input"])
    return {"output": reply.content}


graph = StateGraph(State)
graph.add_node("respond", respond)
graph.add_edge(START, "respond")
graph.add_edge("respond", END)
app = graph.compile()


if __name__ == "__main__":
    result = app.invoke({"input": "Say hello in exactly five words."})
    print(result["output"])
