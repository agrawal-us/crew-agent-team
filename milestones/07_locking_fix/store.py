"""The same naive counter from milestone 06, now with a lock guarding the
read-modify-write critical section - and a flag to disable it, so the two
behaviors can be compared side by side in one script.
"""

import asyncio


class SharedCounter:
    def __init__(self, use_lock: bool = True) -> None:
        self.value = 0
        self._lock = asyncio.Lock()
        self._use_lock = use_lock

    async def increment(self) -> None:
        if not self._use_lock:
            current = self.value
            await asyncio.sleep(0)
            self.value = current + 1
            return

        async with self._lock:
            current = self.value
            await asyncio.sleep(0)
            self.value = current + 1
