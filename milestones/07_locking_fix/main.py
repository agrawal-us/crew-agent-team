"""Milestone 7: asyncio.Lock fixes the external-store race from milestone 06.

Runs the same N-way concurrent increment both without and with the lock, in
one script, so the bug and the fix are directly comparable rather than
something you have to take on faith.
"""

import asyncio

from store import SharedCounter

N = 50


async def run(use_lock: bool) -> int:
    counter = SharedCounter(use_lock=use_lock)
    await asyncio.gather(*(counter.increment() for _ in range(N)))
    return counter.value


async def main() -> None:
    unlocked = await run(use_lock=False)
    locked = await run(use_lock=True)

    print(f"expected:          {N}")
    print(f"actual (no lock):  {unlocked}")
    print(f"actual (locked):   {locked}")

    assert locked == N, "locked run should never lose an update"
    print("\nasyncio.Lock() around the critical section eliminates the race.")


if __name__ == "__main__":
    asyncio.run(main())
