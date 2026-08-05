"""A naive shared counter with no concurrency protection.

increment() is a classic read-modify-write: read the current value, do
something that yields control back to the event loop (standing in for a
real network round-trip to a database or cache), then write current + 1.
That `await` in the middle is exactly where another coroutine can sneak in
and read the same stale value.
"""

import asyncio


class SharedCounter:
    def __init__(self) -> None:
        self.value = 0

    async def increment(self) -> None:
        current = self.value
        await asyncio.sleep(0)  # simulates a round-trip to an external store
        self.value = current + 1
