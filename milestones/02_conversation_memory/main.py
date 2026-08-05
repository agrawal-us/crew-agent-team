"""Milestone 2: short-term (conversation) memory.

Two ideas, shown separately:

1. `add_messages` is a *reducer* - it tells LangGraph how to combine a
   node's return value with existing state, so `messages` accumulates
   instead of being overwritten on every turn.
2. A checkpointer (`MemorySaver`) persists state between separate
   `.invoke()` calls, keyed by `thread_id`, so you don't have to thread the
   growing message list through your own code by hand.
"""

from typing import Annotated, TypedDict

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.graph.message import add_messages

load_dotenv()

llm = ChatOpenAI(model="gpt-4o-mini")


class State(TypedDict):
    messages: Annotated[list, add_messages]


def chat(state: State) -> dict:
    reply = llm.invoke(state["messages"])
    return {"messages": [reply]}


graph = StateGraph(State)
graph.add_node("chat", chat)
graph.add_edge(START, "chat")
graph.add_edge("chat", END)
app = graph.compile(checkpointer=MemorySaver())


def run_turn(thread_id: str, user_text: str) -> None:
    config = {"configurable": {"thread_id": thread_id}}
    result = app.invoke({"messages": [("user", user_text)]}, config=config)
    print(f"user: {user_text}")
    print(f"agent: {result['messages'][-1].content}")
    print(f"  (messages in state so far: {len(result['messages'])})\n")


if __name__ == "__main__":
    thread = "demo-thread-1"
    run_turn(thread, "My name is Ada. Remember that.")
    run_turn(thread, "What's my name?")
    run_turn(thread, "Now add 2 and 2 for me.")
