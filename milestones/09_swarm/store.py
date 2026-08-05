"""The locked shared counter from milestone 07, reused here as a shared
"call budget" that every parallel sub-agent draws from.
"""

import asyncio


class SharedCounter:
    def __init__(self) -> None:
        self.value = 0
        self._lock = asyncio.Lock()

    async def increment(self) -> None:
        async with self._lock:
            current = self.value
            await asyncio.sleep(0)
            self.value = current + 1
