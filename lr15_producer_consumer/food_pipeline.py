import queue
import time

from core.food import Food


class FoodProducer:
    def __init__(self, q: queue.Queue, delay=0.5):
        self._q = q
        self._delay = delay
        self._running = True
        self.produced = 0

    def produce(self):
        while self._running:
            f = Food()
            f.type = "Apple"
            try:
                self._q.put(f, timeout=0.1)
                self.produced += 1
            except queue.Full:
                pass
            time.sleep(self._delay)

    def stop(self):
        self._running = False


class FoodConsumer:
    def __init__(self, q: queue.Queue):
        self._q = q
        self._running = True
        self.consumed = 0
        self.last = None

    def consume(self, get_snake_body):
        while self._running:
            try:
                food = self._q.get(timeout=0.5)
                food.spawn(get_snake_body())
                self.last = food
                self.consumed += 1
            except queue.Empty:
                continue

    def stop(self):
        self._running = False
