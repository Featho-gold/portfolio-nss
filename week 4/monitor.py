import logging
import time
from collections import defaultdict, deque

from detect_changes import compare

logging.basicConfig(filename="alerts.log", level=logging.INFO,
                    format="%(asctime)s %(levelname)s %(message)s")


class ConnectionMonitor:
    def __init__(self, limit=20, window=10):
        self.limit = limit
        self.window = window
        self.events = defaultdict(deque)

    def record(self, host, dest, now=None):
        now = now or time.time()
        q = self.events[host]
        q.append((now, dest))
        while q and now - q[0][0] > self.window:
            q.popleft()

        dests = {d for _, d in q}
        if len(q) > self.limit or len(dests) > self.limit // 2:
            msg = f"{host} made {len(q)} connections to {len(dests)} hosts in {self.window}s"
            logging.warning(msg)
            return msg
        return None


def check_files():
    modified, deleted, _ = compare()
    for n in modified + deleted:
        logging.warning("integrity problem: %s", n)
    return modified, deleted


if __name__ == "__main__":
    mon = ConnectionMonitor()
    t = time.time()
    for i in range(30):
        alert = mon.record("10.0.0.5", f"10.0.1.{i}", t + i * 0.1)
        if alert:
            print("ALERT:", alert)
            break
    print("normal host:", mon.record("10.0.0.9", "10.0.1.1", t))
