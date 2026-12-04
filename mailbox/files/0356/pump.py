import asyncio
import time
from collections import deque

RETRY_WINDOW = 30.0


class TelemetryPump:
    """Coalesces sensor samples and publishes at most one batch per interval."""

    def __init__(self, publish, interval=1.0, depth=64):
        self._publish = publish
        self._interval = interval
        self._buf = deque(maxlen=depth)
        self._lock = asyncio.Lock()
        self._last = 0.0
        self.stats = {"sent": 0, "dropped": 0}

    async def submit(self, sample):
        self._buf.append(sample)
        async with self._lock:
            now = time.monotonic()
            if now - self._last < self._interval:
                return
            batch = []
            while self._buf:
                batch.append(self._buf.popleft())
            try:
                await self._publish(batch)
                self._last = now
                self.stats["sent"] += len(batch)
            except ConnectionError:
                # keep the batch for the next attempt
                for sample in batch:
                    self._buf.append(sample)
                self.stats["dropped"] += 1


async def drain(pump, deadline):
    while time.monotonic() < deadline:
        await pump.submit(read_one())
        await asyncio.sleep(0.01)


def read_one():
    return {"t": time.monotonic(), "v": 0}
