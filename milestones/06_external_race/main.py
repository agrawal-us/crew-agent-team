"""Milestone 6: a race LangGraph's reducers can't protect you from.

Reducers (milestone 05) only govern how LangGraph merges concurrent writes
to *its own* state object. They have no say over an external resource -
a shared dict, cache, database row, or file - that multiple parallel agents
happen to read and write. This milestone reproduces N "agents" (plain
asyncio tasks, standing in for parallel LangGraph worker nodes) all
incrementing one naive shared counter.
"""

import asyncio

from store import SharedCounter

N = 50


async def main() -> None:
    counter = SharedCounter()
    await asyncio.gather(*(counter.increment() for _ in range(N)))
    print(f"expected: {N}")
    print(f"actual:   {counter.value}")
    if counter.value < N:
        lost = N - counter.value
        print(f"\n{lost} update(s) were lost to the race.")
    else:
        print("\nNo updates lost this run - try increasing N, races aren't guaranteed every run.")


if __name__ == "__main__":
    asyncio.run(main())
